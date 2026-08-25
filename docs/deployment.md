# Deployment

This repository contains reference Python components and sanitized n8n workflow exports.

## Local setup

1. Install Python 3.12+.
2. Create a virtual environment.
3. Install the project and development dependencies.
4. Copy `.env.example` to `.env`.
5. Configure credentials through environment variables and/or n8n's credential manager.
6. Import the sanitized workflow exports into n8n.
7. Configure provider credentials inside n8n.
8. Run the test suite with `pytest`.

Production deployments should add appropriate secret management, access control, rate limiting, monitoring, logging, and data-protection controls.

Never commit `.env` or production credentials.
