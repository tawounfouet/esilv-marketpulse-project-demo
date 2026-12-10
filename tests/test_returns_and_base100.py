"""Unit tests for daily returns, cumulative returns, base 100, and relative KPIs."""

import pytest

from tests.marketpulse_core import (
    compute_cumulative_returns,
    compute_daily_returns,
    compute_performance_kpis,
    normalize_base_100,
)


def test_base_100_normalization(three_series_df):
    """All three normalized curves start at 100 and scale proportionally to initial price."""
    base_100 = normalize_base_100(three_series_df)

    assert base_100.iloc[0].to_dict() == pytest.approx(
        {"instrument_a": 100.0, "instrument_b": 100.0, "benchmark": 100.0}
    )
    assert base_100["instrument_a"].tolist() == pytest.approx([100.0, 110.0, 121.0, 108.9, 120.0])
    assert base_100["instrument_b"].tolist() == pytest.approx([100.0, 105.0, 100.0, 110.0, 105.0])
    assert base_100["benchmark"].tolist() == pytest.approx([100.0, 110.0, 110.0, 121.0, 110.0])


def test_daily_returns_calculation(three_series_df):
    """Daily returns follow R_t = P_t / P_{t-1} - 1 for all three series."""
    daily_returns = compute_daily_returns(three_series_df)

    assert len(daily_returns) == len(three_series_df) - 1
    assert daily_returns.iloc[0].to_dict() == pytest.approx(
        {"instrument_a": 0.10, "instrument_b": 0.05, "benchmark": 0.10}
    )
    assert daily_returns["instrument_a"].iloc[:3].tolist() == pytest.approx([0.10, 0.10, -0.10])
    assert daily_returns["benchmark"].tolist() == pytest.approx(
        [0.10, 0.0, 0.10, (55.0 / 60.5) - 1.0]
    )


def test_cumulative_returns_consistent_with_base_100(three_series_df):
    """Cumulative returns match (Base100 / 100) - 1 at every step."""
    daily_returns = compute_daily_returns(three_series_df)
    cum_returns = compute_cumulative_returns(daily_returns)
    base_100 = normalize_base_100(three_series_df)

    expected_from_base_100 = (base_100.iloc[1:] / 100.0) - 1.0
    for col in three_series_df.columns:
        assert cum_returns[col].tolist() == pytest.approx(expected_from_base_100[col].tolist())

    assert cum_returns.iloc[-1].to_dict() == pytest.approx(
        {"instrument_a": 0.20, "instrument_b": 0.05, "benchmark": 0.10}
    )


def test_performance_kpis_and_relative_outperformance(three_series_df):
    """Total returns and benchmark-relative outperformance match R_i - R_benchmark."""
    kpis = compute_performance_kpis(three_series_df)

    assert kpis["instrument_a"]["total_return"] == pytest.approx(0.20)
    assert kpis["instrument_b"]["total_return"] == pytest.approx(0.05)
    assert kpis["benchmark"]["total_return"] == pytest.approx(0.10)

    assert kpis["instrument_a"]["relative_performance"] == pytest.approx(0.10)
    assert kpis["instrument_b"]["relative_performance"] == pytest.approx(-0.05)
    assert kpis["benchmark"]["relative_performance"] == pytest.approx(0.0)
