# FRAY v0.2.0 — Kali Sleuth Kit lab quick guide

These commands assume the FRAY project is extracted and the shell is currently in the project directory (the directory containing `fray.py`). The lab evidence is stored separately in `~/fray-lab`.

## 1. Confirm paths and existing CSV files

```bash
pwd
ls -l ~/fray-lab/output/clean-timeline.csv
ls -l ~/fray-lab/output/timestamp-test-timeline.csv
```

If the files exist, continue. Do not recreate or reformat the master image just to run the adapter.

## 2. Compare the clean and timestamp-test timelines

```bash
python3 fray.py compare-mactime \
  --baseline "$HOME/fray-lab/output/clean-timeline.csv" \
  --candidate "$HOME/fray-lab/output/timestamp-test-timeline.csv" \
  --out "$HOME/fray-lab/output/fray-comparison"
```

Read the report:

```bash
cat "$HOME/fray-lab/output/fray-comparison/report.md"
```

The expected controlled difference for `Documents/incident-notes.txt` is:

- Modified timestamp (M) changed from the clean image's filesystem time to `2001-01-01T00:00:00Z` in the candidate.
- Metadata-change timestamp (C) updated when `touch -m` changed the modification time.
- Accessed (A) and born/creation (B) timestamps are expected to remain at their original values for this experiment.

The exact report depends on the actual CSV files generated in the user's lab. Differences are not proof of tampering.

## 3. Import the candidate timeline into FRAY's normalized JSONL format

```bash
python3 fray.py import-mactime \
  --input "$HOME/fray-lab/output/timestamp-test-timeline.csv" \
  --out "$HOME/fray-lab/output/timestamp-test-fray.jsonl" \
  --source-label sleuthkit_filesystem
```

Inspect the first records:

```bash
head -10 "$HOME/fray-lab/output/timestamp-test-fray.jsonl"
```

Verify the normalized file against its import manifest:

```bash
python3 fray.py verify \
  --input "$HOME/fray-lab/output/timestamp-test-fray.jsonl"
```

## 4. Run the full tests

```bash
python3 -m unittest discover -s tests -v
```

## Important notes

- `compare-mactime` is designed for baseline/candidate copies of the same filesystem lineage. It matches entries by Sleuth Kit metadata address and path.
- It identifies differences between the two acquired timelines; it does not infer intent or prove anti-forensics.
- The `C` timestamp is the filesystem metadata-change time (`ctime`), not file creation time.
- The `B` timestamp is the birth/creation time when reported by the filesystem and Sleuth Kit.
- The importer preserves MACB timestamp semantics and provenance. Importing one filesystem timeline alone does not establish cross-source event correlation.
- Keep the master image unchanged and analyze working copies.
