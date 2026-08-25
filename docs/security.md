# Security and Public Repository Policy

This repository is designed to be safe for public source-code sharing.

## Never commit

- API keys or bearer tokens
- OAuth client secrets
- Passwords
- Production webhook URLs
- Private spreadsheet/document identifiers
- Production lead/contact data
- Internal infrastructure hostnames
- Private CRM endpoints
- Personal contact information belonging to real users
- n8n instance identifiers or credential IDs

## Credentials

Configure credentials in the runtime environment or in n8n's credential manager. Use `.env.example` only as a configuration template.

## Workflow exports

The n8n workflow files committed to this repository are sanitized public copies. They retain workflow structure and logic while replacing secrets, internal endpoints, private resource identifiers, and personal contact information with placeholders.

## Reporting

If a secret is accidentally committed, revoke/rotate it immediately and remove it from the repository history before treating the repository as public-safe.
