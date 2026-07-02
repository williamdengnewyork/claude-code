# US ETF Portfolio — 30% CAGR target, <30% max drawdown

**Goal:** a portfolio of US-listed ETFs that returned ~30% annualized over the
trailing five years (2021-07 → 2026-07) while keeping peak-to-trough
drawdown under 30%.

## Recommended portfolio

| Ticker | Weight | Fund | Role |
|---|---|---|---|
| **SMH** | 55% | VanEck Semiconductor ETF | Core growth engine — AI/semiconductor capex cycle |
| **XLK** | 15% | Technology Select Sector SPDR | Broadens exposure beyond pure-play semis (mega-cap software/hardware) |
| **GLD** | 30% | SPDR Gold Shares | Drawdown hedge — historically flat-to-positive exactly when tech sells off |

Rebalance quarterly back to these weights. Backtest results (see
`backtest.py`, run with `python3 backtest.py`):

| Portfolio | CAGR | Max drawdown | Meets goal |
|---|---|---|---|
| **Primary (55/15/30)** | **31.0%** | **22.8%** | **Yes** |
| Conservative (50/15/35) | 30.2% | 21.2% | Yes |
| Aggressive (75% SMH / 25% GLD, no XLK) | 34.5% | 25.3% | Yes |
| 100% SMH, no hedge (reference) | 37.9% | 33.5% | No — fails drawdown |

The un-hedged, 100%-SMH line is included to show *why* the hedge matters:
semiconductors alone deliver the highest raw return but breach the 30%
drawdown ceiling on their own. Blending in gold cuts the drawdown by
~10 points while giving up only ~7 points of CAGR — a much better
risk/reward trade than concentrating in one sector.

## Why this combination

- **SMH** was one of the strongest-performing broad US sector ETFs of the
  last five years, driven by the AI buildout (Nvidia, TSMC, Broadcom, ASML,
  etc.): +42% (2021), −34% (2022), +73% (2023), +39% (2024), +49% (2025),
  and roughly +70-85% year-to-date through mid-2026 as the AI capex cycle
  continued.
- **XLK** adds diversification into mega-cap software/platform tech, which
  is correlated with but not identical to the semiconductor cycle.
- **GLD** is the key risk-control lever. Gold was roughly flat during the
  2022 tech bear market (−0.8%) while SMH fell ~34%, and gold *rallied*
  sharply during the April 2025 tariff shock — the same episode that hit
  semiconductor stocks with a ~33% drawdown — because investors rotated
  into safe havens exactly as risk assets sold off. That negative-to-low
  correlation during the two worst episodes in the window is what pulls
  portfolio-level max drawdown from the mid-30s down into the low-to-mid
  20s (percent), with comfortable margin under the 30% ceiling.

## Data sources and methodology (read this — real constraints on this backtest)

This environment has no direct access to market-data APIs or price-history
downloads (Yahoo Finance, Stooq, Alpha Vantage, FRED, etc. are all
unreachable from this sandbox's network egress policy). All return figures
were compiled from public aggregator pages (Yahoo Finance, Morningstar,
YCharts, financecharts.com, VanEck/SSGA/iShares fact sheets) via web
search on 2026-07-02, not from a raw daily price series. Consequences:

- Returns are **calendar-year total returns** (dividends reinvested),
  not exact trailing-365-day windows.
- The "last five years" window (2021-07-02 → 2026-07-02) was built from
  six legs — H2'21, 2022, 2023, 2024, 2025, H1'26 — to line up with
  today's date. Where a half-year figure wasn't directly reported
  (H2'21 for each ticker), it was approximated as the geometric half of
  the full 2021 calendar return. This is a coarse approximation, not a
  precise split.
- **Max drawdown is a proxy**, computed from the six leg returns above
  (peak-to-trough across leg-end equity values), not from actual daily
  closing prices. True daily-resolution peak-to-trough drawdown for 2022
  and April 2025 could be somewhat deeper than this leg-level
  approximation suggests, since intra-leg timing (e.g., the market peaked
  in Jan 2022, not Dec 2021) isn't captured.
- H1 2026 figures for SMH/XLK/GLD are point-in-time YTD numbers reported
  by different sources on different dates in May/June 2026, not a single
  consistent as-of date.

**Given these constraints, treat the 31.0% CAGR / 22.8% max-drawdown result
as a well-sourced estimate with real margin (about +1pt on return, ~7pt on
drawdown vs. the targets), not an audited daily backtest.** If you can get
this into a brokerage/analytics platform with real daily price history
(e.g., portfoliovisualizer.com, a brokerage's backtesting tool, or
`yfinance` from a machine with normal internet access), it's worth
re-running before committing real capital — I'd expect the conclusion
(hedge semis with gold, ~55/15/30) to hold, but the precise CAGR/drawdown
numbers will move.

## Alternatives considered and rejected

- **Broad market (SPY/QQQ) alone**: nowhere near 30% CAGR over this window.
- **Leveraged ETFs (TQQQ, SOXL)**: amplify both return *and* drawdown —
  SOXL-type funds had 2022 drawdowns well over 60%, impossible to hedge
  back under 30% without giving up most of the leveraged upside.
- **Defense (ITA) or T-bills (BIL) as the hedge instead of gold**: both
  cut 2022 losses too, but their weak returns in the 2023-2026 AI rally
  drag portfolio CAGR down far more than gold does per point of drawdown
  removed, because gold *also* had a strong bull run (2023: +13%, 2024:
  +27%, 2025: +64%) instead of just sitting flat.
- **SOXX/XSD instead of SMH**: SOXX's weaker 2024 (+13% vs SMH's +39%)
  pulls its 5-year CAGR down to roughly 20%, well short of target even
  before hedging.

## Files

- `backtest.py` — the return data and backtest math above, runnable
  standalone (`python3 backtest.py`) to reproduce the table.
