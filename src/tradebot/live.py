"""Runs the bot live separate from the backtesting code."""

import argparse
import sys
from datetime import date, timedelta

from tradebot.data import get_prices
from tradebot.strategy import moving_average_signals


def todays_signal(ticker):
    start = date.today() - timedelta(days=120)
    prices = get_prices(ticker, start, date.today(), use_cache=False)
    if prices.empty:
        raise ValueError(f"no price data returned for {ticker}")
    signals = moving_average_signals(prices, 20, 50)
    return signals.iloc[-1]


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print today's MA crossover signal for one ticker")
    parser.add_argument("--ticker", default="AAPL")
    args = parser.parse_args(argv)
    try:
        signal = todays_signal(args.ticker)
    except ValueError as err:
        print(f"error: {err}", file=sys.stderr)
        sys.exit(1)
    print(signal)


if __name__ == "__main__":
    main()
