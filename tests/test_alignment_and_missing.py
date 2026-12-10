"""Unit tests for unaligned trading dates and missing values across three series."""

import numpy as np
import pandas as pd

from tests.marketpulse_core import align_three_series


def test_unaligned_dates_keep_only_common_dates(unaligned_three_series):
    """Series with different trading calendars align strictly on their common dates."""
    series_a, series_b, benchmark = unaligned_three_series

    aligned = align_three_series(series_a, series_b, benchmark)

    expected_dates = pd.DatetimeIndex(["2026-01-05", "2026-01-07"], name="Date")
    assert aligned.index.equals(expected_dates)
    assert aligned["instrument_a"].tolist() == [100.0, 105.0]
    assert aligned["instrument_b"].tolist() == [200.0, 204.0]
    assert aligned["benchmark"].tolist() == [50.0, 52.0]


def test_missing_values_drop_strategy(series_with_missing_values):
    """Default 'drop' strategy removes any date where at least one series has NaN."""
    series_a, series_b, benchmark = series_with_missing_values

    aligned = align_three_series(series_a, series_b, benchmark, missing_strategy="drop")

    expected_dates = pd.DatetimeIndex(["2026-01-05", "2026-01-09"], name="Date")
    assert aligned.index.equals(expected_dates)
    assert not aligned.isna().any().any()
    assert aligned["instrument_a"].tolist() == [100.0, 120.0]
    assert aligned["instrument_b"].tolist() == [200.0, 220.0]
    assert aligned["benchmark"].tolist() == [50.0, 54.0]


def test_missing_values_ffill_strategy(series_with_missing_values):
    """Forward-fill strategy propagates prior valid prices and drops any remaining leading NaNs."""
    series_a, series_b, benchmark = series_with_missing_values

    aligned = align_three_series(series_a, series_b, benchmark, missing_strategy="ffill")

    assert len(aligned) == 5
    assert not aligned.isna().any().any()
    assert aligned["instrument_a"].tolist() == [100.0, 100.0, 110.0, 115.0, 120.0]
    assert aligned["instrument_b"].tolist() == [200.0, 205.0, 205.0, 215.0, 220.0]
    assert aligned["benchmark"].tolist() == [50.0, 51.0, 52.0, 52.0, 54.0]


def test_leading_missing_values_removed_even_with_ffill():
    """Leading NaNs cannot be forward-filled and are excluded from the aligned output."""
    dates = pd.date_range("2026-01-05", periods=4, freq="B", name="Date")
    series_a = pd.Series([np.nan, 100.0, 105.0, 110.0], index=dates, name="instrument_a")
    series_b = pd.Series([200.0, 202.0, 204.0, 206.0], index=dates, name="instrument_b")
    benchmark = pd.Series([50.0, 51.0, 52.0, 53.0], index=dates, name="benchmark")

    aligned = align_three_series(series_a, series_b, benchmark, missing_strategy="ffill")

    assert len(aligned) == 3
    assert aligned.index[0] == pd.Timestamp("2026-01-06")
    assert not aligned.isna().any().any()
