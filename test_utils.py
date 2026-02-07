"""
Unit Tests for utils.py
Author: Ary HH (aryhharyanto@proton.me)

Run tests with: python test_utils.py
For pytest: pytest test_utils.py -v
"""

import unittest
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from utils import (
    calculate_win_rate,
    calculate_profit_factor,
    calculate_position_size,
    calculate_max_drawdown,
    calculate_rsi,
    calculate_correlation,
    calculate_sentiment_score,
    calculate_risk_reward_ratio
)


class TestTradingMetrics(unittest.TestCase):
    """Test trading metric calculations"""
    
    def setUp(self):
        """Setup test data"""
        self.trades_df = pd.DataFrame({
            'profit_loss': [100, -50, 200, -30, 150, -80, 300]
        })
    
    def test_win_rate(self):
        """Test win rate calculation"""
        win_rate = calculate_win_rate(self.trades_df)
        expected = (4 / 7) * 100  # 4 wins out of 7 trades
        self.assertAlmostEqual(win_rate, expected, places=2)
    
    def test_win_rate_empty(self):
        """Test win rate with empty dataframe"""
        empty_df = pd.DataFrame({'profit_loss': []})
        win_rate = calculate_win_rate(empty_df)
        self.assertEqual(win_rate, 0.0)
    
    def test_profit_factor(self):
        """Test profit factor calculation"""
        profit_factor = calculate_profit_factor(self.trades_df)
        gross_profit = 100 + 200 + 150 + 300  # 750
        gross_loss = 50 + 30 + 80  # 160
        expected = gross_profit / gross_loss
        self.assertAlmostEqual(profit_factor, expected, places=2)
    
    def test_profit_factor_no_losses(self):
        """Test profit factor when there are no losses"""
        all_wins = pd.DataFrame({'profit_loss': [100, 200, 150]})
        profit_factor = calculate_profit_factor(all_wins)
        self.assertEqual(profit_factor, 300)  # All profit, no losses
    
    def test_position_size(self):
        """Test position size calculation"""
        account_balance = 10000
        risk_percent = 2.0
        stop_loss_percent = 5.0
        
        position_size = calculate_position_size(
            account_balance, risk_percent, stop_loss_percent
        )
        
        expected = (10000 * 0.02) / 0.05  # 4000
        self.assertEqual(position_size, expected)
    
    def test_position_size_exceeds_balance(self):
        """Test position size doesn't exceed account balance"""
        position_size = calculate_position_size(10000, 10, 1)
        self.assertLessEqual(position_size, 10000)


class TestTechnicalIndicators(unittest.TestCase):
    """Test technical indicator calculations"""
    
    def setUp(self):
        """Setup test price data"""
        np.random.seed(42)
        self.prices = pd.Series([100 + i + np.random.randn() for i in range(50)])
    
    def test_rsi_range(self):
        """Test RSI values are in valid range (0-100)"""
        rsi = calculate_rsi(self.prices, period=14)
        valid_rsi = rsi[~rsi.isna()]
        
        self.assertTrue(all(valid_rsi >= 0))
        self.assertTrue(all(valid_rsi <= 100))
    
    def test_rsi_overbought(self):
        """Test RSI with strong uptrend"""
        uptrend = pd.Series([100 + i*2 for i in range(30)])
        rsi = calculate_rsi(uptrend, period=14)
        
        # RSI should be high (> 50) in strong uptrend
        self.assertGreater(rsi.iloc[-1], 50)
    
    def test_rsi_oversold(self):
        """Test RSI with strong downtrend"""
        downtrend = pd.Series([100 - i*2 for i in range(30)])
        rsi = calculate_rsi(downtrend, period=14)
        
        # RSI should be low (< 50) in strong downtrend
        self.assertLess(rsi.iloc[-1], 50)


class TestCorrelation(unittest.TestCase):
    """Test correlation calculations"""
    
    def test_perfect_correlation(self):
        """Test perfect positive correlation"""
        prices1 = np.array([1, 2, 3, 4, 5])
        prices2 = np.array([2, 4, 6, 8, 10])
        
        corr = calculate_correlation(prices1, prices2)
        self.assertAlmostEqual(corr, 1.0, places=2)
    
    def test_negative_correlation(self):
        """Test negative correlation"""
        prices1 = np.array([1, 2, 3, 4, 5])
        prices2 = np.array([5, 4, 3, 2, 1])
        
        corr = calculate_correlation(prices1, prices2)
        self.assertAlmostEqual(corr, -1.0, places=2)
    
    def test_no_correlation(self):
        """Test uncorrelated data"""
        np.random.seed(42)
        prices1 = np.random.randn(100)
        prices2 = np.random.randn(100)
        
        corr = calculate_correlation(prices1, prices2)
        # Should be close to 0 but not exactly due to randomness
        self.assertLess(abs(corr), 0.3)


class TestSentimentAnalysis(unittest.TestCase):
    """Test sentiment score calculation"""
    
    def test_positive_sentiment(self):
        """Test very positive sentiment"""
        score = calculate_sentiment_score(
            positive_count=20,
            negative_count=2,
            social_hype=80
        )
        self.assertGreater(score, 70)
    
    def test_negative_sentiment(self):
        """Test very negative sentiment"""
        score = calculate_sentiment_score(
            positive_count=2,
            negative_count=20,
            social_hype=20
        )
        self.assertLess(score, 30)
    
    def test_neutral_sentiment(self):
        """Test neutral sentiment"""
        score = calculate_sentiment_score(
            positive_count=10,
            negative_count=10,
            social_hype=50
        )
        self.assertGreater(score, 40)
        self.assertLess(score, 60)
    
    def test_no_news_sentiment(self):
        """Test sentiment with no news"""
        score = calculate_sentiment_score(
            positive_count=0,
            negative_count=0,
            social_hype=60
        )
        # Should be weighted toward social hype
        self.assertGreater(score, 40)


class TestRiskManagement(unittest.TestCase):
    """Test risk management calculations"""
    
    def test_risk_reward_ratio(self):
        """Test risk-to-reward ratio calculation"""
        entry = 100
        target = 110
        stop_loss = 95
        
        rr_ratio = calculate_risk_reward_ratio(entry, target, stop_loss)
        expected = (110 - 100) / (100 - 95)  # 10/5 = 2
        self.assertEqual(rr_ratio, expected)
    
    def test_risk_reward_zero_risk(self):
        """Test with zero risk (stop loss equals entry)"""
        rr_ratio = calculate_risk_reward_ratio(100, 110, 100)
        self.assertEqual(rr_ratio, 0)
    
    def test_max_drawdown(self):
        """Test maximum drawdown calculation"""
        equity_curve = [10000, 11000, 10500, 9500, 10000, 12000]
        max_dd = calculate_max_drawdown(equity_curve)
        
        # Max drawdown: from 11000 to 9500 = 13.64%
        expected = ((11000 - 9500) / 11000) * 100
        self.assertAlmostEqual(max_dd, expected, places=2)
    
    def test_max_drawdown_no_drawdown(self):
        """Test with no drawdown (always increasing)"""
        equity_curve = [10000, 11000, 12000, 13000]
        max_dd = calculate_max_drawdown(equity_curve)
        self.assertEqual(max_dd, 0.0)


class TestDataValidation(unittest.TestCase):
    """Test data validation and edge cases"""
    
    def test_empty_dataframe_handling(self):
        """Test functions handle empty dataframes gracefully"""
        empty_df = pd.DataFrame({'profit_loss': []})
        
        self.assertEqual(calculate_win_rate(empty_df), 0.0)
        self.assertEqual(calculate_profit_factor(empty_df), 0.0)
    
    def test_single_trade_handling(self):
        """Test with single trade"""
        single_trade = pd.DataFrame({'profit_loss': [100]})
        
        win_rate = calculate_win_rate(single_trade)
        self.assertEqual(win_rate, 100.0)
    
    def test_negative_values_validation(self):
        """Test with negative input values"""
        # Position size should handle negative values
        position = calculate_position_size(-1000, 2, 5)
        # Should still calculate but may not be meaningful
        self.assertIsInstance(position, float)


def run_tests():
    """Run all tests"""
    print("=" * 70)
    print("Running NYSE Blue Chips Analyzer Unit Tests")
    print("=" * 70)
    print()
    
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestTradingMetrics))
    suite.addTests(loader.loadTestsFromTestCase(TestTechnicalIndicators))
    suite.addTests(loader.loadTestsFromTestCase(TestCorrelation))
    suite.addTests(loader.loadTestsFromTestCase(TestSentimentAnalysis))
    suite.addTests(loader.loadTestsFromTestCase(TestRiskManagement))
    suite.addTests(loader.loadTestsFromTestCase(TestDataValidation))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print()
    print("=" * 70)
    print("Test Summary")
    print("=" * 70)
    print(f"Tests run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    
    if result.wasSuccessful():
        print()
        print("✅ All tests passed!")
    else:
        print()
        print("❌ Some tests failed. Please review the output above.")
    
    return result.wasSuccessful()


if __name__ == '__main__':
    success = run_tests()
    exit(0 if success else 1)
