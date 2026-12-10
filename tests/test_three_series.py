"""Unit tests for handling the three MarketPulse financial series."""

import pandas as pd

from tests.marketpulse_core import align_three_series, clean_price_series


def test_clean_three_series_structure_and_deduplication(raw_three_series_dict):
    """All three raw series are cleaned, sorted chronologically, and deduplicated."""
    cleaned = {
        name: clean_price_series(df, name=name)
        for name, df in raw_three_series_dict.items()
    }

    assert set(cleaned.keys()) == {"instrument_a", "instrument_b", "benchmark"}

    for name, series in cleaned.items():
        assert isinstance(series, pd.Series)
        assert isinstance(series.index, pd.DatetimeIndex)
        assert series.index.is_monotonic_increasing
        assert series.index.is_unique
        assert series.dtype == float
        assert series.name == name

    # Duplicate 2026-01-06 in instrument_a should keep the last value (110.0, not 109.0).
    assert cleaned["instrument_a"].loc[pd.Timestamp("2026-01-06")] == 110.0


def test_three_series_aligned_dataframe_columns_and_determinism(raw_three_series_dict):
    """Cleaning and aligning the three series produces a deterministic 3-column DataFrame."""
    series_a = clean_price_series(raw_three_series_dict["instrument_a"], name="instrument_a")
    series_b = clean_price_series(raw_three_series_dict["instrument_b"], name="instrument_b")
    benchmark = clean_price_series(raw_three_series_dict["benchmark"], name="benchmark")

    aligned = align_three_series(series_a, series_b, benchmark)

    assert list(aligned.columns) == ["instrument_a", "instrument_b", "benchmark"]
    assert len(aligned) == 3
    assert aligned["instrument_a"].tolist() == [100.0, 110.0, 121.0]
    assert aligned["instrument_b"].tolist() == [200.0, 210.0, 200.0]
    assert aligned["benchmark"].tolist() == [50.0, 55.0, 55.0]
