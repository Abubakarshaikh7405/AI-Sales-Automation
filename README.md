# AI Sales Automation System

> An AI-powered B2B sales automation platform for lead acquisition, enrichment, research, personalized outreach, campaign execution, and processing-status management.

<p align="center">
  <img src="assets/architecture/system-architecture.svg" alt="AI Sales Automation System Architecture" width="900">
</p>

---

## Overview

The **AI Sales Automation System** automates repetitive stages of an outbound B2B sales workflow, from prospect discovery and lead preparation through AI-assisted personalization, campaign execution, and processing tracking.

The system is organized into two primary subsystems:

1. **Lead Acquisition System**
2. **AI Outreach System**

**n8n** provides workflow orchestration, while lead sources, CRM systems, LLM providers, outreach platforms, and operational data stores are treated as modular integration layers.

---

## Problem

Outbound sales operations often require repetitive manual work:

```text
Find prospects
    ↓
Enrich lead information
    ↓
Normalize and validate data
    ↓
Check for duplicates
    ↓
Synchronize with CRM
    ↓
Research prospects
    ↓
Create personalized messages
    ↓
Configure campaigns
    ↓
Execute outreach
    ↓
Track processing status
```

Manual execution makes the process slower, harder to scale, and more susceptible to inconsistent data and repeated work.

---

## Solution

The system converts the workflow into an orchestrated automation pipeline:

```text
Lead Source
    ↓
Lead Acquisition
    ↓
Enrichment + Normalization
    ↓
Deduplication
    ↓
CRM / Lead Storage
    ↓
Prospect Research
    ↓
AI Personalization
    ↓
Campaign Management
    ↓
Outreach Execution
    ↓
Monitoring + Processing Logs
```

The architecture is intentionally designed so the core pipeline is **not tied to a single CRM or external provider**.

---

# Key Engineering Highlights

### Automated Lead Acquisition
Converts target criteria into structured lead records through discovery, enrichment, transformation, and storage workflows.

### Batch Processing
Processes leads in controlled groups to support scalable execution and clearer workflow state management.

### Duplicate Prevention
Checks for previously processed leads and prevents unnecessary repeated downstream processing.

### AI-Powered Personalization
Uses prospect and company context as structured input for LLM-based message generation.

### Multi-Step Outreach
Supports a main message and follow-up content as part of campaign-oriented processing.

### Error Handling and Recovery
Tracks success and failure states and records processing outcomes for troubleshooting.

### Timezone-Aware Processing
Uses lead geography to resolve timezone information for region-aware campaign execution.

### Modular Integrations
Keeps lead sources, CRM, LLM, and outreach capabilities behind integration boundaries so providers can be replaced independently.

### Workflow Observability
Maintains processing logs containing status, timestamps, campaign context, and error information.

---

# System Architecture

<p align="center">
  <img src="assets/architecture/system-architecture.svg" alt="System architecture diagram" width="900">
</p>

| Layer | Responsibility |
|---|---|
| Lead Sources | Prospect discovery and target selection |
| Lead Processing | Enrichment, normalization, validation, and deduplication |
| CRM Layer | Lead synchronization and status management |
| Research | Prospect and company context |
| AI Personalization | Context-aware message generation |
| Campaign & Outreach | Campaign resolution, payload preparation, and execution |
| Reliability | Duplicate prevention and error handling |
| Monitoring | Processing logs and execution state |
| n8n | Workflow orchestration |

---

# End-to-End Workflow

```text
Target / ICP
    ↓
Lead Acquisition
    ↓
Enrichment + Normalization
    ↓
Deduplication
    ↓
CRM / Lead Storage
    ↓
Prospect Research
    ↓
AI Personalization
    ↓
Campaign Management
    ↓
Outreach Execution
    ↓
Logging / Status
```

---

# 01. Lead Acquisition System

The Lead Acquisition System converts target criteria into structured and deduplicated lead records.

```text
Target Configuration
        ↓
Prospect Discovery
        ↓
Person Details
        ↓
Data Transformation
        ↓
Enrichment
        ↓
Normalization
        ↓
Duplicate Detection
        ↓
CRM / Data Storage
```

### Main components

| Component | Responsibility |
|---|---|
| Prospect Collector | Retrieves prospects based on configured criteria |
| Enrichment Layer | Adds additional person/company information |
| Normalizer | Converts source data into a consistent schema |
| Deduplicator | Prevents duplicate lead records |
| Workflow Orchestrator | Coordinates the acquisition pipeline |
| Data Layer | Stores and tracks processed lead information |

### Workflow preview

<p align="center">
  <img src="assets/workflows/workflow-preview.svg" alt="n8n workflow preview" width="900">
</p>

Workflow export:

```text
01-lead-acquisition/workflows/apollo-lead-acquisition.json
```

---

# 02. AI Outreach System

The AI Outreach System takes prepared leads and converts them into personalized outreach campaigns.

```text
Lead Input
    ↓
Lead Validation
    ↓
Duplicate Check
    ↓
Prospect / Company Context
    ↓
AI Personalization
    ↓
Message Generation
    ↓
Campaign Resolution
    ↓
Payload Preparation
    ↓
Outreach Execution
    ↓
Processing Log
```

### Main components

| Component | Responsibility |
|---|---|
| Research Layer | Builds context about prospects and companies |
| AI Generation Layer | Produces personalized messaging |
| Campaign Manager | Resolves and manages campaign configuration |
| Payload Builder | Converts lead/message data into outreach payloads |
| Outreach Integration | Communicates with the configured outreach platform |
| Deduplication Layer | Prevents repeated processing |
| Logging Layer | Tracks processing state and failures |
| Timezone Resolver | Determines campaign timing based on geography |

Workflow export:

```text
02-ai-outreach/workflows/ai-outreach-instantly.json
```

---

# Workflow Exports

The repository contains sanitized n8n workflow exports for architectural reference and reproducibility.

| Subsystem | Workflow | Nodes |
|---|---|---:|
| Lead Acquisition | `apollo-lead-acquisition.json` | 20 |
| AI Outreach | `ai-outreach-instantly.json` | 60 |

The exports preserve workflow structure and processing logic while excluding production credentials, private resource identifiers, internal endpoints, and personal contact information.

---

# Technology Stack

| Category | Technology |
|---|---|
| Workflow Orchestration | n8n |
| Lead Acquisition | Apollo |
| AI / LLM | Groq |
| Data Processing | Python / JavaScript |
| CRM | CRM integration layer |
| Outreach | Outreach platform integration |
| Operational Data | Google Sheets |
| Version Control | Git / GitHub |

> External providers are treated as modular integrations rather than hard-coded dependencies in the core architecture.

---

# Repository Structure

```text
AI-Sales-Automation/
│
├── 01-lead-acquisition/
│   ├── src/
│   ├── workflows/
│   ├── docs/
│   ├── samples/
│   └── tests/
│
├── 02-ai-outreach/
│   ├── src/
│   ├── workflows/
│   ├── docs/
│   ├── samples/
│   └── tests/
│
├── docs/
├── shared/
├── assets/
│   ├── architecture/
│   └── workflows/
├── .github/
├── .env.example
├── .gitignore
├── pyproject.toml
├── LICENSE
└── README.md
```

---

# Getting Started

## Prerequisites

- Python 3.12+
- Git
- n8n
- Required external service accounts
- Configured integration credentials

## Clone

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd AI-Sales-Automation
```

## Create a virtual environment

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## Install dependencies

```bash
pip install -e .
```

## Configure environment variables

Copy `.env.example` to `.env` and configure the required integration credentials.

**Never commit `.env` to GitHub.**

---

# Importing the n8n Workflows

Import the sanitized JSON exports into n8n and configure credentials through n8n's credential manager.

```text
01-lead-acquisition/workflows/apollo-lead-acquisition.json
02-ai-outreach/workflows/ai-outreach-instantly.json
```

---

# Testing

Run the Python test suite with:

```bash
pytest
```

The repository also includes automated validation through GitHub Actions.

---

# Security

The public repository does not contain:

- API keys
- Bearer tokens
- Passwords
- Private keys
- Production webhook URLs
- Private spreadsheet identifiers
- Production lead data
- Internal infrastructure endpoints
- Production credentials

See [`docs/security.md`](docs/security.md) for the repository security policy.

---

# Current Scope

The current implementation focuses on:

- Lead acquisition
- Data preparation
- Lead processing
- AI-assisted personalization
- Campaign orchestration
- Outreach execution
- Duplicate prevention
- Timezone-aware processing
- Processing status and logging

---

# Future Improvements

Potential extensions include:

- Additional lead-source integrations
- Pluggable CRM adapters
- Additional LLM providers
- Advanced lead scoring
- Automated reply classification
- Response detection
- Campaign analytics
- Performance dashboards
- Human-in-the-loop approval workflows
- Expanded observability

---

# Disclaimer

This repository is intended for educational, portfolio, and engineering demonstration purposes.

External integrations may require their own API credentials, subscriptions, permissions, and usage-policy compliance.

Production deployments should implement appropriate authentication, authorization, rate limiting, secret management, logging, monitoring, and data-protection controls.

---

# Author

**Abubakar Shaikh**

AI/ML • Generative AI • Automation • Software Engineering

---

## License

This project is licensed under the MIT License.
