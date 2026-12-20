# Tagivio for n8n

Read asset identities and inventory campaign counts from a Tagivio organization. This community node is pending verification by n8n.

## Installation

On a self-hosted n8n instance with community nodes enabled, open **Settings → Community nodes → Install**, enter `n8n-nodes-tagivio`, and follow the installation prompts. See the [n8n installation guide](https://docs.n8n.io/integrations/community-nodes/installation/).

## Credentials

You need a Tagivio organization with external API access enabled. Ask your organization administrator for the organization UUID and a scoped API key. For pilot access, contact [Tagivio support](mailto:clientes@tagivio.com).

1. Create a **Tagivio API** credential in n8n.
2. Enter the organization UUID in **Organization ID** and the key in **API Key**. Enter the key without the Bearer prefix.
3. Set **Credential Test Resource** to a resource the key can read and save the credential.

Keep the key in the n8n credential store. Revoke temporary keys after testing.

## Operations

| Resource | Operation | Required scope |
| --- | --- | --- |
| Asset | List Page | `assets.identity.read` |
| Inventory | Get Summary | `inventory.summary.read` |

### Read assets one page at a time

**List Page** returns one item containing a `data` array of asset IDs and names. **Page Size** defaults to 50 and accepts 1–100. Leave **Additional Options → Cursor** empty on the first request. For the next request, pass the previous response’s `next_cursor` UUID. Stop when the cursor is null or the page is empty. To process individual assets, use a **Split Out** node on `data`.

### Check for open inventory campaigns

Connect **Manual Trigger → Tagivio → If**. Select **Inventory → Get Summary**. In the If node, use the number expression `{{ $json.data.open }}` with **is greater than** and **0**. The true branch runs when the organization has an open campaign. The response also includes `data.campaigns` and `data.closed`.

## Troubleshooting

- **400** — Check page size and cursor format.
- **401** — Check whether the key has expired or been revoked.
- **403** — Check the organization, resource scope and API access with your administrator.
- **429** — Wait 60 seconds before retrying.

## Development

Use Node.js 24 and npm. Run `npm ci`, `npm run lint`, `npm run build` and `npm pack --dry-run`. To test pagination and inventory output with a local fixture, install n8n separately and run `N8N_BIN=/path/to/n8n python3 tests/runtime.py`. The fixture uses an isolated n8n profile and a temporary copy of the compiled node. Tested with n8n 2.50.16.

[Tagivio integration](https://tagivio.com/integraciones/n8n) · [Report an issue](https://github.com/Albertogon/n8n-nodes-tagivio/issues)

## License

The MIT license covers the connector source. Tagivio retains the rights to its backend and brand assets.
