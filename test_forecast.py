import unittest
from unittest.mock import patch

import pandas as pd

from app import backtest_forecast


class BacktestTests(unittest.TestCase):
    def setUp(self):
        self.prices = pd.Series([10, 20, 30, 40, 50, 60], index=pd.date_range("2025-01-31", periods=6, freq="ME"))

    def test_three_month_origin_excludes_future_observations(self):
        with patch("app.forecast_monthly", return_value=([35, 40, 45], "test")) as model:
            result = backtest_forecast(self.prices, 3)
        self.assertEqual(model.call_args.args[0].tolist(), [10, 20, 30])
        self.assertEqual(model.call_args.kwargs["steps"], 3)
        self.assertEqual(result["Forecast absolute error"].tolist(), [15])
        self.assertEqual(result["Last price absolute error"].tolist(), [30])

    def test_missing_origin_or_target_is_not_scored(self):
        for index in (2, 5):
            prices = self.prices.copy()
            prices.iloc[index] = float("nan")
            self.assertTrue(backtest_forecast(prices, 3).empty)

    def test_constant_series_reports_actual_method(self):
        result = backtest_forecast(self.prices * 0 + 10)
        self.assertEqual(result["Method"].unique().tolist(), ["Last observed price"])
        self.assertEqual(result["Forecast absolute error"].sum(), 0)
