from __future__ import annotations

import argparse
import json
from itertools import product
from math import exp
from pathlib import Path

from alignment_workflow import run_alignment_workflow

Position = tuple[float, float, float]


def simulated_signal(position: Position) -> float:
    """Return a synthetic score for one position in arbitrary units."""
    target = (1.3, -0.8, 0.6)
    scales = (1.1, 0.9, 0.7)
    squared_distance = sum(
        ((coordinate - peak) / scale) ** 2
        for coordinate, peak, scale in zip(position, target, scales)
    )
    return exp(-squared_distance)


def find_alignment(center: Position, radius: float) -> tuple[Position, float]:
    step = radius / 2
    candidates = (
        (center[0] + dx * step, center[1] + dy * step, center[2] + dz * step)
        for dx, dy, dz in product(range(-2, 3), repeat=3)
    )
    best_position = max(candidates, key=simulated_signal)
    return best_position, simulated_signal(best_position)


def calibrate() -> dict[str, float]:
    low_reading, high_reading = 0.19, 0.83
    verification_reading, expected_value = 0.51, 0.5
    corrected = (verification_reading - low_reading) / (high_reading - low_reading)
    return {
        "verification_expected": expected_value,
        "verification_raw": verification_reading,
        "verification_corrected": corrected,
        "absolute_error_before": abs(verification_reading - expected_value),
        "absolute_error_after": abs(corrected - expected_value),
    }


def run_demo() -> dict:
    position = (0.0, 0.0, 0.0)
    initial_score = simulated_signal(position)
    windows = (2.0, 0.8, 0.3)

    def align(radius: float) -> dict:
        nonlocal position
        position, score = find_alignment(position, radius)
        return {"radius": radius, "position": position, "score": score}

    def review(result: dict) -> bool:
        return result["radius"] == windows[-1]

    passes, calibration = run_alignment_workflow(windows, align, review, calibrate)
    return {
        "data": "synthetic",
        "initial_score": initial_score,
        "alignment_passes": passes,
        "calibration": calibration,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run an optical alignment simulation.")
    parser.add_argument("--output", type=Path, help="Optional path for the JSON report.")
    args = parser.parse_args()
    report = json.dumps(run_demo(), indent=2)
    if args.output is None:
        print(report)
    else:
        args.output.write_text(report + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
