#!/usr/bin/env python3
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Generates an ASCII sparkline from a CSV file (pure Python, zero external deps)."""

from __future__ import annotations

import argparse
import csv
import sys


def generate_sparkline(vals: list[float], num_bins: int = 16, wrapper: str = "|") -> str:
    """Generates an ASCII sparkline from a sequence of values."""
    if not vals:
        return f"{wrapper}{wrapper}"
    if len(vals) < num_bins:
        num_bins = len(vals)

    bin_size = len(vals) / num_bins
    binned: list[float] = []
    for i in range(num_bins):
        start = int(i * bin_size)
        end = int((i + 1) * bin_size) if i < num_bins - 1 else len(vals)
        chunk = vals[start:end]
        if chunk:
            binned.append(sum(chunk) / len(chunk))

    if not binned:
        return f"{wrapper}{wrapper}"

    vmin, vmax = min(binned), max(binned)
    if vmin == vmax:
        shape_str = "▄" * len(binned)
        return f"{wrapper}{shape_str}{wrapper}"

    chars = [" ", "▂", "▃", "▄", "▅", "▆", "▇", "█"]
    normalized = [min(7, max(0, int(round((v - vmin) / (vmax - vmin) * 7)))) for v in binned]
    shape_str = "".join([chars[i] for i in normalized])
    return f"{wrapper}{shape_str}{wrapper}"


def main() -> None:
    parser = argparse.ArgumentParser(description="Generates an ASCII sparkline from a CSV file.")
    parser.add_argument("--csv", required=True, help="Path to the input CSV data")
    parser.add_argument(
        "--values-column-name",
        dest="values_column",
        required=True,
        help="Column name containing the numeric values.",
    )
    parser.add_argument(
        "--time-column-name",
        dest="time_column",
        required=False,
        help="(Optional) Time column name. Will try to auto-infer if not provided.",
    )
    parser.add_argument(
        "--bins",
        type=int,
        default=16,
        help="Number of bins (characters) in the sparkline.",
    )
    parser.add_argument(
        "--wrapper",
        type=str,
        default="|",
        help="Wrapper character around the sparkline (default: |).",
    )
    args = parser.parse_args()

    rows: list[dict[str, str]] = []
    try:
        with open(args.csv, mode="r", encoding="utf-8", errors="replace") as f:
            # Filter out comment lines (e.g. metadata headers starting with #)
            clean_lines = [line for line in f if not line.strip().startswith("#")]
            reader = csv.DictReader(clean_lines)
            if not reader.fieldnames or args.values_column not in reader.fieldnames:
                available = ", ".join(reader.fieldnames or [])
                print(
                    f"Error: Column '{args.values_column}' not found in CSV. Available columns: {available}",
                    file=sys.stderr,
                )
                sys.exit(1)

            # Auto-infer time column if not supplied
            time_col = args.time_column
            if not time_col and reader.fieldnames:
                for col in reader.fieldnames:
                    if col != args.values_column and any(
                        k in col.lower() for k in ("time", "timestamp", "date")
                    ):
                        time_col = col
                        break

            for r in reader:
                rows.append(r)
    except Exception as e:
        print(f"Error reading CSV '{args.csv}': {e}", file=sys.stderr)
        sys.exit(1)

    if time_col:
        rows.sort(key=lambda r: r.get(time_col, ""))

    values: list[float] = []
    for r in rows:
        val_str = r.get(args.values_column, "").strip()
        if val_str:
            try:
                values.append(float(val_str))
            except ValueError:
                pass

    if not values:
        print(
            f"Error: No valid numeric data found in column '{args.values_column}'.",
            file=sys.stderr,
        )
        sys.exit(1)

    sparkline = generate_sparkline(values, num_bins=args.bins, wrapper=args.wrapper)
    print(sparkline)


if __name__ == "__main__":
    main()
