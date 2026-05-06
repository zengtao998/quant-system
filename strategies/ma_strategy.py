from backtesting import Backtest, Strategy
from backtesting.lib import crossover
from backtesting.test import SMA

import yfinance as yf
import pandas as pd


class SmaCross(Strategy):

    n1 = 20
    n2 = 50

    def init(self):

        close = self.data.Close

        self.sma1 = self.I(SMA, close, self.n1)
        self.sma2 = self.I(SMA, close, self.n2)

    def next(self):

        if crossover(self.sma1, self.sma2):
            if not self.position:
                self.buy(size=0.95)
            

        elif crossover(self.sma2, self.sma1):
            if self.position:
                self.position.close()

# Load cleaned CSV
data = pd.read_csv(
    "data/aapl.csv",
    parse_dates=True,
    index_col=0
)

bt = Backtest(
    data,
    SmaCross,
    cash=10000,
    commission=.002,
    finalize_trades=True
)

stats = bt.run()

stats.to_csv("reports/week1/ma_strategy_stats.csv")

bt.plot(
    filename='reports/week1/ma_strategy_report.html',
    plot_return=True,
    plot_equity=True
)