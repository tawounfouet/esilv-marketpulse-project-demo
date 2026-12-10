"""Unit tests for error cases and invalid inputs."""

import numpy as np
import pandas as pd
import pytest

from tests.marketpulse_core import (
    align_three_series,
    clean_price_series,
    compute_cumulative_returns,
    compute_daily_returns,
    compute_performance_kpis,
    normalize_base_100,
)


def test_clean_price_series_rejects_empty_dataframe():
    with pytest.raises(ValueError, match="must not be empty"):
        clean_price_series(pd.DataFrame())


def test_clean_price_series_rejects_missing_columns():
    df = pd.DataFrame({"Date": ["2026-01-05"], "Price": [100.0]})
    with pytest.raises(ValueError, match="Missing required columns"):
        clean_price_series(df)


def test_clean_price_series_rejects_invalid_dates():
    df = pd.DataFrame({"Date": ["not-a-date", "2026-01-06"], "Close": [100.0, 101.0]})
    with pytest.raises(ValueError, match="Invalid date values"):
        clean_price_series(df)


def test_clean_price_series_rejects_non_numeric_prices():
    df = pd.DataFrame({"Date": ["2026-01-05", "2026-01-06"], "Close": ["abc", 101.0]})
    with pytest.raises(ValueError, match="Non-numeric price values"):
        clean_price_series(df)


@pytest.mark.parametrize("bad_price", [0.0, -15.0])
def test_clean_price_series_rejects_non_positive_prices(bad_price):
    df = pd.DataFrame({"Date": ["2026-01-05", "2026-01-06"], "Close": [100.0, bad_price]})
    with pytest.raises(ValueError, match="strictly positive"):
        clean_price_series(df)


def test_align_rejects_non_datetime_index():
    s1 = pd.Series([100.0, 101.0], index=[0, 1])
    s2 = pd.Series([200.0, 201.0], index=pd.date_range("2026-01-05", periods=2, freq="B"))
    s3 = pd.Series([50.0, 51.0], index=pd.date_range("2026-01-05", periods=2, freq="B"))
    with pytest.raises(ValueError, match="DatetimeIndex"):
        align_three_series(s1, s2, s3)


def test_align_rejects_unsupported_strategy(unaligned_three_series):
    series_a, series_b, benchmark = unaligned_three_series
    with pytest.raises(ValueError, match="Unsupported missing_strategy"):
        align_three_series(series_a, series_b, benchmark, missing_strategy="interpolate")


def test_align_rejects_insufficient_common_dates():
    s1 = pd.Series([100.0, 101.0], index=pd.to_datetime(["2026-01-05", "2026-01-06"]))
    s2 = pd.Series([200.0, 201.0], index=pd.to_datetime(["2026-01-05", "2026-01-07"]))
    s3 = pd.Series([50.0, 51.0], index=pd.to_datetime(["2026-01-05", "2026-01-08"]))
    with pytest.raises(ValueError, match="at least 2 common valid observations"):
        align_three_series(s1, s2, s3)


def test_analytics_reject_single_row_or_empty_dataframe(three_series_df):
    with pytest.raises(ValueError, match="must not be empty"):
        compute_daily_returns(pd.DataFrame())

    single_row = three_series_df.iloc[[0]]
    with pytest.raises(ValueError, match="at least 2 rows"):
        compute_daily_returns(single_row)
    with pytest.raises(ValueError, match="at least 2 rows"):
        normalize_base_100(single_row)


def test_analytics_reject_missing_or_infinite_values(three_series_df):
    with_nan = three_series_df.copy()
    with_nan.iloc[2, 0] = np.nan
    with pytest.raises(ValueError, match="missing values"):
        compute_daily_returns(with_nan)

    with_inf = three_series_df.copy()
    with_inf.iloc[1, 1] = np.inf
    with pytest.raises(ValueError, match="finite numbers"):
        normalize_base_100(with_inf)


def test_base_100_rejects_zero_initial_price(three_series_df):
    zero_start = three_series_df.copy()
    zero_start.iloc[0, 0] = 0.0
    with pytest.raises(ValueError, match="strictly positive"):
        normalize_base_100(zero_start)


def test_cumulative_returns_rejects_empty_or_nan():
    with pytest.raises(ValueError, match="must not be empty"):
        compute_cumulative_returns(pd.DataFrame())

    df = pd.DataFrame({"instrument_a": [0.1, np.nan]})
    with pytest.raises(ValueError, match="missing values"):
        compute_cumulative_returns(df)


def test_kpis_reject_missing_benchmark_column(three_series_df):
    no_bench = three_series_df.drop(columns=["benchmark"])
    with pytest.raises(ValueError, match="Benchmark column 'benchmark' not found"):
        compute_performance_kpis(no_bench)
