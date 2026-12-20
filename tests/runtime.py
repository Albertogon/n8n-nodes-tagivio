"""Run after npm run build with N8N_BIN pointing to a local n8n CLI."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parents[1]
ORG = "00000000-0000-4000-8000-000000000001"
KEY = "test-only"
BASE = "https://qrhsraqasjgimulluigo.supabase.co/functions/v1/tagivio-external-api/v1/organizations"
CREDENTIAL = {"id": "TagivioMockCred1", "name": "Tagivio local test"}
CASES = [
    ({"resource": "asset", "operation": "list", "limit": 1},
     "/assets", {"limit": ["1"]}, {"data": [{"id": "a"}], "next_cursor": "a"}),
    ({"resource": "asset", "operation": "list", "limit": 1, "options": {"cursor": "a"}},
     "/assets", {"limit": ["1"], "cursor": ["a"]}, {"data": [{"id": "b"}], "next_cursor": None}),
    ({"resource": "inventory", "operation": "summary"},
     "/inventory/summary", {}, {"data": {"campaigns": 3, "open": 2, "closed": 1}}),
]


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        _, path, query, response = self.server.case
        if self.headers.get("Authorization") != "Bearer " + KEY:
            return self.send_error(401)
        if url.path != "/" + ORG + path or parse_qs(url.query, keep_blank_values=True) != query:
            return self.send_error(400)
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(response).encode())


def workflow(flow_id, params):
    return {
        "id": flow_id, "name": "Local Tagivio test", "active": False,
        "settings": {"executionOrder": "v1"},
        "nodes": [
            {"id": "0", "name": "Manual Trigger", "type": "n8n-nodes-base.manualTrigger",
             "typeVersion": 1, "position": [0, 0], "parameters": {}},
            {"id": "1", "name": "Tagivio", "type": "CUSTOM.tagivio", "typeVersion": 1,
             "position": [250, 0], "parameters": params, "credentials": {"tagivioApi": CREDENTIAL}},
        ],
        "connections": {"Manual Trigger": {"main": [[{"node": "Tagivio", "type": "main", "index": 0}]]}},
    }


def run_test(work, server):
    dist = work / "dist"
    shutil.copytree(ROOT / "dist", dist)
    for path in ("nodes/Tagivio/Tagivio.node.js", "credentials/TagivioApi.credentials.js"):
        source = (dist / path).read_text()
        if BASE not in source:
            raise RuntimeError("Unexpected API endpoint in " + path)
        (dist / path).write_text(source.replace(BASE, f"http://127.0.0.1:{server.server_port}"))
    env = dict(os.environ, N8N_USER_FOLDER=str(work), N8N_CUSTOM_EXTENSIONS=str(dist),
               N8N_DIAGNOSTICS_ENABLED="false", N8N_VERSION_NOTIFICATIONS_ENABLED="false",
               NO_PROXY="localhost,127.0.0.1")

    def cli(*args):
        return subprocess.run([env.get("N8N_BIN", "n8n"), *args], env=env, check=True,
                              stdout=subprocess.PIPE, text=True, timeout=100).stdout

    fixture = work / "fixture.json"
    fixture.write_text(json.dumps([{**CREDENTIAL, "type": "tagivioApi",
                                    "data": {"organizationId": ORG, "apiKey": KEY, "testResource": "assets"}}]))
    cli("import:credentials", "--input=" + str(fixture))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        for index, case in enumerate(CASES):
            server.case = case
            flow_id = f"TagivioLocal{index:04d}"
            fixture.write_text(json.dumps(workflow(flow_id, case[0])))
            cli("import:workflow", "--input=" + str(fixture))
            output = cli("execute", "--id=" + flow_id, "--rawOutput")
            result = json.loads(output[output.index("{"):])
            runs = result["data"]["resultData"]["runData"]["Tagivio"]
            items = runs[0]["data"]["main"][0]
            if [item["json"] for item in items] != [case[3]]:
                raise AssertionError(f"Unexpected output for {flow_id}")
            print("PASS", flow_id)
    finally:
        server.shutdown()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(dir=ROOT) as folder, HTTPServer(("127.0.0.1", 0), Handler) as httpd:
        run_test(Path(folder), httpd)
