"""Download selected regional crop statistics from Eurostat's Statistics API.

The script first makes a small 2023 metadata/data request to discover the
current dimension identifiers, then requests the selected crop categories,
annual observations from 2000 to 2023, and area/production/yield measures.

Run from the repository root:
    python -m pip install -r requirements.txt
    python src/data/download_eurostat_crops.py

Raw output is written to data/raw/eurostat_apro_cpshr.csv. Do not edit it
manually. Keep observation flags and the original Eurostat labels.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path
from typing import Any

import pandas as pd
import requests

BASE_URL = (
    "https://ec.europa.eu/eurostat/api/dissemination/"
    "statistics/1.0/data/apro_cpshr"
)
START_YEAR = 2000
END_YEAR = 2023
CROP_CODES = ["C1111", "C1112", "C1500"]
STRUCTURE_CODES = [
    "AR_THS_HA",             # Area, thousand hectares
    "HPRD_HUMD_EU_THS_T",    # Harvested production, thousand tonnes
    "YLD_HUMD_EU_T_HA",      # Yield, tonnes per hectare
]
OUTPUT = Path("data/raw/eurostat_apro_cpshr.csv")
TIMEOUT = 180


def get_json(params: list[tuple[str, str]]) -> dict[str, Any]:
    response = requests.get(BASE_URL, params=params, timeout=TIMEOUT)
    response.raise_for_status()
    payload = response.json()
    if "error" in payload:
        raise RuntimeError(f"Eurostat API error: {payload['error']}")
    return payload


def discover_dimension(payload: dict[str, Any], required_codes: set[str]) -> str:
    """Find a dimension whose category index contains all required codes."""
    for dim_id in payload["id"]:
        categories = payload["dimension"][dim_id]["category"]["index"]
        if required_codes.issubset(set(categories)):
            return dim_id
    raise KeyError(
        f"Could not identify a dimension containing {sorted(required_codes)}. "
        f"Available dimensions: {payload['id']}"
    )


def category_code_maps(payload: dict[str, Any]) -> dict[str, dict[int, str]]:
    maps: dict[str, dict[int, str]] = {}
    for dim_id in payload["id"]:
        index = payload["dimension"][dim_id]["category"]["index"]
        maps[dim_id] = {position: code for code, position in index.items()}
    return maps


def value_at(values: Any, position: int) -> Any:
    if isinstance(values, dict):
        return values.get(str(position))
    if position < len(values):
        return values[position]
    return None


def jsonstat_to_records(payload: dict[str, Any]) -> list[dict[str, Any]]:
    """Expand a JSON-stat 2.0 dataset into tidy records, retaining flags."""
    dim_ids = payload["id"]
    sizes = payload["size"]
    total = math.prod(sizes)
    maps = category_code_maps(payload)
    labels = {
        dim_id: payload["dimension"][dim_id]["category"].get("label", {})
        for dim_id in dim_ids
    }
    values = payload.get("value", [])
    statuses = payload.get("status", {})
    records: list[dict[str, Any]] = []

    for flat_index in range(total):
        value = value_at(values, flat_index)
        status = statuses.get(str(flat_index)) if isinstance(statuses, dict) else None
        if value is None and status is None:
            continue

        remainder = flat_index
        coordinates = [0] * len(sizes)
        for dim_position in range(len(sizes) - 1, -1, -1):
            coordinates[dim_position] = remainder % sizes[dim_position]
            remainder //= sizes[dim_position]

        record: dict[str, Any] = {"value": value, "obs_status": status}
        for dim_id, coordinate in zip(dim_ids, coordinates):
            code = maps[dim_id][coordinate]
            record[dim_id] = code
            record[f"{dim_id}_label"] = labels[dim_id].get(code, code)
        records.append(record)

    return records


def main() -> None:
    # A single year is enough to discover the live dimension names and codes.
    metadata_sample = get_json([("lang", "EN"), ("time", str(END_YEAR))])

    crop_dim = discover_dimension(metadata_sample, set(CROP_CODES))
    structure_dim = discover_dimension(metadata_sample, set(STRUCTURE_CODES))
    time_dim = discover_dimension(metadata_sample, {str(END_YEAR)})

    params: list[tuple[str, str]] = [
        ("lang", "EN"),
        ("sinceTimePeriod", str(START_YEAR)),
        ("untilTimePeriod", str(END_YEAR)),
    ]

    # Restrict to annual frequency if that dimension exists.
    for dim_id in metadata_sample["id"]:
        if "A" in metadata_sample["dimension"][dim_id]["category"]["index"]:
            if dim_id.lower() in {"freq", "frequency"}:
                params.append((dim_id, "A"))

    for code in CROP_CODES:
        params.append((crop_dim, code))
    for code in STRUCTURE_CODES:
        params.append((structure_dim, code))

    print(
        f"Requesting {crop_dim}={CROP_CODES}, "
        f"{structure_dim}={STRUCTURE_CODES}, "
        f"{START_YEAR}-{END_YEAR}; time dimension={time_dim}"
    )
    payload = get_json(params)
    records = jsonstat_to_records(payload)
    if not records:
        raise RuntimeError(
            "The Eurostat response contained no observations. "
            "Check the selected codes and dataset dimensions."
        )

    frame = pd.DataFrame.from_records(records)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(OUTPUT, index=False)

    print(f"Saved {len(frame):,} observations to {OUTPUT}")
    print("Returned columns:", ", ".join(frame.columns))
    if crop_dim in frame:
        print("Crop codes returned:", sorted(frame[crop_dim].dropna().unique()))
    print(
        "Note: inspect observation status, units, geography levels and "
        "missingness before treating these observations as an analysis sample."
    )


if __name__ == "__main__":
    main()
