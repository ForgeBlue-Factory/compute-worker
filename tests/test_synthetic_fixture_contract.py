"""Fixture-level contract tests; these do not test a Worker or production EDA engine."""
from __future__ import annotations

import csv
import io
import math
import unittest
from pathlib import Path

from fixture_contract import (
    EXPECTED_HEADER,
    FixtureContractError,
    parse_fixture,
    reference_json_bytes,
    summarize_by_entity,
)

FIXTURE = Path(__file__).parent / "fixtures" / "synthetic" / "eda-smoke-v1.csv"
EXPECTED_SUMMARIES = {
    "SYN-A": {"count": 4, "mean": 13.0, "min": 10.0, "max": 16.0, "first": 10.0, "last": 16.0, "change": 6.0},
    "SYN-B": {"count": 4, "mean": 17.0, "min": 14.0, "max": 20.0, "first": 20.0, "last": 14.0, "change": -6.0},
    "SYN-C": {"count": 4, "mean": 5.0, "min": 5.0, "max": 5.0, "first": 5.0, "last": 5.0, "change": 0.0},
}


def csv_bytes(header: list[str], rows: list[list[str]]) -> bytes:
    stream = io.StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(header)
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8")


class SyntheticFixtureContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.raw = FIXTURE.read_bytes()
        cls.rows = parse_fixture(cls.raw)

    def test_canonical_fixture_has_twelve_rows(self) -> None:
        self.assertEqual(len(self.rows), 12)

    def test_canonical_header_is_exact(self) -> None:
        self.assertEqual(list(self.rows[0]), EXPECTED_HEADER)

    def test_expected_entity_period_metric_and_unit_domains(self) -> None:
        self.assertEqual({row["entity"] for row in self.rows}, {"SYN-A", "SYN-B", "SYN-C"})
        self.assertEqual({row["period"] for row in self.rows}, {"2025-Q1", "2025-Q2", "2025-Q3", "2025-Q4"})
        self.assertEqual({row["metric"] for row in self.rows}, {"synthetic_index"})
        self.assertEqual({row["unit"] for row in self.rows}, {"arbitrary_units"})

    def test_composite_keys_are_unique(self) -> None:
        keys = [(r["entity"], r["period"], r["metric"]) for r in self.rows]
        self.assertEqual(len(keys), len(set(keys)))
        self.assertEqual(len(keys), 12)

    def test_all_numeric_values_are_finite(self) -> None:
        values = [float(row["value"]) for row in self.rows]
        self.assertTrue(all(math.isfinite(value) for value in values))
        self.assertEqual(min(values), 5.0)
        self.assertEqual(max(values), 20.0)

    def test_reference_summaries_match_fixture_documentation(self) -> None:
        self.assertEqual(summarize_by_entity(self.rows), EXPECTED_SUMMARIES)

    def test_same_input_has_identical_reference_serialization(self) -> None:
        first = reference_json_bytes(parse_fixture(self.raw))
        second = reference_json_bytes(parse_fixture(self.raw))
        self.assertEqual(first, second)

    def test_invalid_utf8_is_rejected(self) -> None:
        with self.assertRaises(FixtureContractError):
            parse_fixture(b"entity,period,metric,value,unit\n\xff")

    def test_utf8_bom_is_rejected(self) -> None:
        with self.assertRaises(FixtureContractError):
            parse_fixture(b"\\xef\\xbb\\xbf" + self.raw)

    def test_crlf_line_endings_are_rejected(self) -> None:
        with self.assertRaises(FixtureContractError):
            parse_fixture(self.raw.replace(b"\\n", b"\\r\\n"))

    def test_duplicate_composite_key_is_rejected(self) -> None:
        rows = [[r[h] for h in EXPECTED_HEADER] for r in self.rows]
        rows.append(rows[0][:])
        with self.assertRaises(FixtureContractError):
            parse_fixture(csv_bytes(EXPECTED_HEADER, rows))

    def test_non_finite_numbers_are_rejected(self) -> None:
        for bad in ("NaN", "Infinity", "-Infinity"):
            with self.subTest(value=bad):
                rows = [[r[h] for h in EXPECTED_HEADER] for r in self.rows]
                rows[0][3] = bad
                with self.assertRaises(FixtureContractError):
                    parse_fixture(csv_bytes(EXPECTED_HEADER, rows))

    def test_malformed_numeric_value_is_rejected(self) -> None:
        rows = [[r[h] for h in EXPECTED_HEADER] for r in self.rows]
        rows[0][3] = "not-a-number"
        with self.assertRaises(FixtureContractError):
            parse_fixture(csv_bytes(EXPECTED_HEADER, rows))

    def test_missing_column_is_rejected(self) -> None:
        with self.assertRaises(FixtureContractError):
            parse_fixture(csv_bytes(EXPECTED_HEADER[:-1], [["SYN-A", "2025-Q1", "synthetic_index", "10"]]))

    def test_extra_column_is_rejected(self) -> None:
        with self.assertRaises(FixtureContractError):
            parse_fixture(csv_bytes(EXPECTED_HEADER + ["unexpected"], [["SYN-A", "2025-Q1", "synthetic_index", "10", "arbitrary_units", "x"]]))

    def test_blank_field_is_rejected(self) -> None:
        rows = [[r[h] for h in EXPECTED_HEADER] for r in self.rows]
        rows[0][0] = ""
        with self.assertRaises(FixtureContractError):
            parse_fixture(csv_bytes(EXPECTED_HEADER, rows))

    def test_unknown_entity_is_rejected(self) -> None:
        rows = [[r[h] for h in EXPECTED_HEADER] for r in self.rows]
        rows[0][0] = "REAL-WORLD-ENTITY"
        with self.assertRaises(FixtureContractError):
            parse_fixture(csv_bytes(EXPECTED_HEADER, rows))

    def test_unknown_period_is_rejected(self) -> None:
        rows = [[r[h] for h in EXPECTED_HEADER] for r in self.rows]
        rows[0][1] = "2026-Q1"
        with self.assertRaises(FixtureContractError):
            parse_fixture(csv_bytes(EXPECTED_HEADER, rows))

    def test_unknown_metric_or_unit_is_rejected(self) -> None:
        for column, value in ((2, "unknown_metric"), (4, "unknown_unit")):
            with self.subTest(column=column):
                rows = [[r[h] for h in EXPECTED_HEADER] for r in self.rows]
                rows[0][column] = value
                with self.assertRaises(FixtureContractError):
                    parse_fixture(csv_bytes(EXPECTED_HEADER, rows))


if __name__ == "__main__":
    unittest.main()
