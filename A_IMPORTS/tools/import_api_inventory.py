#!/usr/bin/env python3
"""Importe un inventaire CSV/JSONL sans altérer les sources ni inventer de routes."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

REQUIRED = {"method", "path"}
OPTIONAL = {"source_id", "domain", "service", "version", "description", "consumer", "auth", "sensitivity", "status"}

def load_rows(path: Path):
    if path.suffix.lower() == ".csv":
        with path.open(encoding="utf-8-sig", newline="") as stream:
            yield from csv.DictReader(stream)
    elif path.suffix.lower() in {".jsonl", ".ndjson"}:
        with path.open(encoding="utf-8") as stream:
            for line_number, line in enumerate(stream, 1):
                if line.strip():
                    try:
                        yield json.loads(line)
                    except json.JSONDecodeError as exc:
                        raise ValueError(f"Ligne JSONL {line_number} invalide: {exc}") from exc
    else:
        raise ValueError("Format accepté : .csv, .jsonl ou .ndjson")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("--out", type=Path, default=Path("A_IMPORTS/processed/api-inventory.normalized.jsonl"))
    args = parser.parse_args()
    if not args.source.is_file():
        parser.error(f"Source introuvable: {args.source}")
    digest = hashlib.sha256(args.source.read_bytes()).hexdigest()
    rows, errors, seen = [], [], set()
    for index, raw in enumerate(load_rows(args.source), 1):
        row = {str(k).strip().lower(): ("" if v is None else str(v).strip()) for k, v in raw.items() if k is not None}
        missing = sorted(REQUIRED - row.keys())
        if missing or not row.get("method") or not row.get("path", "").startswith("/"):
            errors.append({"row": index, "reason": "missing_or_invalid_required_fields", "fields": missing})
            continue
        method = row["method"].upper()
        key = (method, row["path"])
        record = {k: row.get(k, "") for k in sorted(REQUIRED | OPTIONAL)}
        record.update({"method": method, "source_file": args.source.name, "source_sha256": digest, "source_row": index})
        record["status"] = record["status"] or "imported-unreviewed"
        if key in seen:
            record["duplicate_candidate"] = True
        else:
            seen.add(key)
            record["duplicate_candidate"] = False
        rows.append(record)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8") as stream:
        for row in rows:
            stream.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
    report = {"source": str(args.source), "source_sha256": digest, "records_read": len(rows) + len(errors), "records_exported": len(rows), "invalid_records": len(errors), "unique_method_path_pairs": len(seen), "duplicate_candidates": sum(r["duplicate_candidate"] for r in rows), "errors": errors}
    report_path = args.out.with_suffix(".report.json")
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if errors:
        raise SystemExit(2)

if __name__ == "__main__":
    main()
