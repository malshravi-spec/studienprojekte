"""Public example of an operator-guided alignment and calibration workflow."""

from collections.abc import Callable, Iterable
from typing import TypeVar

Alignment = TypeVar("Alignment")
Calibration = TypeVar("Calibration")
Window = TypeVar("Window")


def run_alignment_workflow(
    windows: Iterable[Window],
    align: Callable[[Window], Alignment],
    review: Callable[[Alignment], bool | None],
    calibrate: Callable[[], Calibration],
) -> tuple[list[Alignment], Calibration | None]:
    """Review each pass: True calibrates, False retries, and None stops."""
    passes = []
    for window in windows:
        result = align(window)
        passes.append(result)
        decision = review(result)
        if decision is True:
            return passes, calibrate()
        if decision is None:
            break
    return passes, None
