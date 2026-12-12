import argparse
from datetime import date

import matplotlib.pyplot as plt

from tradebot.data import get_prices
from tradebot.strategy import moving_average_signals, momentum_signals
from tradebot.backtest import backtest
from tradebot.metrics import total_return, max_drawdown, sharpe_ratio


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Backtest strategies on one ticker")
    parser.add_argument("--ticker", default="AAPL")
    parser.add_argument("--start", default="2020-01-01")
    parser.add_argument("--end", default="2026-01-01")
    parser.add_argument("--cost", type=float, default=0.0)
    parser.add_argument("--out", default="backtest.png")
    args = parser.parse_args(argv)
    if date.fromisoformat(args.start) >= date.fromisoformat(args.end):
        parser.error("--start must be before --end")
    if args.cost < 0:
        parser.error("--cost must not be negative")
    return args


def main(argv=None):
    args = parse_args(argv)

    prices = get_prices(args.ticker, args.start, args.end)
    signals = moving_average_signals(prices, 20, 50)
    equity = backtest(prices, signals, cost=args.cost)
    momentum = momentum_signals(prices, 60)
    momentum_equity = backtest(prices, momentum, cost=args.cost)

    buy_hold = prices / prices.iloc[0]

    print(f"MA crossover  return: {total_return(equity):.2f}  drawdown: {max_drawdown(equity):.2f}  sharpe: {sharpe_ratio(equity):.2f}")
    print(f"Buy and Hold  return: {total_return(buy_hold):.2f}  drawdown: {max_drawdown(buy_hold):.2f}  sharpe: {sharpe_ratio(buy_hold):.2f}")
    print(f"Momentum  return: {total_return(momentum_equity):.2f}  drawdown: {max_drawdown(momentum_equity):.2f}  sharpe: {sharpe_ratio(momentum_equity):.2f}")

    plt.plot(equity, label="MA crossover (20/50)")
    plt.plot(buy_hold, label="Buy and hold")
    plt.plot(momentum_equity, label="Momentum (60)")
    plt.legend()
    plt.title(f"{args.ticker} {args.start} to {args.end}: growth of $1")
    plt.ylabel("Value of $1")
    plt.savefig(args.out)


if __name__ == "__main__":
    main()
