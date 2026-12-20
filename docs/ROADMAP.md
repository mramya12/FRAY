# FRAY development roadmap

## v0.1.0 — Synthetic evidence MVP (included)
- Synthetic JSONL scenario generator
- UTC timestamp normalization
- Cross-source comparison
- Stable relative clock-offset heuristic
- Expected-source coverage checks
- Declared causal-order checks
- JSON and Markdown reports
- SHA-256 manifests
- Standard-library tests

## v0.2.0 — Sleuth Kit mactime adapter (included)
- Read `mactime -d -y` CSV exports
- Expand MACB flags into normalized event records
- Preserve input provenance and source line information
- Write normalized JSONL and a SHA-256 manifest
- Compare baseline and candidate mactime timelines
- Report MACB timestamp and selected metadata differences
- Add parser and comparison tests

## v0.3 — Native Linux evidence ingestion
- Read-only systemd journal export adapter
- Read-only auditd log adapter
- Normalized source metadata and collection profiles
- Explicit clock and timezone metadata
- Carefully scoped event-correlation methods

## v0.4 — Filesystem and timeline research
- Broader Sleuth Kit integration and filesystem metadata normalization
- Optional Plaso timeline import
- Evidence provenance and acquisition metadata
- Evaluation against controlled ground-truth scenarios

## v0.5 — Research evaluation
- Expanded labelled scenario corpus
- Known-ground-truth evaluation harness
- Precision, recall, false-positive and false-negative reporting
- Comparison with baseline timeline sorting

## v0.6 — Demo experience
- Local interactive timeline
- Evidence relationship view
- Attendee challenge mode
- Exportable case report

## Research guardrails
- Do not equate inconsistency with tampering.
- Document the provenance and limits of every source.
- Keep expected-source coverage explicit.
- Preserve original evidence and analyze verified working copies.
- Match baseline and candidate entries carefully; inode/path matching is intended for the same filesystem lineage.
- Evaluate benign anomalies as well as manipulated scenarios.
