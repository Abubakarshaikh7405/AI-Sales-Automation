# 01 — Lead Acquisition System

The lead acquisition subsystem turns ICP criteria into validated, normalized and deduplicated lead records.

## Flow

```text
ICP Configuration
      ↓
Prospect Discovery
      ↓
Enrichment
      ↓
Normalization
      ↓
Deduplication
      ↓
Raw + Refined Storage
```

## Modules

- `src/apollo_collector.py` — discovery adapter/reference implementation.
- `src/lead_enrichment.py` — contact/company enrichment and validation.
- `src/lead_normalizer.py` — canonical lead schema and value normalization.
- `src/lead_deduplicator.py` — duplicate detection using stable identifiers.
- `src/workflow.py` — dependency-injected orchestration pipeline.

## Design principle

The acquisition pipeline keeps the internal lead schema independent of any one lead provider. Provider-specific mapping is isolated at the discovery/enrichment boundary.
