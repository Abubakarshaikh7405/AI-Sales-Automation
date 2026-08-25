# 02 — AI Outreach System

The AI outreach subsystem transforms a validated lead into researched, personalized and deployment-ready outreach.

## Flow

```text
Lead
 ↓
Timezone Resolution
 ↓
Campaign Assignment
 ↓
Duplicate Check
 ↓
Prospect + Company Research
 ↓
AI Email Generation
 ↓
Payload Validation
 ↓
Outreach Deployment
 ↓
Logging
```

## Modules

- `src/research/` — prospect and company research.
- `src/generation/` — prompt construction and outreach sequence generation.
- `src/campaigns/` — campaign discovery/reuse/assignment.
- `src/integrations/` — outreach-provider adapter.
- `src/payloads/` — deployment payload construction and validation.
- `src/deduplication/` — campaign-level duplicate prevention.
- `src/logging/` — structured processing logs.
- `src/timezone/` — country/timezone resolution.
- `src/workflow.py` — high-level orchestration.

## Extensibility

The orchestration layer depends on interfaces/components rather than hardcoding a CRM or a single outreach provider. Concrete adapters can be replaced without changing the overall pipeline.
