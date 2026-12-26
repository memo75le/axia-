"""Deterministic bounded segmentation helpers for fiche, line and token workloads."""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from typing import Any, Callable, Iterable, Iterator


@dataclass(frozen=True)
class Segment:
    chunk_id: str
    source_scope: dict[str, Any]
    payload: Any


def _make_segment(source_id: str, ids: list[str], payload: Any,
                  max_records: int, buffer_records: int = 0,
                  prefetch_records: int = 0, cache_ttl_seconds: int = 0) -> Segment:
    canonical = json.dumps({"source":source_id,"ids":ids},sort_keys=True,separators=(",",":"))
    chunk_id = "chunk-" + hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:16]
    return Segment(
        chunk_id=chunk_id,
        source_scope={
            "source_ids":[source_id],
            "record_ids":ids,
            "max_records":max_records,
            "buffer_records":buffer_records,
            "prefetch_records":prefetch_records,
            "cache_ttl_seconds":cache_ttl_seconds
        },
        payload=payload
    )


def iter_record_segments(records: Iterable[dict[str, Any]], source_id: str,
                         id_field: str, max_records: int,
                         buffer_records: int = 0, prefetch_records: int = 0,
                         cache_ttl_seconds: int = 0) -> Iterator[Segment]:
    """Consume records incrementally; at most max_records are held per yielded segment."""
    if max_records < 1 or not source_id or not id_field:
        raise ValueError("source_id, id_field and positive max_records are required")
    if not 0 <= buffer_records <= max_records or not 0 <= prefetch_records <= max_records:
        raise ValueError("buffer and prefetch must be bounded by max_records")
    if not 0 <= cache_ttl_seconds <= 86400:
        raise ValueError("cache TTL must be between 0 and 86400 seconds")
    batch: list[dict[str, Any]] = []
    ids: list[str] = []
    for record in records:
        external_id = record.get(id_field)
        if external_id is None or str(external_id) == "":
            raise ValueError(f"record missing stable identifier field: {id_field}")
        batch.append(record)
        ids.append(str(external_id))
        if len(batch) == max_records:
            yield _make_segment(source_id, ids, batch, max_records,
                                buffer_records, prefetch_records, cache_ttl_seconds)
            batch, ids = [], []
    if batch:
        yield _make_segment(source_id, ids, batch, max_records,
                            buffer_records, prefetch_records, cache_ttl_seconds)


def iter_line_segments(lines: Iterable[str], source_id: str,
                       max_lines: int) -> Iterator[Segment]:
    """Split a line iterator without materializing the entire source file."""
    if max_lines < 1 or not source_id:
        raise ValueError("source_id and positive max_lines are required")
    batch: list[str] = []
    start_line = 1
    line_no = 0
    for line in lines:
        line_no += 1
        batch.append(line)
        if len(batch) == max_lines:
            ids = [f"line:{n}" for n in range(start_line, line_no + 1)]
            yield _make_segment(source_id, ids, "".join(batch), max_lines)
            batch = []
            start_line = line_no + 1
    if batch:
        ids = [f"line:{n}" for n in range(start_line, line_no + 1)]
        yield _make_segment(source_id, ids, "".join(batch), max_lines)


def iter_token_segments(lines: Iterable[str], source_id: str,
                        token_counter: Callable[[str], int],
                        max_tokens: int) -> Iterator[Segment]:
    """Group lines under a tokenizer-provided token budget; oversized single lines fail."""
    if max_tokens < 1 or not source_id:
        raise ValueError("source_id and positive max_tokens are required")
    batch: list[str] = []
    ids: list[str] = []
    line_no = 0
    for line in lines:
        line_no += 1
        candidate = "".join(batch + [line])
        if token_counter(candidate) > max_tokens:
            if not batch:
                raise ValueError(f"line {line_no} exceeds token budget")
            yield _make_segment(source_id, ids, "".join(batch), len(ids))
            batch = [line]
            ids = [f"line:{line_no}"]
            if token_counter(line) > max_tokens:
                raise ValueError(f"line {line_no} exceeds token budget")
        else:
            batch.append(line)
            ids.append(f"line:{line_no}")
    if batch:
        yield _make_segment(source_id, ids, "".join(batch), len(ids))
