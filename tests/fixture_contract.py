"""Independent reference checks for the public synthetic EDA fixture.

This module is test support only. It is not a production CSV parser, Worker,
or EDA implementation.
"""
from __future__ import annotations

import csv
import io
import json
import math
from collections import defaultdict

EXPECTED_HEADER = ["entity", "period", "metric", "value", "unit"]
EXPECTED_ENTITIES = {"SYN-A", "SYN-B", "SYN-C"}
EXPECTED_PERIODS = {"2025-Q1", "2025-Q2", "2025-Q3", "2025-Q4"}
EXPECTED_METRIC = "synthetic_index"
EXPECTED_UNIT = "arbitrary_units"


class FixtureContractError(ValueError):
    """Raised when input violates the synthetic fixture contract."""


def parse_fixture(raw: bytes) -> list[dict[str, str]]:
    """Decode and validate fixture bytes without touching the filesystem."""
    try:
        text = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise FixtureContractError("input is not valid UTF-8") from exc
    if text.startswith("\\ufeff"):
        raise FixtureContractError("UTF-8 BOM is not permitted")
    if "\\r" in text:
        raise FixtureContractError("only LF line endings are permitted")

    try:
        reader = csv.DictReader(io.StringIO(text, newline=""), strict=True)
        if reader.fieldnames != EXPECTED_HEADER:
            raise FixtureContractError("header does not exactly match the contract")

        rows: list[dict[str, str]] = []
        seen: set[tuple[str, str, str]] = set()
        for line_number, row in enumerate(reader, start=2):
            if None in row or any(value is None for value in row.values()):
                raise FixtureContractError(f"column count mismatch at line {line_number}")
            if any(not value.strip() for value in row.values()):
                raise FixtureContractError(f"blank field at line {line_number}")

            if row["entity"] not in EXPECTED_ENTITIES:
                raise FixtureContractError(f"unknown entity at line {line_number}")
            if row["period"] not in EXPECTED_PERIODS:
                raise FixtureContractError(f"unknown period at line {line_number}")
            if row["metric"] != EXPECTED_METRIC:
                raise FixtureContractError(f"unknown metric at line {line_number}")
            if row["unit"] != EXPECTED_UNIT:
                raise FixtureContractError(f"unknown unit at line {line_number}")

            try:
                value = float(row["value"])
            except ValueError as exc:
                raise FixtureContractError(f"invalid numeric value at line {line_number}") from exc
            if not math.isfinite(value):
                raise FixtureContractError(f"non-finite numeric value at line {line_number}")

            key = (row["entity"], row["period"], row["metric"])
            if key in seen:
                raise FixtureContractError(f"duplicate composite key at line {line_number}")
            seen.add(key)
            rows.append(dict(row))
    except csv.Error as exc:
        raise FixtureContractError("malformed CSV") from exc

    return rows


def summarize_by_entity(rows: list[dict[str, str]]) -> dict[str, dict[str, float | int]]:
    """Compute simple reference statistics; not a production EDA API."""
    grouped: dict[str, list[float]] = defaultdict(list)
    for row in rows:
        grouped[row["entity"]].append(float(row["value"]))

    summaries: dict[str, dict[str, float | int]] = {}
    for entity in sorted(grouped):
        values = grouped[entity]
        summaries[entity] = {
            "count": len(values),
            "mean": sum(values) / len(values),
            "min": min(values),
            "max": max(values),
            "first": values[0],
            "last": values[-1],
            "change": values[-1] - values[0],
        }
    return summaries


def reference_json_bytes(rows: list[dict[str, str]]) -> bytes:
    """Produce deterministic reference bytes for the same parsed rows."""
    payload = json.dumps(
        rows, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False
    )
    return payload.encode("utf-8")
