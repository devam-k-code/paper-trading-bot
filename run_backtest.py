import argparse
from datetime import date

import matplotlib.pyplot as plt

from tradebot.data import get_prices
from tradebot.strategy import moving_average_signals, momentum_signals, rsi, rsi_signals
from tradebot.backtest import backtest, count_trades
from tradebot.metrics import total_return, max_drawdown, sharpe_ratio


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Backtest strategies on one ticker")
    parser.add_argument("--ticker", default="AAPL")
    parser.add_argument("--start", default="2020-01-01")
    parser.add_argument("--end", default="2026-01-01")
    parser.add_argument("--cost", type=float, default=0.0)
    parser.add_argument("--out", default="backtest.png")
    parser.add_argument("--short", type=int, default=20)
    parser.add_argument("--long", type=int, default=50)
    args = parser.parse_args(argv)
    if date.fromisoformat(args.start) >= date.fromisoformat(args.end):
        parser.error("--start must be before --end")
    if args.cost < 0:
        parser.error("--cost must not be negative")
    if args.short >= args.long:
        parser.error("--short must be less than --long")
    return args


def main(argv=None):
    args = parse_args(argv)

    prices = get_prices(args.ticker, args.start, args.end)
    signals = moving_average_signals(prices, args.short, args.long)
    equity = backtest(prices, signals, cost=args.cost)
    momentum = momentum_signals(prices, 60)
    momentum_equity = backtest(prices, momentum, cost=args.cost)
    rsi_sig = rsi_signals(prices, 14)
    rsi_equity = backtest(prices, rsi_sig, cost=args.cost)

    buy_hold = prices / prices.iloc[0]
    rsi_values = rsi(prices, 14)

    print(f"MA crossover  return: {total_return(equity):.2f}  drawdown: {max_drawdown(equity):.2f}  sharpe: {sharpe_ratio(equity):.2f}  trades: {count_trades(signals)}")
    print(f"Buy and Hold  return: {total_return(buy_hold):.2f}  drawdown: {max_drawdown(buy_hold):.2f}  sharpe: {sharpe_ratio(buy_hold):.2f}")
    print(f"Momentum  return: {total_return(momentum_equity):.2f}  drawdown: {max_drawdown(momentum_equity):.2f}  sharpe: {sharpe_ratio(momentum_equity):.2f}  trades: {count_trades(momentum)}")
    print(f"RSI signals (14)  return: {total_return(rsi_equity):.2f}  drawdown: {max_drawdown(rsi_equity):.2f}  sharpe: {sharpe_ratio(rsi_equity):.2f}  trades: {count_trades(rsi_sig)}")
    print(f"RSI (14)  last: {rsi_values.iloc[-1]:.2f}")

    fig, (ax, ax_rsi) = plt.subplots(2, 1, sharex=True, height_ratios=[3, 1])
    ax.plot(equity, label=f"MA crossover ({args.short}/{args.long})")
    ax.plot(buy_hold, label="Buy and hold")
    ax.plot(momentum_equity, label="Momentum (60)")
    ax.plot(rsi_equity, label="RSI signals (14)")
    ax.legend()
    ax.set_title(f"{args.ticker} {args.start} to {args.end}: growth of $1")
    ax.set_ylabel("Value of $1")
    ax_rsi.plot(rsi_values, color="gray", label="RSI (14)")
    ax_rsi.axhline(50, color="gray", linestyle="--", linewidth=0.8)
    ax_rsi.set_ylabel("RSI")
    ax_rsi.set_ylim(0, 100)
    fig.savefig(args.out)


if __name__ == "__main__":
    main()
