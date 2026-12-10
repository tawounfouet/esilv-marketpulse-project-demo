"""Deterministic local financial fixtures for MarketPulse unit tests.

All fixtures use offline, hardcoded synthetic data (no Yahoo Finance network calls).
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import pytest


@pytest.fixture
def deterministic_dates() -> pd.DatetimeIndex:
    """Five consecutive business days for deterministic financial tests."""
    return pd.date_range("2026-01-05", periods=5, freq="B", name="Date")


@pytest.fixture
def three_series_df(deterministic_dates: pd.DatetimeIndex) -> pd.DataFrame:
    """Aligned deterministic price DataFrame for Instrument A, Instrument B, and Benchmark.

    Values are chosen for exact mental verification:
    - instrument_a: 100 -> 110 (+10%) -> 121 (+10%) -> 108.9 (-10%) -> 120 (+10.1928...%, total +20%)
    - instrument_b: 200 -> 210 (+5%)  -> 200 -> 220 -> 210 (total +5%)
    - benchmark:    50  -> 55 (+10%)  -> 55 (0%) -> 60.5 (+10%) -> 55 (total +10%)
    """
    return pd.DataFrame(
        {
            "instrument_a": [100.0, 110.0, 121.0, 108.9, 120.0],
            "instrument_b": [200.0, 210.0, 200.0, 220.0, 210.0],
            "benchmark": [50.0, 55.0, 55.0, 60.5, 55.0],
        },
        index=deterministic_dates,
    )


@pytest.fixture
def raw_three_series_dict() -> dict[str, pd.DataFrame]:
    """Raw DataFrames simulating three separate instrument downloads with duplicates and unsorted rows."""
    return {
        "instrument_a": pd.DataFrame(
            {
                "Date": ["2026-01-07", "2026-01-05", "2026-01-06", "2026-01-06"],
                "Close": [121.0, 100.0, 109.0, 110.0],
            }
        ),
        "instrument_b": pd.DataFrame(
            {
                "Date": ["2026-01-05", "2026-01-06", "2026-01-07"],
                "Close": [200.0, 210.0, 200.0],
            }
        ),
        "benchmark": pd.DataFrame(
            {
                "Date": ["2026-01-05", "2026-01-06", "2026-01-07"],
                "Close": [50.0, 55.0, 55.0],
            }
        ),
    }


@pytest.fixture
def unaligned_three_series() -> tuple[pd.Series, pd.Series, pd.Series]:
    """Three price series with different trading calendars (non-overlapping dates)."""
    series_a = pd.Series(
        [100.0, 102.0, 105.0, 107.0],
        index=pd.to_datetime(["2026-01-05", "2026-01-06", "2026-01-07", "2026-01-08"]),
        name="instrument_a",
    )
    series_b = pd.Series(
        [200.0, 204.0, 208.0],
        index=pd.to_datetime(["2026-01-05", "2026-01-07", "2026-01-09"]),
        name="instrument_b",
    )
    benchmark = pd.Series(
        [50.0, 51.0, 52.0, 53.0],
        index=pd.to_datetime(["2026-01-05", "2026-01-06", "2026-01-07", "2026-01-09"]),
        name="benchmark",
    )
    return series_a, series_b, benchmark


@pytest.fixture
def series_with_missing_values() -> tuple[pd.Series, pd.Series, pd.Series]:
    """Three aligned-date series containing NaN gaps on different days."""
    dates = pd.date_range("2026-01-05", periods=5, freq="B", name="Date")
    series_a = pd.Series([100.0, np.nan, 110.0, 115.0, 120.0], index=dates, name="instrument_a")
    series_b = pd.Series([200.0, 205.0, np.nan, 215.0, 220.0], index=dates, name="instrument_b")
    benchmark = pd.Series([50.0, 51.0, 52.0, np.nan, 54.0], index=dates, name="benchmark")
    return series_a, series_b, benchmark
