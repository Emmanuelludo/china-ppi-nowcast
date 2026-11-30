"""Feature construction."""

import json

from .survey_alignment import build_feature_vintage, select_available_observations

__all__ = ["build_feature_vintage", "select_available_observations", "midpoint_first_windows"]


def midpoint_first_windows(root):
    path = root / "config" / "holiday_imputation.json"
    return json.loads(path.read_text())["midpoint_first_windows"] if path.exists() else []
