# learn-conversation-audit-kit
> **GitHub Description:** Batch auditing tool for LLM logs, featuring topic clustering, distribution drift detection, and evidence-backed finding reports.

Batch audit, clustering, and drift detection for large-scale conversation datasets.

## Purpose
Audit + drift + evidence generation for LLM logs and documentation.

## Infographic Prompt
> **Prompt:** Generate a professional infographic for 'Conversation Audit Kit'. Show a batch pipeline: Input corpus -> Normalize/Chunk/Dedupe -> Cluster (topics/groups) -> Drift detection -> Findings (claims + evidence refs) -> UI Report. Highlight the 'policy_burst' scenario leading to a specific finding with evidence snippets.

## MVP Scope
- **Must-have:** Batch ingestion, clustering (topics), drift detection (A vs B), evidence/provenance UI.
- **Nice-to-have:** PDF support, automated claim verification.

## Quickstart
```bash
docker compose up -d
python -m backend.main run --run-id batch-001
```
