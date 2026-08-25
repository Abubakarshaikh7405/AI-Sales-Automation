# System Architecture

The AI Sales Automation System is divided into two primary subsystems:

1. Lead Acquisition
2. AI Outreach

n8n provides workflow orchestration. External lead sources, CRM systems, LLM providers, outreach platforms, and operational data stores are integration boundaries.

```text
Target / ICP
    ↓
Lead Acquisition
    ↓
Normalization + Deduplication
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
Processing Status + Logging
```

See the root `README.md` and subsystem READMEs for detailed component responsibilities.
