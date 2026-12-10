"""Reference financial data-processing and analytics helpers for unit tests."""

from __future__ import annotations

import numpy as np
import pandas as pd


REQUIRED_COLUMNS = ("instrument_a", "instrument_b", "benchmark")


def clean_price_series(
    df: pd.DataFrame,
    date_col: str = "Date",
    price_col: str = "Close",
    name: str = "series",
) -> pd.Series:
    """Clean and normalize a raw price DataFrame into a sorted DatetimeIndex Series."""
    if not isinstance(df, pd.DataFrame) or df.empty:
        raise ValueError(f"Input DataFrame for '{name}' must not be empty.")

    if date_col not in df.columns or price_col not in df.columns:
        raise ValueError(f"Missing required columns '{date_col}' or '{price_col}'.")

    working = df[[date_col, price_col]].copy()

    try:
        working[date_col] = pd.to_datetime(working[date_col], format="mixed")
    except (ValueError, TypeError) as exc:
        raise ValueError(f"Invalid date values in '{name}'.") from exc

    if working[date_col].isna().any():
        raise ValueError(f"Null dates found in '{name}'.")

    try:
        working[price_col] = pd.to_numeric(working[price_col], errors="raise")
    except (ValueError, TypeError) as exc:
        raise ValueError(f"Non-numeric price values in '{name}'.") from exc

    working = working.sort_values(date_col)
    working = working.drop_duplicates(subset=[date_col], keep="last")

    series = pd.Series(
        working[price_col].to_numpy(dtype=float),
        index=pd.DatetimeIndex(working[date_col], name="Date"),
        name=name,
    )

    if (series.dropna() <= 0).any():
        raise ValueError(f"Prices in '{name}' must be strictly positive.")

    return series


def align_three_series(
    series_a: pd.Series,
    series_b: pd.Series,
    benchmark: pd.Series,
    missing_strategy: str = "drop",
) -> pd.DataFrame:
    """Align Instrument A, Instrument B, and Benchmark onto common trading dates."""
    for label, s in zip(REQUIRED_COLUMNS, (series_a, series_b, benchmark)):
        if not isinstance(s, pd.Series) or s.empty:
            raise ValueError(f"Series '{label}' must be a non-empty pandas Series.")
        if not isinstance(s.index, pd.DatetimeIndex):
            raise ValueError(f"Series '{label}' must have a DatetimeIndex.")

    if missing_strategy not in {"drop", "ffill"}:
        raise ValueError(f"Unsupported missing_strategy: '{missing_strategy}'.")

    combined = pd.concat(
        [
            series_a.rename("instrument_a"),
            series_b.rename("instrument_b"),
            benchmark.rename("benchmark"),
        ],
        axis=1,
        join="inner",
    ).sort_index()

    if missing_strategy == "ffill":
        combined = combined.ffill().dropna(how="any")
    else:
        combined = combined.dropna(how="any")

    if len(combined) < 2:
        raise ValueError("Aligned dataset must contain at least 2 common valid observations.")

    return combined


def _validate_price_frame(prices: pd.DataFrame) -> None:
    """Validate that a price DataFrame is non-empty, numeric, finite, and positive."""
    if not isinstance(prices, pd.DataFrame) or prices.empty:
        raise ValueError("Price DataFrame must not be empty.")
    if len(prices) < 2:
        raise ValueError("Price DataFrame must contain at least 2 rows.")
    if prices.isna().any().any():
        raise ValueError("Price DataFrame must not contain missing values.")
    if not np.isfinite(prices.to_numpy(dtype=float)).all():
        raise ValueError("Price DataFrame must contain only finite numbers.")
    if (prices <= 0).any().any():
        raise ValueError("All prices must be strictly positive.")


def compute_daily_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Compute daily simple returns: R_t = (P_t / P_{t-1}) - 1."""
    _validate_price_frame(prices)
    return prices.pct_change().dropna(how="all")


def compute_cumulative_returns(daily_returns: pd.DataFrame) -> pd.DataFrame:
    """Compute cumulative returns from daily returns: (1 + R_t).cumprod() - 1."""
    if not isinstance(daily_returns, pd.DataFrame) or daily_returns.empty:
        raise ValueError("Daily returns DataFrame must not be empty.")
    if daily_returns.isna().any().any():
        raise ValueError("Daily returns DataFrame must not contain missing values.")
    return (1.0 + daily_returns).cumprod() - 1.0


def normalize_base_100(prices: pd.DataFrame) -> pd.DataFrame:
    """Normalize all price series to base 100: I_t = 100 * (P_t / P_0)."""
    _validate_price_frame(prices)
    initial_prices = prices.iloc[0]
    if (initial_prices <= 0).any():
        raise ValueError("Initial prices must be strictly positive for base-100 normalization.")
    return 100.0 * prices.div(initial_prices, axis=1)


def compute_performance_kpis(
    prices: pd.DataFrame,
    benchmark_col: str = "benchmark",
) -> dict[str, dict[str, float]]:
    """Compute total return and benchmark-relative outperformance for each series."""
    _validate_price_frame(prices)
    if benchmark_col not in prices.columns:
        raise ValueError(f"Benchmark column '{benchmark_col}' not found.")

    total_returns = (prices.iloc[-1] / prices.iloc[0]) - 1.0
    bench_return = float(total_returns[benchmark_col])

    kpis: dict[str, dict[str, float]] = {}
    for col in prices.columns:
        col_return = float(total_returns[col])
        kpis[col] = {
            "total_return": col_return,
            "relative_performance": col_return - bench_return,
        }
    return kpis
