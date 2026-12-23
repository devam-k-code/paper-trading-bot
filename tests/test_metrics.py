import pandas as pd
import pytest
from tradebot.metrics import total_return, max_drawdown, sharpe_ratio, annualized_return


def test_total_return():
    equity_curve = pd.Series([1, 2, 3])
    result = total_return(equity_curve)
    assert result == 2

def test_max_drawdown():
    equity = pd.Series([1.0, 1.5, 1.2, 1.6, 1.1])
    output = max_drawdown(equity)
    assert output == -0.3125

def test_max_drawdown_rising_equity_is_zero():
    equity = pd.Series([1.0, 1.1, 1.2, 1.3, 1.4])
    assert max_drawdown(equity) == 0.0

def test_sharpe_ratio():
    equity = pd.Series([1.0, 0.9, 0.95, 0.8, 0.7])
    outcome = sharpe_ratio(equity)
    assert outcome < 0

def test_sharpe_ratio_flat_equity_is_zero():
    equity = pd.Series([1.0, 1.0, 1.0, 1.0])
    outcome = sharpe_ratio(equity)
    assert outcome == 0.0

def test_annualized_return_doubling_over_one_year_is_one():
    # 253 points = 252 steps, one trading year
    equity = pd.Series([2.0 ** (i / 252) for i in range(253)])
    outcome = annualized_return(equity)
    assert outcome == pytest.approx(1.0)

@pytest.mark.parametrize("values", [[], [1.0]])
def test_annualized_return_raises_on_fewer_than_two_points(values):
    with pytest.raises(ValueError):
        annualized_return(pd.Series(values, dtype=float))

@pytest.mark.parametrize("values", [[], [1.0]])
def test_total_return_raises_on_fewer_than_two_points(values):
    with pytest.raises(ValueError):
        total_return(pd.Series(values, dtype=float))