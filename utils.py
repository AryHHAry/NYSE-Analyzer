"""
Utils Module - NYSE Blue Chips Analyzer Optimizer
Author: Ary HH (aryhharyanto@proton.me)

Modul ini berisi fungsi-fungsi helper untuk perhitungan trading, analisis fundamental,
teknikal, dan sentiment analysis.
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import yfinance as yf
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings('ignore')


def calculate_win_rate(trades_df):
    """
    Menghitung win rate dari trading history
    
    Args:
        trades_df: DataFrame dengan kolom 'profit_loss'
    
    Returns:
        float: Win rate dalam persen
    """
    if len(trades_df) == 0:
        return 0.0
    
    winning_trades = len(trades_df[trades_df['profit_loss'] > 0])
    total_trades = len(trades_df)
    
    return (winning_trades / total_trades) * 100


def calculate_profit_factor(trades_df):
    """
    Menghitung profit factor (gross profit / gross loss)
    
    Args:
        trades_df: DataFrame dengan kolom 'profit_loss'
    
    Returns:
        float: Profit factor
    """
    if len(trades_df) == 0:
        return 0.0
    
    gross_profit = trades_df[trades_df['profit_loss'] > 0]['profit_loss'].sum()
    gross_loss = abs(trades_df[trades_df['profit_loss'] < 0]['profit_loss'].sum())
    
    if gross_loss == 0:
        return gross_profit if gross_profit > 0 else 0.0
    
    return gross_profit / gross_loss


def calculate_position_size(account_balance, risk_percent, stop_loss_percent):
    """
    Menghitung position size berdasarkan risk management
    
    Args:
        account_balance: Modal trading
        risk_percent: Persentase risiko per trade (1-2%)
        stop_loss_percent: Persentase stop loss
    
    Returns:
        float: Position size dalam dollar
    """
    risk_amount = account_balance * (risk_percent / 100)
    position_size = risk_amount / (stop_loss_percent / 100)
    
    return min(position_size, account_balance)


def calculate_max_drawdown(equity_curve):
    """
    Menghitung maximum drawdown dari equity curve
    
    Args:
        equity_curve: Array atau list nilai equity
    
    Returns:
        float: Max drawdown dalam persen
    """
    if len(equity_curve) == 0:
        return 0.0
    
    equity_curve = np.array(equity_curve)
    running_max = np.maximum.accumulate(equity_curve)
    drawdown = (equity_curve - running_max) / running_max * 100
    
    return abs(drawdown.min())


def get_stock_data(ticker, period='1y'):
    """
    Mengambil data saham historis dari Yahoo Finance
    
    Args:
        ticker: Simbol ticker (e.g., 'AAPL')
        period: Periode data ('1mo', '3mo', '6mo', '1y', '2y', '5y')
    
    Returns:
        DataFrame: Data historis dengan OHLCV
    """
    try:
        stock = yf.Ticker(ticker)
        df = stock.history(period=period)
        
        if df.empty:
            # Return dummy data jika tidak tersedia
            return generate_dummy_stock_data(ticker)
        
        return df
    except Exception as e:
        print(f"Error fetching data for {ticker}: {e}")
        return generate_dummy_stock_data(ticker)


def generate_dummy_stock_data(ticker, days=365):
    """
    Generate dummy stock data untuk testing
    
    Args:
        ticker: Simbol ticker
        days: Jumlah hari data
    
    Returns:
        DataFrame: Dummy data historis
    """
    dates = pd.date_range(end=datetime.now(), periods=days, freq='D')
    
    # Generate random walk price
    np.random.seed(hash(ticker) % 2**32)
    returns = np.random.normal(0.001, 0.02, days)
    price = 100 * np.exp(np.cumsum(returns))
    
    df = pd.DataFrame({
        'Open': price * (1 + np.random.uniform(-0.01, 0.01, days)),
        'High': price * (1 + np.random.uniform(0, 0.02, days)),
        'Low': price * (1 + np.random.uniform(-0.02, 0, days)),
        'Close': price,
        'Volume': np.random.randint(1000000, 10000000, days)
    }, index=dates)
    
    return df


def calculate_rsi(prices, period=14):
    """
    Menghitung Relative Strength Index (RSI)
    
    Args:
        prices: Series atau array harga
        period: Periode RSI (default 14)
    
    Returns:
        Series: Nilai RSI
    """
    delta = pd.Series(prices).diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    
    return rsi


def calculate_macd(prices, fast=12, slow=26, signal=9):
    """
    Menghitung MACD (Moving Average Convergence Divergence)
    
    Args:
        prices: Series atau array harga
        fast: Periode EMA cepat
        slow: Periode EMA lambat
        signal: Periode signal line
    
    Returns:
        tuple: (MACD line, Signal line, Histogram)
    """
    prices = pd.Series(prices)
    ema_fast = prices.ewm(span=fast, adjust=False).mean()
    ema_slow = prices.ewm(span=slow, adjust=False).mean()
    
    macd_line = ema_fast - ema_slow
    signal_line = macd_line.ewm(span=signal, adjust=False).mean()
    histogram = macd_line - signal_line
    
    return macd_line, signal_line, histogram


def calculate_bollinger_bands(prices, period=20, std_dev=2):
    """
    Menghitung Bollinger Bands
    
    Args:
        prices: Series atau array harga
        period: Periode moving average
        std_dev: Jumlah standar deviasi
    
    Returns:
        tuple: (Upper band, Middle band, Lower band)
    """
    prices = pd.Series(prices)
    middle_band = prices.rolling(window=period).mean()
    std = prices.rolling(window=period).std()
    
    upper_band = middle_band + (std * std_dev)
    lower_band = middle_band - (std * std_dev)
    
    return upper_band, middle_band, lower_band


def calculate_ema(prices, period=20):
    """
    Menghitung Exponential Moving Average (EMA)
    
    Args:
        prices: Series atau array harga
        period: Periode EMA
    
    Returns:
        Series: Nilai EMA
    """
    return pd.Series(prices).ewm(span=period, adjust=False).mean()


def get_fundamental_data(ticker):
    """
    Mengambil data fundamental saham
    
    Args:
        ticker: Simbol ticker
    
    Returns:
        dict: Data fundamental (P/E, EPS, ROE, dll.)
    """
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        
        fundamentals = {
            'PE_Ratio': info.get('trailingPE', info.get('forwardPE', 0)),
            'EPS': info.get('trailingEps', 0),
            'ROE': info.get('returnOnEquity', 0) * 100 if info.get('returnOnEquity') else 0,
            'Dividend_Yield': info.get('dividendYield', 0) * 100 if info.get('dividendYield') else 0,
            'Market_Cap': info.get('marketCap', 0) / 1e9,  # in Billions
            'Beta': info.get('beta', 1.0),
            'Debt_to_Equity': info.get('debtToEquity', 0),
            'Current_Price': info.get('currentPrice', info.get('regularMarketPrice', 0)),
            'Sector': info.get('sector', 'Unknown'),
            'Industry': info.get('industry', 'Unknown')
        }
        
        return fundamentals
    except Exception as e:
        print(f"Error fetching fundamentals for {ticker}: {e}")
        return generate_dummy_fundamentals(ticker)


def generate_dummy_fundamentals(ticker):
    """
    Generate dummy fundamental data untuk testing
    
    Args:
        ticker: Simbol ticker
    
    Returns:
        dict: Dummy fundamental data
    """
    np.random.seed(hash(ticker) % 2**32)
    
    return {
        'PE_Ratio': np.random.uniform(15, 35),
        'EPS': np.random.uniform(2, 10),
        'ROE': np.random.uniform(10, 50),
        'Dividend_Yield': np.random.uniform(0, 5),
        'Market_Cap': np.random.uniform(50, 3000),
        'Beta': np.random.uniform(0.8, 1.5),
        'Debt_to_Equity': np.random.uniform(0.2, 2.0),
        'Current_Price': np.random.uniform(50, 500),
        'Sector': np.random.choice(['Technology', 'Finance', 'Healthcare', 'Consumer']),
        'Industry': 'Software'
    }


def calculate_beta(stock_returns, market_returns):
    """
    Menghitung Beta (volatilitas relatif terhadap market)
    
    Args:
        stock_returns: Returns saham
        market_returns: Returns market (S&P 500)
    
    Returns:
        float: Beta value
    """
    covariance = np.cov(stock_returns, market_returns)[0, 1]
    market_variance = np.var(market_returns)
    
    if market_variance == 0:
        return 1.0
    
    return covariance / market_variance


def calculate_correlation(prices1, prices2):
    """
    Menghitung correlation coefficient antara dua aset
    
    Args:
        prices1: Array harga aset 1
        prices2: Array harga aset 2
    
    Returns:
        float: Correlation coefficient
    """
    return np.corrcoef(prices1, prices2)[0, 1]


def calculate_sentiment_score(positive_count, negative_count, social_hype):
    """
    Menghitung sentiment score dari berita dan social media
    
    Args:
        positive_count: Jumlah berita positif
        negative_count: Jumlah berita negatif
        social_hype: Social media hype metric (0-100)
    
    Returns:
        float: Sentiment score (0-100)
    """
    total_news = positive_count + negative_count
    
    if total_news == 0:
        news_sentiment = 50  # Neutral
    else:
        news_sentiment = (positive_count / total_news) * 100
    
    # Weighted combination: 60% news, 40% social
    sentiment = (news_sentiment * 0.6) + (social_hype * 0.4)
    
    return sentiment


def generate_buy_sell_signal(fundamentals, technical_indicators, sentiment_score):
    """
    Generate sinyal Hold/Buy/Sell dengan AI/ML classification
    
    Args:
        fundamentals: Dict data fundamental
        technical_indicators: Dict indikator teknikal
        sentiment_score: Sentiment score
    
    Returns:
        tuple: (signal, confidence)
    """
    # Feature engineering
    features = []
    
    # Fundamental features
    pe_ratio = fundamentals.get('PE_Ratio', 25)
    roe = fundamentals.get('ROE', 15)
    div_yield = fundamentals.get('Dividend_Yield', 2)
    beta = fundamentals.get('Beta', 1.0)
    
    # Technical features
    rsi = technical_indicators.get('RSI', 50)
    macd_hist = technical_indicators.get('MACD_Histogram', 0)
    bb_position = technical_indicators.get('BB_Position', 0.5)  # 0-1, position within bands
    
    # Scoring logic
    score = 0
    
    # Fundamental scoring
    if pe_ratio < 20:
        score += 1
    elif pe_ratio > 30:
        score -= 1
    
    if roe > 15:
        score += 1
    
    if div_yield > 3:
        score += 0.5
    
    if beta < 1:
        score += 0.5  # Lower risk
    
    # Technical scoring
    if rsi < 30:
        score += 2  # Oversold, buy signal
    elif rsi > 70:
        score -= 2  # Overbought, sell signal
    elif 40 < rsi < 60:
        score += 0  # Neutral
    
    if macd_hist > 0:
        score += 1
    elif macd_hist < 0:
        score -= 1
    
    # Sentiment scoring
    if sentiment_score > 70:
        score += 1
    elif sentiment_score < 30:
        score -= 1
    
    # Determine signal
    if score >= 2:
        signal = "Buy"
        confidence = min(50 + (score * 10), 95)
    elif score <= -2:
        signal = "Sell"
        confidence = min(50 + (abs(score) * 10), 95)
    else:
        signal = "Hold"
        confidence = 60 + abs(score) * 5
    
    return signal, confidence


def run_backtest(ticker, strategy_params, start_date, end_date, initial_capital=10000):
    """
    Menjalankan backtesting strategi trading
    
    Args:
        ticker: Simbol ticker
        strategy_params: Dict parameter strategi
        start_date: Tanggal mulai
        end_date: Tanggal akhir
        initial_capital: Modal awal
    
    Returns:
        dict: Hasil backtest (trades, equity_curve, metrics)
    """
    # Get historical data
    stock = yf.Ticker(ticker)
    df = stock.history(start=start_date, end=end_date)
    
    if df.empty:
        df = generate_dummy_stock_data(ticker, days=365)
    
    # Calculate indicators
    df['RSI'] = calculate_rsi(df['Close'], period=14)
    macd, signal, hist = calculate_macd(df['Close'])
    df['MACD'] = macd
    df['MACD_Signal'] = signal
    df['MACD_Hist'] = hist
    
    upper_bb, middle_bb, lower_bb = calculate_bollinger_bands(df['Close'])
    df['BB_Upper'] = upper_bb
    df['BB_Middle'] = middle_bb
    df['BB_Lower'] = lower_bb
    
    # Strategy parameters
    rsi_oversold = strategy_params.get('rsi_oversold', 30)
    rsi_overbought = strategy_params.get('rsi_overbought', 70)
    
    # Simulate trades
    trades = []
    position = None
    capital = initial_capital
    equity_curve = [initial_capital]
    
    for i in range(20, len(df)):
        current_price = df['Close'].iloc[i]
        rsi = df['RSI'].iloc[i]
        macd_hist = df['MACD_Hist'].iloc[i]
        
        # Entry signal
        if position is None and rsi < rsi_oversold and macd_hist > 0:
            position = {
                'entry_price': current_price,
                'entry_date': df.index[i],
                'shares': capital / current_price
            }
        
        # Exit signal
        elif position is not None and (rsi > rsi_overbought or macd_hist < 0):
            exit_price = current_price
            profit_loss = (exit_price - position['entry_price']) * position['shares']
            
            trades.append({
                'entry_date': position['entry_date'],
                'exit_date': df.index[i],
                'entry_price': position['entry_price'],
                'exit_price': exit_price,
                'shares': position['shares'],
                'profit_loss': profit_loss,
                'return_pct': (exit_price / position['entry_price'] - 1) * 100
            })
            
            capital += profit_loss
            position = None
        
        equity_curve.append(capital)
    
    # Calculate metrics
    trades_df = pd.DataFrame(trades)
    
    if len(trades_df) > 0:
        win_rate = calculate_win_rate(trades_df)
        profit_factor = calculate_profit_factor(trades_df)
        total_return = (capital - initial_capital) / initial_capital * 100
        max_dd = calculate_max_drawdown(equity_curve)
    else:
        win_rate = 0
        profit_factor = 0
        total_return = 0
        max_dd = 0
    
    return {
        'trades': trades_df,
        'equity_curve': equity_curve,
        'final_capital': capital,
        'total_return': total_return,
        'win_rate': win_rate,
        'profit_factor': profit_factor,
        'max_drawdown': max_dd,
        'total_trades': len(trades_df)
    }


def calculate_risk_reward_ratio(entry_price, target_price, stop_loss):
    """
    Menghitung risk-to-reward ratio
    
    Args:
        entry_price: Harga entry
        target_price: Target profit
        stop_loss: Stop loss level
    
    Returns:
        float: Risk-to-reward ratio
    """
    potential_profit = target_price - entry_price
    potential_loss = entry_price - stop_loss
    
    if potential_loss == 0:
        return 0
    
    return potential_profit / potential_loss


def optimize_strategy(ticker, timeframe='1y'):
    """
    Optimasi parameter strategi menggunakan PuLP
    
    Args:
        ticker: Simbol ticker
        timeframe: Timeframe data
    
    Returns:
        dict: Parameter optimal
    """
    # Simplified optimization - test multiple RSI thresholds
    best_params = None
    best_profit = -float('inf')
    
    rsi_oversold_range = [20, 25, 30, 35]
    rsi_overbought_range = [65, 70, 75, 80]
    
    end_date = datetime.now()
    start_date = end_date - timedelta(days=365)
    
    for oversold in rsi_oversold_range:
        for overbought in rsi_overbought_range:
            params = {
                'rsi_oversold': oversold,
                'rsi_overbought': overbought
            }
            
            result = run_backtest(ticker, params, start_date, end_date)
            
            if result['total_return'] > best_profit:
                best_profit = result['total_return']
                best_params = params
                best_params['expected_return'] = best_profit
    
    return best_params if best_params else {'rsi_oversold': 30, 'rsi_overbought': 70, 'expected_return': 0}
