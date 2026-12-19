# Tagivio for n8n
Development candidate (not yet verified or published).

Tagivio provides digital asset identities for field service, maintenance, inventory, and after-sales support.

## Connect
In a Tagivio organization with external API access enabled, create a scoped API key. In n8n, create a Tagivio API credential, enter the organization UUID and the key. Choose an authorized resource to test the connection. Do not copy API keys into a workflow or share them.

## Operations
- Asset → List Page: returns asset identity records and a next cursor. Page size 1–100. To fetch the next page, set Cursor in Additional Options.
- Inventory → Get Summary: returns counts of campaigns, open campaigns and closed campaigns.

## Example
Manual Trigger → Tagivio (Inventory / Get Summary) → an IF node that checks the open campaign count. Use a QA organization when testing, and revoke temporary credentials afterwards.

## Local development
Requires Node.js 24 and npm. Run npm ci, npm run lint, npm run build, npm pack. Installation and authenticated execution must be verified before an official release.

Website: https://tagivio.com/integraciones/n8n
Support: clientes@tagivio.com

No production credentials or internal backend source are included.

## License
MIT; applies to the connector source, not Tagivio backend or brand assets.
