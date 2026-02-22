# Architecture Diagrams - learn-conversation-audit-kit

## Batch Pipeline

```mermaid
flowchart TD
  IN[Input corpus\nConversations from data-kit\n(baseline + scenario run)]
    --> P1[Normalize\nchunk/dedupe\nattach metadata]
    --> P2[Cluster\ntopics/groups\n(embeddings or prebaked)]
    --> P3[Drift detect\nrun A vs run B\n(or time windows)]
    --> P4[Findings\nclaims + confidence\n+ evidence_refs]
    --> ART[Artifacts\nJSONL/Parquet\nreports]
    --> UI[React SPA\nRuns → Clusters → Finding]
```

## UI Screen Flow

```mermaid
flowchart LR
  B1[Audit Runs Dashboard\nRuns + Drift Summary] --> B2[Cluster Explorer\nCards + Filters + Examples]
  B2 --> B3[Finding Detail\nClaims → Evidence Viewer]
  B3 -->|Escalate| C[Create/Link Case\n(agentic-investigator)]
```

## Evidence/Provenance Model

```mermaid
flowchart TD
  Claim[Claim\n\"New risky pattern emerging\"]
    --> Ref[Evidence Refs\n(doc_id + span/range)]
    --> Snip[Evidence Snippets\nredacted excerpts\n+ metadata]
    --> Rep[Structured Report\nfindings.json\nclaims[] evidence[] uncertainty[]]
```
