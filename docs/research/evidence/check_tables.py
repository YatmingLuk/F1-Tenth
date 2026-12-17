"""Check Fall 2026 evidence tables offline. No network, ROS or vehicle dependencies."""

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def rows(filename):
    with (ROOT / filename).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def main():
    synthetic = rows("2026-11-27-synthetic-localization.csv")
    require(len(synthetic) == 6 and all(int(r["repetitions"]) == 2 for r in synthetic),
            "Expected six synthetic conditions and 12 trials")
    require([float(r["final_xy_mm"]) for r in synthetic] ==
            [11.50, 11.50, 11.44, 16.20, 6.87, 8.84], "Check Table 4 planar errors")
    pairs = rows("2026-12-10-map-comparison.csv")
    require(len(pairs) == 5, "Expected five archived map pairs")
    for pair in pairs:
        same = pair["chanky_sha256"] == pair["yahboom_sha256"]
        require(same == (pair["equal_bytes"] == "1"), pair["asset"])
        require(same == (not pair["asset"].endswith("_centerline.csv")), pair["asset"])
    forward, = [r for r in pairs if r["equal_bytes"] == "0"]
    require(int(forward["chanky_bytes"]) - int(forward["yahboom_bytes"]) == 501
            and forward["equal_after_crlf_to_lf"] == "1"
            and forward["chanky_file_id16"] != forward["yahboom_file_id16"],
            "Check forward CSV representation")
    data = rows("2026-12-13-reported-simulation-summary.csv")
    expected = {"successful_overtakes": ("overtakes", 10, 4),
                "episodes_with_collision": ("episodes", 10, 14),
                "path_selection_time": ("ms", 6.3, 0.7)}
    actual = {r["metric"]: (r["unit"], float(r["previous_policy"]),
                            float(r["weighted_cost_policy"])) for r in data}
    require(len(data) == 3 and actual == expected, "Check reported aggregates")
    field = rows("field-observations.csv")
    require(len(field) == 9 and all((ROOT.parent / r["source"]).is_file() for r in field),
            "Missing field source")
    require(any(r["signal"] == "passes" and r["value"] == "0" and
                r["unit"] == "passes" for r in field), "Missing moving-lead result")
    print("PASS: four evidence tables. No vehicle or simulation was run.")


if __name__ == "__main__":
    main()
