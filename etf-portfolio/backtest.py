#!/usr/bin/env python3
"""Backtest a US ETF portfolio against a 30% CAGR / <30% max-drawdown target.

Historical returns below were compiled from public performance data
(Yahoo Finance, Morningstar, VanEck/SSGA/iShares fact sheets, YCharts,
financecharts.com) gathered via web research on 2026-07-02, since this
environment has no direct market-data API access. Full-year figures are
calendar-year total returns; the 2021 and 2026 columns are split into
half-year legs (H2'21 and H1'26) so the six legs below cover the trailing
five years (2021-07-02 -> 2026-07-02) requested by the task. Each
full-year return is split into equal-length legs geometrically
(sqrt of the gross return) where a half-year figure wasn't directly
reported; this is a coarse approximation made necessary by the lack of
daily price history, not a precise peak-to-trough calculation.
"""

import math

# label -> (SMH, XLK, GLD) percent return for that leg
LEGS = {
    "H2'21": (19.20, 16.08, -2.09),   # sqrt(full-year 2021 gross return) - 1
    "2022":  (-33.53, -27.73, -0.77),
    "2023":  (73.37, 56.02, 12.69),
    "2024":  (39.10, 21.63, 26.66),
    "2025":  (49.17, 24.60, 63.68),
    "H1'26": (75.00, 27.50, 5.00),    # reported YTD-through-June figures
}

TICKERS = ["SMH", "XLK", "GLD"]

PORTFOLIOS = {
    "Primary (55/15/30)": {"SMH": 0.55, "XLK": 0.15, "GLD": 0.30},
    "Conservative (50/15/35)": {"SMH": 0.50, "XLK": 0.15, "GLD": 0.35},
    "Aggressive (75/0/25, no XLK)": {"SMH": 0.75, "XLK": 0.0, "GLD": 0.25},
    "100% SMH (no hedge, reference)": {"SMH": 1.0, "XLK": 0.0, "GLD": 0.0},
}


def leg_return(weights, leg):
    idx = {"SMH": 0, "XLK": 1, "GLD": 2}
    return sum(weights[t] * leg[idx[t]] / 100.0 for t in TICKERS)


def backtest(weights):
    equity = [1.0]
    for label, leg in LEGS.items():
        r = leg_return(weights, leg)
        equity.append(equity[-1] * (1 + r))

    years = 5.0
    cagr = equity[-1] ** (1 / years) - 1

    peak = equity[0]
    max_dd = 0.0
    for v in equity:
        peak = max(peak, v)
        dd = (peak - v) / peak
        max_dd = max(max_dd, dd)

    return equity, cagr, max_dd


def main():
    print(f"{'Portfolio':35s} {'CAGR':>8s} {'MaxDD':>8s} {'Meets goal?':>12s}")
    print("-" * 66)
    for name, weights in PORTFOLIOS.items():
        equity, cagr, max_dd = backtest(weights)
        meets = cagr >= 0.30 and max_dd < 0.30
        print(f"{name:35s} {cagr*100:7.1f}% {max_dd*100:7.1f}% {'YES' if meets else 'no':>12s}")

    print()
    print("Leg-by-leg equity curve for the primary portfolio (55% SMH / 15% XLK / 30% GLD):")
    equity, cagr, max_dd = backtest(PORTFOLIOS["Primary (55/15/30)"])
    labels = ["start"] + list(LEGS.keys())
    for label, v in zip(labels, equity):
        print(f"  {label:8s} equity index = {v:.3f}")


if __name__ == "__main__":
    main()
