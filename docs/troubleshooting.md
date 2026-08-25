# Troubleshooting

## Workflow JSON will not import

Validate the JSON first:

```bash
python -m json.tool path/to/workflow.json
```

Then import the sanitized workflow into n8n and configure its credentials.

## Tests fail during collection

Run the tests from the repository root:

```bash
pytest
```

The two subsystems intentionally contain local `src` packages. Their tests isolate the local package import so both suites can run together.

## Missing credentials

Credentials are intentionally not included in the public repository. Configure them locally through `.env` where applicable or through n8n's credential manager.

## External provider errors

Check:

- API credentials
- API permissions
- Rate limits
- Provider availability
- Request payloads
- Workflow execution logs

Do not solve provider errors by committing credentials into source code or workflow JSON.
