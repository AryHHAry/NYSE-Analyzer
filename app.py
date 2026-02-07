"""
NYSE Blue Chips Analyzer Optimizer
Author: Ary HH (aryhharyanto@proton.me)

Web app untuk analisis dan optimasi trading saham blue chips NYSE
dengan integrasi siklus trading lengkap: Perencanaan, Eksekusi, dan Evaluasi
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import yfinance as yf
from fpdf import FPDF
import io
import base64

# Import custom utils
from utils import (
    calculate_win_rate, calculate_profit_factor, calculate_position_size,
    calculate_max_drawdown, get_stock_data, calculate_rsi, calculate_macd,
    calculate_bollinger_bands, calculate_ema, get_fundamental_data,
    calculate_beta, calculate_correlation, calculate_sentiment_score,
    generate_buy_sell_signal, run_backtest, calculate_risk_reward_ratio,
    optimize_strategy
)

# Page configuration
st.set_page_config(
    page_title="NYSE Blue Chips Analyzer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 1rem 0;
    }
    .sub-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #2c3e50;
        margin-top: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
        margin: 1rem 0;
    }
    .warning-box {
        background-color: #fff3cd;
        border: 2px solid #ffc107;
        border-radius: 0.5rem;
        padding: 1rem;
        margin: 1rem 0;
    }
    .success-box {
        background-color: #d4edda;
        border: 2px solid #28a745;
        border-radius: 0.5rem;
        padding: 1rem;
        margin: 1rem 0;
    }
    .info-box {
        background-color: #d1ecf1;
        border: 2px solid #17a2b8;
        border-radius: 0.5rem;
        padding: 1rem;
        margin: 1rem 0;
    }
    .footer {
        text-align: center;
        padding: 2rem 0;
        color: #6c757d;
        font-size: 0.9rem;
    }
</style>
""", unsafe_allow_html=True)

# Language selection
LANGUAGES = {
    'id': 'Bahasa Indonesia',
    'en': 'English'
}

# Initialize session state
if 'language' not in st.session_state:
    st.session_state.language = 'id'

# Translations
TRANSLATIONS = {
    'id': {
        'app_title': 'NYSE Blue Chips Analyzer Optimizer',
        'app_subtitle': 'Optimasi Strategi Trading Saham Blue Chips NYSE',
        'vision_title': '🎯 Vision',
        'vision_text': 'Tools ini bertujuan membangun micro SaaS NYSE Blue Chips Analyzer untuk Indonesia, membantu trader optimasi siklus trading emiten NYSE blue chips, dengan AI analisa/strategi/hold/buy/sell untuk tren 2026 dan scale ke full platform.',
        'warning_title': '⚠️ Disclaimer',
        'warning_text': 'Estimasi kasar, bukan saran trading. Trading saham mengandung risiko kerugian. Konsultasi dengan profesional finansial direkomendasikan.',
        'sidebar_params': 'Parameter Trading',
        'trader_name': 'Nama Trader',
        'trade_date': 'Tanggal Trading',
        'initial_capital': 'Modal Awal ($)',
        'trading_style': 'Gaya Trading',
        'timeframe': 'Timeframe',
        'ticker': 'Kode Emiten',
        'sector': 'Sektor',
        'risk_percent': 'Risiko per Trade (%)',
        'stage_planning': '📋 Tahap 1: Perencanaan',
        'stage_execution': '🎯 Tahap 2: Eksekusi',
        'stage_evaluation': '📊 Tahap 3: Evaluasi',
        'stock_analysis': '🔍 Analisa Emiten',
        'run_analysis': 'Jalankan Analisis',
        'strategy_builder': 'Strategy Builder',
        'backtesting': 'Backtesting Engine',
        'risk_management': 'Risk Management',
        'fundamental_insights': 'Fundamental Insights',
        'advanced_charting': 'Advanced Charting',
        'order_management': 'Order Management',
        'sentiment_analysis': 'Sentiment Analysis',
        'trading_journal': 'Trading Journal',
        'performance_analytics': 'Performance Analytics',
        'correlation_matrix': 'Correlation Matrix',
        'hold_buy_sell': 'Rekomendasi Hold/Buy/Sell',
        'scenario_simulation': 'Scenario Simulation',
        'export_results': 'Export Hasil'
    },
    'en': {
        'app_title': 'NYSE Blue Chips Analyzer Optimizer',
        'app_subtitle': 'Optimize NYSE Blue Chips Stock Trading Strategies',
        'vision_title': '🎯 Vision',
        'vision_text': 'This tool aims to build a micro SaaS NYSE Blue Chips Analyzer for Indonesia, helping traders optimize their NYSE blue chips trading cycle with AI analysis/strategy/hold/buy/sell for 2026 trends and scale to full platform.',
        'warning_title': '⚠️ Disclaimer',
        'warning_text': 'Rough estimates, not trading advice. Stock trading carries risk of loss. Consultation with financial professionals is recommended.',
        'sidebar_params': 'Trading Parameters',
        'trader_name': 'Trader Name',
        'trade_date': 'Trading Date',
        'initial_capital': 'Initial Capital ($)',
        'trading_style': 'Trading Style',
        'timeframe': 'Timeframe',
        'ticker': 'Ticker Symbol',
        'sector': 'Sector',
        'risk_percent': 'Risk per Trade (%)',
        'stage_planning': '📋 Stage 1: Planning',
        'stage_execution': '🎯 Stage 2: Execution',
        'stage_evaluation': '📊 Stage 3: Evaluation',
        'stock_analysis': '🔍 Stock Analysis',
        'run_analysis': 'Run Analysis',
        'strategy_builder': 'Strategy Builder',
        'backtesting': 'Backtesting Engine',
        'risk_management': 'Risk Management',
        'fundamental_insights': 'Fundamental Insights',
        'advanced_charting': 'Advanced Charting',
        'order_management': 'Order Management',
        'sentiment_analysis': 'Sentiment Analysis',
        'trading_journal': 'Trading Journal',
        'performance_analytics': 'Performance Analytics',
        'correlation_matrix': 'Correlation Matrix',
        'hold_buy_sell': 'Hold/Buy/Sell Recommendation',
        'scenario_simulation': 'Scenario Simulation',
        'export_results': 'Export Results'
    }
}

def t(key):
    """Get translation"""
    return TRANSLATIONS[st.session_state.language].get(key, key)

# Header
col1, col2 = st.columns([6, 1])
with col1:
    st.markdown(f'<div class="main-header">{t("app_title")}</div>', unsafe_allow_html=True)
    st.markdown(f'<p style="text-align: center; color: #7f8c8d; font-size: 1.1rem;">{t("app_subtitle")}</p>', unsafe_allow_html=True)
with col2:
    st.session_state.language = st.selectbox('🌐', list(LANGUAGES.keys()), 
                                               format_func=lambda x: LANGUAGES[x],
                                               index=0 if st.session_state.language == 'id' else 1)

# Vision box
st.markdown(f"""
<div class="info-box">
    <h3>{t('vision_title')}</h3>
    <p>{t('vision_text')}</p>
</div>
""", unsafe_allow_html=True)

# Warning box
st.markdown(f"""
<div class="warning-box">
    <h3>{t('warning_title')}</h3>
    <p>{t('warning_text')}</p>
</div>
""", unsafe_allow_html=True)

# Sidebar - Trading Parameters
st.sidebar.header(t('sidebar_params'))

# Basic parameters
trader_name = st.sidebar.text_input(t('trader_name'), value="Anonymous")
trade_date = st.sidebar.date_input(t('trade_date'), value=datetime.now())
initial_capital = st.sidebar.number_input(t('initial_capital'), min_value=100, value=10000, step=100)

trading_styles = ['Scalping', 'Day Trading', 'Swing Trading', 'Position Trading']
trading_style = st.sidebar.selectbox(t('trading_style'), trading_styles)

timeframes = ['1m', '5m', '15m', '1h', '4h', '1d', '1w', '1mo']
timeframe = st.sidebar.selectbox(t('timeframe'), timeframes, index=5)

# Popular NYSE blue chips
popular_tickers = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'META', 'NVDA', 'TSLA', 'JPM', 'JNJ', 'V', 'WMT', 'PG', 'BRK.B', 'RGTI']
ticker = st.sidebar.selectbox(t('ticker'), popular_tickers)

sectors = ['Technology', 'Finance', 'Healthcare', 'Consumer', 'Energy', 'Industrial', 'All']
sector = st.sidebar.selectbox(t('sector'), sectors, index=0)

risk_percent = st.sidebar.slider(t('risk_percent'), min_value=0.5, max_value=5.0, value=2.0, step=0.5)

st.sidebar.markdown("---")

# Main tabs
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    t('stage_planning'),
    t('stage_execution'),
    t('stage_evaluation'),
    t('stock_analysis'),
    t('scenario_simulation'),
    t('export_results')
])

# Cache data
@st.cache_data(ttl=3600)
def load_stock_data(ticker, period='1y'):
    return get_stock_data(ticker, period)

@st.cache_data(ttl=3600)
def load_fundamental_data(ticker):
    return get_fundamental_data(ticker)

# Load data
stock_data = load_stock_data(ticker, period='1y')
fundamentals = load_fundamental_data(ticker)

# =============================================================================
# TAB 1: PERENCANAAN
# =============================================================================
with tab1:
    st.markdown(f'<div class="sub-header">{t("stage_planning")}</div>', unsafe_allow_html=True)
    
    # Strategy Builder
    st.subheader(f"🎨 {t('strategy_builder')}")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        rsi_period = st.number_input("RSI Period", min_value=5, max_value=50, value=14)
        rsi_oversold = st.number_input("RSI Oversold", min_value=10, max_value=40, value=30)
        rsi_overbought = st.number_input("RSI Overbought", min_value=60, max_value=90, value=70)
    
    with col2:
        macd_fast = st.number_input("MACD Fast", min_value=5, max_value=20, value=12)
        macd_slow = st.number_input("MACD Slow", min_value=20, max_value=40, value=26)
        macd_signal = st.number_input("MACD Signal", min_value=5, max_value=15, value=9)
    
    with col3:
        bb_period = st.number_input("Bollinger Bands Period", min_value=10, max_value=50, value=20)
        bb_std = st.number_input("BB Std Dev", min_value=1.0, max_value=3.0, value=2.0, step=0.5)
        ema_period = st.number_input("EMA Period", min_value=10, max_value=200, value=20)
    
    # Calculate indicators
    stock_data['RSI'] = calculate_rsi(stock_data['Close'], period=rsi_period)
    macd_line, signal_line, macd_hist = calculate_macd(stock_data['Close'], fast=macd_fast, slow=macd_slow, signal=macd_signal)
    stock_data['MACD'] = macd_line
    stock_data['MACD_Signal'] = signal_line
    stock_data['MACD_Hist'] = macd_hist
    
    upper_bb, middle_bb, lower_bb = calculate_bollinger_bands(stock_data['Close'], period=bb_period, std_dev=bb_std)
    stock_data['BB_Upper'] = upper_bb
    stock_data['BB_Middle'] = middle_bb
    stock_data['BB_Lower'] = lower_bb
    stock_data['EMA'] = calculate_ema(stock_data['Close'], period=ema_period)
    
    st.success(f"✅ Indikator teknikal berhasil dihitung untuk {ticker}")
    
    # Backtesting Engine
    st.markdown("---")
    st.subheader(f"🔄 {t('backtesting')}")
    
    col1, col2 = st.columns(2)
    with col1:
        backtest_period = st.selectbox("Periode Backtest", ['3mo', '6mo', '1y', '2y'], index=2)
    with col2:
        if st.button("🚀 Jalankan Backtest"):
            with st.spinner("Menjalankan backtesting..."):
                strategy_params = {
                    'rsi_oversold': rsi_oversold,
                    'rsi_overbought': rsi_overbought
                }
                
                end_date = datetime.now()
                start_date = end_date - timedelta(days=365 if backtest_period == '1y' else 180)
                
                backtest_results = run_backtest(ticker, strategy_params, start_date, end_date, initial_capital)
                
                st.session_state.backtest_results = backtest_results
    
    if 'backtest_results' in st.session_state:
        results = st.session_state.backtest_results
        
        # Display metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Return", f"{results['total_return']:.2f}%", 
                     delta=f"${results['final_capital'] - initial_capital:.2f}")
        with col2:
            st.metric("Win Rate", f"{results['win_rate']:.2f}%")
        with col3:
            st.metric("Profit Factor", f"{results['profit_factor']:.2f}")
        with col4:
            st.metric("Max Drawdown", f"{results['max_drawdown']:.2f}%")
        
        # Equity curve
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            y=results['equity_curve'],
            mode='lines',
            name='Equity',
            line=dict(color='#1f77b4', width=2)
        ))
        fig.update_layout(
            title=f"Equity Curve - {ticker}",
            xaxis_title="Trade Number",
            yaxis_title="Equity ($)",
            template="plotly_white",
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # Trades table
        if len(results['trades']) > 0:
            st.subheader("📋 Trade History")
            st.dataframe(results['trades'].head(10), use_container_width=True)
    
    # Risk Management Calculator
    st.markdown("---")
    st.subheader(f"🛡️ {t('risk_management')}")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        current_price = stock_data['Close'].iloc[-1]
        st.metric("Harga Saat Ini", f"${current_price:.2f}")
    
    with col2:
        stop_loss_pct = st.number_input("Stop Loss (%)", min_value=1.0, max_value=20.0, value=5.0, step=0.5)
        stop_loss_price = current_price * (1 - stop_loss_pct / 100)
        st.metric("Stop Loss Price", f"${stop_loss_price:.2f}")
    
    with col3:
        target_pct = st.number_input("Target Profit (%)", min_value=1.0, max_value=50.0, value=10.0, step=1.0)
        target_price = current_price * (1 + target_pct / 100)
        st.metric("Target Price", f"${target_price:.2f}")
    
    # Calculate position size
    position_size = calculate_position_size(initial_capital, risk_percent, stop_loss_pct)
    shares = int(position_size / current_price)
    risk_amount = initial_capital * (risk_percent / 100)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Position Size", f"${position_size:.2f}")
    with col2:
        st.metric("Jumlah Saham", f"{shares}")
    with col3:
        st.metric("Risiko ($)", f"${risk_amount:.2f}")
    
    # Risk-Reward Ratio
    rr_ratio = calculate_risk_reward_ratio(current_price, target_price, stop_loss_price)
    st.metric("Risk-to-Reward Ratio", f"1:{rr_ratio:.2f}")
    
    if rr_ratio >= 2:
        st.success("✅ Risk-to-Reward ratio bagus! (>= 2:1)")
    else:
        st.warning("⚠️ Pertimbangkan untuk meningkatkan target atau mengurangi stop loss")
    
    # Fundamental Insights
    st.markdown("---")
    st.subheader(f"📊 {t('fundamental_insights')}")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("P/E Ratio", f"{fundamentals['PE_Ratio']:.2f}")
        st.metric("EPS", f"${fundamentals['EPS']:.2f}")
    
    with col2:
        st.metric("ROE", f"{fundamentals['ROE']:.2f}%")
        st.metric("Dividend Yield", f"{fundamentals['Dividend_Yield']:.2f}%")
    
    with col3:
        st.metric("Market Cap", f"${fundamentals['Market_Cap']:.2f}B")
        st.metric("Beta", f"{fundamentals['Beta']:.2f}")
    
    with col4:
        st.metric("Debt/Equity", f"{fundamentals['Debt_to_Equity']:.2f}")
        st.metric("Sector", fundamentals['Sector'])
    
    # Fundamental Analysis
    fundamental_score = 0
    insights = []
    
    if fundamentals['PE_Ratio'] < 20:
        fundamental_score += 1
        insights.append("✅ P/E Ratio menarik (< 20)")
    elif fundamentals['PE_Ratio'] > 30:
        fundamental_score -= 1
        insights.append("⚠️ P/E Ratio tinggi (> 30)")
    
    if fundamentals['ROE'] > 15:
        fundamental_score += 1
        insights.append("✅ ROE bagus (> 15%)")
    
    if fundamentals['Dividend_Yield'] > 3:
        fundamental_score += 1
        insights.append("✅ Dividend Yield menarik (> 3%)")
    
    if fundamentals['Beta'] < 1:
        fundamental_score += 0.5
        insights.append("✅ Volatilitas rendah (Beta < 1)")
    
    st.markdown("**Analisa Fundamental:**")
    for insight in insights:
        st.markdown(insight)
    
    if fundamental_score >= 2:
        st.success("🎯 Fundamental kuat untuk investasi jangka panjang")
    elif fundamental_score >= 0:
        st.info("📊 Fundamental moderat")
    else:
        st.warning("⚠️ Perhatikan fundamental sebelum investasi")

# =============================================================================
# TAB 2: EKSEKUSI
# =============================================================================
with tab2:
    st.markdown(f'<div class="sub-header">{t("stage_execution")}</div>', unsafe_allow_html=True)
    
    # Advanced Charting
    st.subheader(f"📈 {t('advanced_charting')}")
    
    chart_type = st.selectbox("Jenis Chart", ['Candlestick', 'Line', 'OHLC'])
    
    # Create chart
    fig = go.Figure()
    
    if chart_type == 'Candlestick':
        fig.add_trace(go.Candlestick(
            x=stock_data.index,
            open=stock_data['Open'],
            high=stock_data['High'],
            low=stock_data['Low'],
            close=stock_data['Close'],
            name=ticker
        ))
    elif chart_type == 'Line':
        fig.add_trace(go.Scatter(
            x=stock_data.index,
            y=stock_data['Close'],
            mode='lines',
            name=ticker,
            line=dict(color='#1f77b4', width=2)
        ))
    else:  # OHLC
        fig.add_trace(go.Ohlc(
            x=stock_data.index,
            open=stock_data['Open'],
            high=stock_data['High'],
            low=stock_data['Low'],
            close=stock_data['Close'],
            name=ticker
        ))
    
    # Add indicators
    show_indicators = st.multiselect(
        "Tampilkan Indikator",
        ['EMA', 'Bollinger Bands', 'Volume'],
        default=['EMA']
    )
    
    if 'EMA' in show_indicators:
        fig.add_trace(go.Scatter(
            x=stock_data.index,
            y=stock_data['EMA'],
            mode='lines',
            name=f'EMA {ema_period}',
            line=dict(color='orange', width=1, dash='dash')
        ))
    
    if 'Bollinger Bands' in show_indicators:
        fig.add_trace(go.Scatter(
            x=stock_data.index,
            y=stock_data['BB_Upper'],
            mode='lines',
            name='BB Upper',
            line=dict(color='gray', width=1, dash='dot')
        ))
        fig.add_trace(go.Scatter(
            x=stock_data.index,
            y=stock_data['BB_Lower'],
            mode='lines',
            name='BB Lower',
            line=dict(color='gray', width=1, dash='dot'),
            fill='tonexty'
        ))
    
    fig.update_layout(
        title=f"{ticker} - {timeframe}",
        xaxis_title="Date",
        yaxis_title="Price ($)",
        template="plotly_white",
        height=500,
        xaxis_rangeslider_visible=False
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # RSI and MACD in subplots
    col1, col2 = st.columns(2)
    
    with col1:
        # RSI Chart
        fig_rsi = go.Figure()
        fig_rsi.add_trace(go.Scatter(
            x=stock_data.index,
            y=stock_data['RSI'],
            mode='lines',
            name='RSI',
            line=dict(color='purple', width=2)
        ))
        fig_rsi.add_hline(y=70, line_dash="dash", line_color="red", annotation_text="Overbought")
        fig_rsi.add_hline(y=30, line_dash="dash", line_color="green", annotation_text="Oversold")
        fig_rsi.update_layout(
            title=f"RSI ({rsi_period})",
            xaxis_title="Date",
            yaxis_title="RSI",
            template="plotly_white",
            height=300
        )
        st.plotly_chart(fig_rsi, use_container_width=True)
    
    with col2:
        # MACD Chart
        fig_macd = go.Figure()
        fig_macd.add_trace(go.Scatter(
            x=stock_data.index,
            y=stock_data['MACD'],
            mode='lines',
            name='MACD',
            line=dict(color='blue', width=2)
        ))
        fig_macd.add_trace(go.Scatter(
            x=stock_data.index,
            y=stock_data['MACD_Signal'],
            mode='lines',
            name='Signal',
            line=dict(color='red', width=1)
        ))
        fig_macd.add_trace(go.Bar(
            x=stock_data.index,
            y=stock_data['MACD_Hist'],
            name='Histogram',
            marker_color='gray'
        ))
        fig_macd.update_layout(
            title="MACD",
            xaxis_title="Date",
            yaxis_title="MACD",
            template="plotly_white",
            height=300
        )
        st.plotly_chart(fig_macd, use_container_width=True)
    
    # Order Management
    st.markdown("---")
    st.subheader(f"📝 {t('order_management')}")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        order_type = st.selectbox("Tipe Order", ['Market', 'Limit', 'Stop', 'Trailing Stop', 'OCO'])
        order_side = st.radio("Side", ['Buy', 'Sell'])
    
    with col2:
        order_quantity = st.number_input("Quantity", min_value=1, value=shares)
        if order_type in ['Limit', 'Stop']:
            limit_price = st.number_input("Limit Price ($)", value=float(current_price), step=0.01)
    
    with col3:
        if order_type == 'Trailing Stop':
            trail_amount = st.number_input("Trail Amount ($)", value=5.0, step=0.1)
        
        time_in_force = st.selectbox("Time in Force", ['Day', 'GTC', 'IOC', 'FOK'])
    
    if st.button("📤 Submit Order (Dummy)"):
        st.success(f"✅ Order submitted: {order_side} {order_quantity} shares of {ticker} at {order_type}")
        st.info("⚠️ Ini adalah dummy order untuk simulasi. Tidak ada order real yang dieksekusi.")
    
    # Real-Time Alerts
    st.markdown("---")
    st.subheader(f"🔔 {t('sentiment_analysis')} & Alerts")
    
    # Sentiment Analysis (Dummy)
    col1, col2 = st.columns(2)
    
    with col1:
        # Generate dummy sentiment
        np.random.seed(hash(ticker) % 2**32)
        positive_news = np.random.randint(5, 20)
        negative_news = np.random.randint(2, 10)
        social_hype = np.random.uniform(40, 80)
        
        sentiment_score = calculate_sentiment_score(positive_news, negative_news, social_hype)
        
        st.metric("Sentiment Score", f"{sentiment_score:.1f}/100")
        
        if sentiment_score > 70:
            sentiment_label = "Sangat Positif 🚀"
            sentiment_color = "success"
        elif sentiment_score > 50:
            sentiment_label = "Positif 👍"
            sentiment_color = "success"
        elif sentiment_score > 30:
            sentiment_label = "Netral 😐"
            sentiment_color = "info"
        else:
            sentiment_label = "Negatif 👎"
            sentiment_color = "warning"
        
        if sentiment_color == "success":
            st.success(sentiment_label)
        elif sentiment_color == "info":
            st.info(sentiment_label)
        else:
            st.warning(sentiment_label)
        
        st.markdown(f"""
        **Sumber Sentiment:**
        - Berita Positif: {positive_news}
        - Berita Negatif: {negative_news}
        - Social Media Hype: {social_hype:.1f}/100
        """)
    
    with col2:
        st.markdown("**Alert Configuration**")
        
        alert_price_above = st.number_input("Alert jika harga di atas ($)", value=float(current_price * 1.05), step=0.01)
        alert_price_below = st.number_input("Alert jika harga di bawah ($)", value=float(current_price * 0.95), step=0.01)
        alert_volume_spike = st.number_input("Alert jika volume spike (%)", value=200, step=10)
        
        alert_method = st.multiselect("Metode Alert", ['Email', 'Slack', 'SMS', 'Push Notification'], default=['Email'])
        
        if st.button("💾 Simpan Alert"):
            st.success("✅ Alert configuration saved!")
            st.info(f"Anda akan menerima alert via: {', '.join(alert_method)}")
    
    # Latest News (Dummy)
    st.markdown("---")
    st.subheader("📰 Latest News & Analysis")
    
    dummy_news = [
        {
            "title": f"{ticker} Reports Strong Q4 Earnings, Beats Estimates",
            "source": "CNBC",
            "time": "2 hours ago",
            "sentiment": "Positive"
        },
        {
            "title": f"Analysts Upgrade {ticker} to 'Buy' Rating",
            "source": "Yahoo Finance",
            "time": "5 hours ago",
            "sentiment": "Positive"
        },
        {
            "title": f"{ticker} Announces New Product Launch",
            "source": "Bloomberg",
            "time": "1 day ago",
            "sentiment": "Positive"
        }
    ]
    
    for news in dummy_news:
        with st.expander(f"📌 {news['title']}"):
            st.markdown(f"""
            **Source:** {news['source']}  
            **Time:** {news['time']}  
            **Sentiment:** {news['sentiment']}
            
            *[Dummy news for demonstration]*
            """)

# =============================================================================
# TAB 3: EVALUASI
# =============================================================================
with tab3:
    st.markdown(f'<div class="sub-header">{t("stage_evaluation")}</div>', unsafe_allow_html=True)
    
    # Trading Journal
    st.subheader(f"📔 {t('trading_journal')}")
    
    # Create sample trading journal
    if 'backtest_results' in st.session_state and len(st.session_state.backtest_results['trades']) > 0:
        journal_df = st.session_state.backtest_results['trades'].copy()
        journal_df['ticker'] = ticker
        journal_df['strategy'] = f"RSI({rsi_oversold}/{rsi_overbought})"
        journal_df['notes'] = 'Auto-generated from backtest'
        
        st.dataframe(journal_df, use_container_width=True)
        
        # Export journal
        csv = journal_df.to_csv(index=False)
        st.download_button(
            label="📥 Download Trading Journal (CSV)",
            data=csv,
            file_name=f"trading_journal_{ticker}_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )
    else:
        st.info("Jalankan backtest terlebih dahulu untuk melihat trading journal")
    
    # Performance Analytics
    st.markdown("---")
    st.subheader(f"📊 {t('performance_analytics')}")
    
    if 'backtest_results' in st.session_state:
        results = st.session_state.backtest_results
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Win/Loss Distribution
            if len(results['trades']) > 0:
                wins = len(results['trades'][results['trades']['profit_loss'] > 0])
                losses = len(results['trades'][results['trades']['profit_loss'] < 0])
                
                fig_pie = go.Figure(data=[go.Pie(
                    labels=['Wins', 'Losses'],
                    values=[wins, losses],
                    marker_colors=['#28a745', '#dc3545']
                )])
                fig_pie.update_layout(
                    title="Win/Loss Distribution",
                    template="plotly_white",
                    height=300
                )
                st.plotly_chart(fig_pie, use_container_width=True)
        
        with col2:
            # Profit Distribution
            if len(results['trades']) > 0:
                fig_hist = go.Figure(data=[go.Histogram(
                    x=results['trades']['profit_loss'],
                    nbinsx=20,
                    marker_color='#1f77b4'
                )])
                fig_hist.update_layout(
                    title="Profit/Loss Distribution",
                    xaxis_title="Profit/Loss ($)",
                    yaxis_title="Frequency",
                    template="plotly_white",
                    height=300
                )
                st.plotly_chart(fig_hist, use_container_width=True)
        
        # Monthly Performance
        if len(results['trades']) > 0:
            trades_df = results['trades'].copy()
            trades_df['month'] = pd.to_datetime(trades_df['exit_date']).dt.to_period('M')
            monthly_perf = trades_df.groupby('month')['profit_loss'].sum().reset_index()
            monthly_perf['month'] = monthly_perf['month'].astype(str)
            
            fig_monthly = go.Figure(data=[go.Bar(
                x=monthly_perf['month'],
                y=monthly_perf['profit_loss'],
                marker_color=['#28a745' if x > 0 else '#dc3545' for x in monthly_perf['profit_loss']]
            )])
            fig_monthly.update_layout(
                title="Monthly Performance",
                xaxis_title="Month",
                yaxis_title="Profit/Loss ($)",
                template="plotly_white",
                height=400
            )
            st.plotly_chart(fig_monthly, use_container_width=True)
        
        # Key Metrics Summary
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            st.metric("Total Trades", results['total_trades'])
        with col2:
            st.metric("Win Rate", f"{results['win_rate']:.1f}%")
        with col3:
            st.metric("Profit Factor", f"{results['profit_factor']:.2f}")
        with col4:
            st.metric("Max Drawdown", f"{results['max_drawdown']:.1f}%")
        with col5:
            avg_win = results['trades'][results['trades']['profit_loss'] > 0]['profit_loss'].mean() if len(results['trades']) > 0 else 0
            st.metric("Avg Win", f"${avg_win:.2f}")
    
    # Correlation Matrix
    st.markdown("---")
    st.subheader(f"🔗 {t('correlation_matrix')}")
    
    # Get S&P 500 data for comparison
    sp500_data = get_stock_data('^GSPC', period='1y')
    
    # Calculate correlations with other stocks
    correlation_tickers = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'META', '^GSPC']
    correlation_matrix = pd.DataFrame(index=correlation_tickers, columns=correlation_tickers)
    
    for t1 in correlation_tickers:
        for t2 in correlation_tickers:
            if t1 == t2:
                correlation_matrix.loc[t1, t2] = 1.0
            else:
                try:
                    data1 = get_stock_data(t1, period='1y')['Close'].values
                    data2 = get_stock_data(t2, period='1y')['Close'].values
                    
                    min_len = min(len(data1), len(data2))
                    corr = calculate_correlation(data1[-min_len:], data2[-min_len:])
                    correlation_matrix.loc[t1, t2] = corr
                except:
                    correlation_matrix.loc[t1, t2] = 0.0
    
    correlation_matrix = correlation_matrix.astype(float)
    
    # Heatmap
    fig_corr = px.imshow(
        correlation_matrix,
        labels=dict(x="Ticker", y="Ticker", color="Correlation"),
        x=correlation_tickers,
        y=correlation_tickers,
        color_continuous_scale='RdBu_r',
        aspect="auto",
        zmin=-1,
        zmax=1
    )
    fig_corr.update_layout(
        title="Correlation Matrix - NYSE Blue Chips vs S&P 500",
        template="plotly_white",
        height=500
    )
    st.plotly_chart(fig_corr, use_container_width=True)
    
    # Correlation insights
    if ticker in correlation_tickers:
        ticker_sp500_corr = correlation_matrix.loc[ticker, '^GSPC']
        st.info(f"📊 Korelasi {ticker} dengan S&P 500: {ticker_sp500_corr:.3f}")
        
        if ticker_sp500_corr > 0.8:
            st.success("✅ Korelasi sangat kuat dengan market - mengikuti tren market")
        elif ticker_sp500_corr > 0.5:
            st.info("📊 Korelasi moderat dengan market")
        else:
            st.warning("⚠️ Korelasi rendah dengan market - pergerakan independen")

# =============================================================================
# TAB 4: ANALISA EMITEN
# =============================================================================
with tab4:
    st.markdown(f'<div class="sub-header">{t("stock_analysis")}</div>', unsafe_allow_html=True)
    
    st.subheader(f"🔍 Analisa Komprehensif: {ticker}")
    
    # Get current technical indicators
    current_rsi = stock_data['RSI'].iloc[-1]
    current_macd_hist = stock_data['MACD_Hist'].iloc[-1]
    current_price = stock_data['Close'].iloc[-1]
    bb_upper = stock_data['BB_Upper'].iloc[-1]
    bb_lower = stock_data['BB_Lower'].iloc[-1]
    
    bb_position = (current_price - bb_lower) / (bb_upper - bb_lower) if (bb_upper - bb_lower) > 0 else 0.5
    
    technical_indicators = {
        'RSI': current_rsi,
        'MACD_Histogram': current_macd_hist,
        'BB_Position': bb_position
    }
    
    # Generate Buy/Sell Signal
    signal, confidence = generate_buy_sell_signal(fundamentals, technical_indicators, sentiment_score)
    
    # Display recommendation
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if signal == "Buy":
            st.markdown(f"""
            <div style="background-color: #d4edda; padding: 2rem; border-radius: 0.5rem; text-align: center;">
                <h2 style="color: #28a745; margin: 0;">🟢 BUY</h2>
                <p style="font-size: 1.5rem; margin: 0.5rem 0;">Confidence: {confidence:.1f}%</p>
            </div>
            """, unsafe_allow_html=True)
        elif signal == "Sell":
            st.markdown(f"""
            <div style="background-color: #f8d7da; padding: 2rem; border-radius: 0.5rem; text-align: center;">
                <h2 style="color: #dc3545; margin: 0;">🔴 SELL</h2>
                <p style="font-size: 1.5rem; margin: 0.5rem 0;">Confidence: {confidence:.1f}%</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div style="background-color: #fff3cd; padding: 2rem; border-radius: 0.5rem; text-align: center;">
                <h2 style="color: #856404; margin: 0;">🟡 HOLD</h2>
                <p style="font-size: 1.5rem; margin: 0.5rem 0;">Confidence: {confidence:.1f}%</p>
            </div>
            """, unsafe_allow_html=True)
    
    with col2:
        st.metric("Current Price", f"${current_price:.2f}")
        st.metric("RSI", f"{current_rsi:.1f}")
        st.metric("Sentiment", f"{sentiment_score:.1f}/100")
    
    with col3:
        st.metric("P/E Ratio", f"{fundamentals['PE_Ratio']:.2f}")
        st.metric("ROE", f"{fundamentals['ROE']:.1f}%")
        st.metric("Beta", f"{fundamentals['Beta']:.2f}")
    
    # Detailed Analysis
    st.markdown("---")
    st.subheader("📋 Analisa Detail")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Analisa Fundamental:**")
        
        fundamental_points = []
        
        if fundamentals['PE_Ratio'] < 20:
            fundamental_points.append("✅ P/E Ratio attractive (< 20)")
        elif fundamentals['PE_Ratio'] > 30:
            fundamental_points.append("⚠️ P/E Ratio high (> 30)")
        else:
            fundamental_points.append("📊 P/E Ratio moderate")
        
        if fundamentals['ROE'] > 15:
            fundamental_points.append("✅ Strong ROE (> 15%)")
        else:
            fundamental_points.append("⚠️ ROE below average")
        
        if fundamentals['Dividend_Yield'] > 3:
            fundamental_points.append("✅ Good dividend yield (> 3%)")
        elif fundamentals['Dividend_Yield'] > 0:
            fundamental_points.append("📊 Moderate dividend yield")
        else:
            fundamental_points.append("⚠️ No dividend")
        
        if fundamentals['Beta'] < 1:
            fundamental_points.append("✅ Low volatility (Beta < 1)")
        elif fundamentals['Beta'] > 1.5:
            fundamental_points.append("⚠️ High volatility (Beta > 1.5)")
        else:
            fundamental_points.append("📊 Moderate volatility")
        
        for point in fundamental_points:
            st.markdown(point)
    
    with col2:
        st.markdown("**Analisa Teknikal:**")
        
        technical_points = []
        
        if current_rsi < 30:
            technical_points.append("🟢 RSI oversold - Buy signal")
        elif current_rsi > 70:
            technical_points.append("🔴 RSI overbought - Sell signal")
        else:
            technical_points.append("📊 RSI neutral")
        
        if current_macd_hist > 0:
            technical_points.append("🟢 MACD bullish")
        else:
            technical_points.append("🔴 MACD bearish")
        
        if bb_position > 0.8:
            technical_points.append("⚠️ Price near upper Bollinger Band")
        elif bb_position < 0.2:
            technical_points.append("✅ Price near lower Bollinger Band")
        else:
            technical_points.append("📊 Price in middle of Bollinger Bands")
        
        if sentiment_score > 70:
            technical_points.append("🟢 Very positive sentiment")
        elif sentiment_score < 30:
            technical_points.append("🔴 Negative sentiment")
        else:
            technical_points.append("📊 Neutral sentiment")
        
        for point in technical_points:
            st.markdown(point)
    
    # Actionable Recommendations
    st.markdown("---")
    st.subheader("💡 Rekomendasi Actionable")
    
    recommendations = []
    
    if signal == "Buy":
        recommendations.append(f"✅ Pertimbangkan untuk membeli {ticker} pada level saat ini")
        recommendations.append(f"📊 Entry point yang disarankan: ${current_price:.2f}")
        recommendations.append(f"🎯 Target profit: ${current_price * 1.1:.2f} (+10%)")
        recommendations.append(f"🛡️ Stop loss: ${current_price * 0.95:.2f} (-5%)")
        
        if current_rsi < 40:
            recommendations.append(f"💡 RSI rendah ({current_rsi:.1f}) - momentum buy kuat")
        
        if fundamentals['ROE'] > 15:
            recommendations.append(f"💡 ROE tinggi ({fundamentals['ROE']:.1f}%) - fundamental kuat")
    
    elif signal == "Sell":
        recommendations.append(f"⚠️ Pertimbangkan untuk menjual atau mengurangi posisi {ticker}")
        recommendations.append(f"📊 Exit point yang disarankan: ${current_price:.2f}")
        
        if current_rsi > 70:
            recommendations.append(f"⚠️ RSI tinggi ({current_rsi:.1f}) - overbought")
    
    else:  # Hold
        recommendations.append(f"📊 Pertahankan posisi {ticker} saat ini")
        recommendations.append(f"👀 Monitor pergerakan harga dan indikator")
        recommendations.append(f"📈 Tunggu sinyal yang lebih jelas sebelum action")
    
    # Add strategy optimization
    if 'backtest_results' in st.session_state:
        if st.session_state.backtest_results['win_rate'] < 50:
            recommendations.append(f"💡 Win rate saat ini {st.session_state.backtest_results['win_rate']:.1f}% - pertimbangkan untuk menyesuaikan parameter RSI")
    
    for rec in recommendations:
        st.markdown(rec)
    
    # Confidence Interval
    st.markdown("---")
    st.subheader("📊 Uncertainty & Confidence Interval")
    
    # Simulate price prediction with confidence interval
    days_ahead = 30
    historical_volatility = stock_data['Close'].pct_change().std()
    
    future_prices = []
    lower_bound = []
    upper_bound = []
    
    for i in range(days_ahead):
        expected_price = current_price * (1 + 0.001 * i)  # Slight uptrend
        std = expected_price * historical_volatility * np.sqrt(i + 1)
        
        future_prices.append(expected_price)
        lower_bound.append(expected_price - 1.96 * std)
        upper_bound.append(expected_price + 1.96 * std)
    
    fig_forecast = go.Figure()
    
    fig_forecast.add_trace(go.Scatter(
        x=list(range(days_ahead)),
        y=future_prices,
        mode='lines',
        name='Expected Price',
        line=dict(color='blue', width=2)
    ))
    
    fig_forecast.add_trace(go.Scatter(
        x=list(range(days_ahead)),
        y=upper_bound,
        mode='lines',
        name='Upper Bound (95%)',
        line=dict(color='lightblue', dash='dash')
    ))
    
    fig_forecast.add_trace(go.Scatter(
        x=list(range(days_ahead)),
        y=lower_bound,
        mode='lines',
        name='Lower Bound (95%)',
        line=dict(color='lightblue', dash='dash'),
        fill='tonexty'
    ))
    
    fig_forecast.update_layout(
        title=f"{ticker} - 30 Days Price Forecast with 95% Confidence Interval",
        xaxis_title="Days Ahead",
        yaxis_title="Price ($)",
        template="plotly_white",
        height=400
    )
    
    st.plotly_chart(fig_forecast, use_container_width=True)
    
    st.info(f"⚠️ Confidence interval menunjukkan range harga dengan 95% confidence. Historical volatility: {historical_volatility*100:.2f}% daily.")

# =============================================================================
# TAB 5: SCENARIO SIMULATION
# =============================================================================
with tab5:
    st.markdown(f'<div class="sub-header">{t("scenario_simulation")}</div>', unsafe_allow_html=True)
    
    st.subheader("🎮 What-If Analysis")
    
    st.markdown("""
    Gunakan slider di bawah untuk melakukan simulasi skenario dan melihat dampak perubahan parameter
    terhadap hasil trading secara real-time.
    """)
    
    col1, col2 = st.columns(2)
    
    with col1:
        sim_capital = st.slider("Modal Awal ($)", 1000, 100000, initial_capital, 1000)
        sim_risk = st.slider("Risiko per Trade (%)", 0.5, 5.0, risk_percent, 0.5)
        sim_stop_loss = st.slider("Stop Loss (%)", 1.0, 20.0, 5.0, 0.5)
    
    with col2:
        sim_target = st.slider("Target Profit (%)", 1.0, 50.0, 10.0, 1.0)
        sim_win_rate = st.slider("Estimated Win Rate (%)", 30.0, 80.0, 55.0, 1.0)
        sim_trades_per_month = st.slider("Trades per Month", 1, 50, 10, 1)
    
    # Calculate simulation results
    position_size_sim = calculate_position_size(sim_capital, sim_risk, sim_stop_loss)
    risk_amount_sim = sim_capital * (sim_risk / 100)
    potential_profit = position_size_sim * (sim_target / 100)
    potential_loss = position_size_sim * (sim_stop_loss / 100)
    
    # Monthly projection
    avg_profit_per_trade = (potential_profit * (sim_win_rate / 100)) - (potential_loss * (1 - sim_win_rate / 100))
    monthly_profit = avg_profit_per_trade * sim_trades_per_month
    monthly_return = (monthly_profit / sim_capital) * 100
    
    # Annual projection
    annual_return = monthly_return * 12
    final_capital_annual = sim_capital * (1 + annual_return / 100)
    
    st.markdown("---")
    st.subheader("📊 Hasil Simulasi")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Position Size", f"${position_size_sim:.2f}")
        st.metric("Risk Amount", f"${risk_amount_sim:.2f}")
    
    with col2:
        st.metric("Potential Profit", f"${potential_profit:.2f}")
        st.metric("Potential Loss", f"${potential_loss:.2f}")
    
    with col3:
        st.metric("Monthly Return", f"{monthly_return:.2f}%", delta=f"${monthly_profit:.2f}")
        st.metric("Trades/Month", f"{sim_trades_per_month}")
    
    with col4:
        st.metric("Annual Return", f"{annual_return:.2f}%")
        st.metric("Final Capital (1Y)", f"${final_capital_annual:.2f}")
    
    # Projection Chart
    months = list(range(1, 13))
    capital_projection = [sim_capital]
    
    for month in months:
        current_capital = capital_projection[-1]
        month_profit = current_capital * (monthly_return / 100)
        capital_projection.append(current_capital + month_profit)
    
    fig_projection = go.Figure()
    
    fig_projection.add_trace(go.Scatter(
        x=[0] + months,
        y=capital_projection,
        mode='lines+markers',
        name='Capital Projection',
        line=dict(color='#1f77b4', width=3),
        marker=dict(size=8)
    ))
    
    fig_projection.add_hline(
        y=sim_capital,
        line_dash="dash",
        line_color="gray",
        annotation_text="Initial Capital"
    )
    
    fig_projection.update_layout(
        title="12-Month Capital Projection",
        xaxis_title="Month",
        yaxis_title="Capital ($)",
        template="plotly_white",
        height=400
    )
    
    st.plotly_chart(fig_projection, use_container_width=True)
    
    # Risk Analysis
    st.markdown("---")
    st.subheader("⚠️ Risk Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Max consecutive losses
        max_consecutive_losses = st.number_input("Max Consecutive Losses", min_value=1, max_value=10, value=5)
        max_drawdown_sim = (risk_amount_sim * max_consecutive_losses / sim_capital) * 100
        
        st.metric("Estimated Max Drawdown", f"{max_drawdown_sim:.2f}%")
        
        if max_drawdown_sim > 20:
            st.error(f"⚠️ DANGER: Max drawdown > 20% dengan {max_consecutive_losses} losing trades berturut-turut")
        elif max_drawdown_sim > 10:
            st.warning(f"⚠️ Warning: Max drawdown {max_drawdown_sim:.2f}%")
        else:
            st.success(f"✅ Max drawdown dalam batas aman (<10%)")
    
    with col2:
        # Required win rate for breakeven
        risk_reward = sim_target / sim_stop_loss
        breakeven_wr = 1 / (1 + risk_reward) * 100
        
        st.metric("Breakeven Win Rate", f"{breakeven_wr:.2f}%")
        
        if sim_win_rate > breakeven_wr:
            edge = sim_win_rate - breakeven_wr
            st.success(f"✅ Edge: {edge:.2f}% di atas breakeven")
        else:
            st.error(f"⚠️ Win rate di bawah breakeven - strategi tidak profitable!")
    
    # Multi-Ticker Projection
    st.markdown("---")
    st.subheader("🎯 Multi-Ticker Portfolio Simulation")
    
    selected_tickers = st.multiselect(
        "Pilih Emiten untuk Portfolio",
        ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'META', 'NVDA', 'TSLA', 'JPM'],
        default=['AAPL', 'MSFT', 'GOOGL']
    )
    
    if selected_tickers:
        portfolio_allocation = {}
        
        col_list = st.columns(len(selected_tickers))
        for i, ticker_symbol in enumerate(selected_tickers):
            with col_list[i]:
                allocation = st.slider(f"{ticker_symbol} (%)", 0, 100, 100 // len(selected_tickers), 5)
                portfolio_allocation[ticker_symbol] = allocation
        
        total_allocation = sum(portfolio_allocation.values())
        
        if total_allocation != 100:
            st.warning(f"⚠️ Total alokasi: {total_allocation}% (harus 100%)")
        else:
            st.success(f"✅ Portfolio allocation valid (100%)")
            
            # Calculate portfolio metrics
            portfolio_metrics = []
            
            for ticker_symbol, alloc in portfolio_allocation.items():
                ticker_data = get_stock_data(ticker_symbol, period='1y')
                ticker_return = ((ticker_data['Close'].iloc[-1] / ticker_data['Close'].iloc[0]) - 1) * 100
                
                portfolio_metrics.append({
                    'Ticker': ticker_symbol,
                    'Allocation': f"{alloc}%",
                    '1Y Return': f"{ticker_return:.2f}%",
                    'Weighted Return': f"{(ticker_return * alloc / 100):.2f}%"
                })
            
            portfolio_df = pd.DataFrame(portfolio_metrics)
            st.dataframe(portfolio_df, use_container_width=True)
            
            total_weighted_return = sum([float(m['Weighted Return'].rstrip('%')) for m in portfolio_metrics])
            st.metric("Portfolio 1Y Return", f"{total_weighted_return:.2f}%")

# =============================================================================
# TAB 6: EXPORT RESULTS
# =============================================================================
with tab6:
    st.markdown(f'<div class="sub-header">{t("export_results")}</div>', unsafe_allow_html=True)
    
    st.subheader("📥 Export Analysis Results")
    
    # Prepare comprehensive data
    export_data = {
        'trader': trader_name,
        'date': trade_date.strftime('%Y-%m-%d'),
        'ticker': ticker,
        'current_price': current_price,
        'initial_capital': initial_capital,
        'trading_style': trading_style,
        'timeframe': timeframe,
        'risk_percent': risk_percent,
    }
    
    # Add fundamental data
    export_data.update({
        'pe_ratio': fundamentals['PE_Ratio'],
        'eps': fundamentals['EPS'],
        'roe': fundamentals['ROE'],
        'dividend_yield': fundamentals['Dividend_Yield'],
        'market_cap': fundamentals['Market_Cap'],
        'beta': fundamentals['Beta'],
        'sector': fundamentals['Sector']
    })
    
    # Add technical indicators
    export_data.update({
        'rsi': current_rsi,
        'macd_hist': current_macd_hist,
        'sentiment_score': sentiment_score,
        'recommendation': signal,
        'confidence': confidence
    })
    
    # Add backtest results if available
    if 'backtest_results' in st.session_state:
        results = st.session_state.backtest_results
        export_data.update({
            'backtest_win_rate': results['win_rate'],
            'backtest_profit_factor': results['profit_factor'],
            'backtest_total_return': results['total_return'],
            'backtest_max_drawdown': results['max_drawdown'],
            'backtest_total_trades': results['total_trades']
        })
    
    # CSV Export
    st.subheader("📊 Export to CSV")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Summary CSV
        summary_df = pd.DataFrame([export_data])
        csv_summary = summary_df.to_csv(index=False)
        
        st.download_button(
            label="📥 Download Summary (CSV)",
            data=csv_summary,
            file_name=f"nyse_analysis_summary_{ticker}_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )
    
    with col2:
        # Historical Data CSV
        stock_csv = stock_data.to_csv()
        
        st.download_button(
            label="📥 Download Historical Data (CSV)",
            data=stock_csv,
            file_name=f"{ticker}_historical_data_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )
    
    # Excel Export
    st.markdown("---")
    st.subheader("📈 Export to Excel")
    
    # Create Excel file
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        summary_df.to_excel(writer, sheet_name='Summary', index=False)
        
        # Convert index to timezone-naive for Excel compatibility
        stock_data_excel = stock_data.copy()
        if stock_data_excel.index.tz is not None:
            stock_data_excel.index = stock_data_excel.index.tz_localize(None)
        stock_data_excel.to_excel(writer, sheet_name='Historical Data')
        
        if 'backtest_results' in st.session_state and len(st.session_state.backtest_results['trades']) > 0:
            trades_excel = st.session_state.backtest_results['trades'].copy()
            # Convert date columns to timezone-naive
            for col in ['entry_date', 'exit_date']:
                if col in trades_excel.columns:
                    trades_excel[col] = pd.to_datetime(trades_excel[col]).dt.tz_localize(None)
            trades_excel.to_excel(writer, sheet_name='Backtest Trades', index=False)
    
    excel_data = output.getvalue()
    
    st.download_button(
        label="📥 Download Complete Report (Excel)",
        data=excel_data,
        file_name=f"nyse_complete_report_{ticker}_{datetime.now().strftime('%Y%m%d')}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    
    # PDF Export
    st.markdown("---")
    st.subheader("📄 Export to PDF")
    
    if st.button("📥 Generate PDF Report"):
        with st.spinner("Generating PDF report..."):
            # Create PDF
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Helvetica", "B", 16)
            
            # Title
            pdf.cell(0, 10, f"NYSE Blue Chips Analysis Report", ln=True, align="C")
            pdf.set_font("Helvetica", "", 12)
            pdf.cell(0, 10, f"Ticker: {ticker} | Date: {trade_date.strftime('%Y-%m-%d')}", ln=True, align="C")
            pdf.ln(10)
            
            # Summary Section
            pdf.set_font("Helvetica", "B", 14)
            pdf.cell(0, 10, "Summary", ln=True)
            pdf.set_font("Helvetica", "", 11)
            
            pdf.cell(0, 8, f"Trader: {trader_name}", ln=True)
            pdf.cell(0, 8, f"Trading Style: {trading_style}", ln=True)
            pdf.cell(0, 8, f"Initial Capital: ${initial_capital:,.2f}", ln=True)
            pdf.cell(0, 8, f"Risk per Trade: {risk_percent}%", ln=True)
            pdf.ln(5)
            
            # Fundamental Analysis
            pdf.set_font("Helvetica", "B", 14)
            pdf.cell(0, 10, "Fundamental Analysis", ln=True)
            pdf.set_font("Helvetica", "", 11)
            
            pdf.cell(0, 8, f"Current Price: ${current_price:.2f}", ln=True)
            pdf.cell(0, 8, f"P/E Ratio: {fundamentals['PE_Ratio']:.2f}", ln=True)
            pdf.cell(0, 8, f"EPS: ${fundamentals['EPS']:.2f}", ln=True)
            pdf.cell(0, 8, f"ROE: {fundamentals['ROE']:.2f}%", ln=True)
            pdf.cell(0, 8, f"Dividend Yield: {fundamentals['Dividend_Yield']:.2f}%", ln=True)
            pdf.cell(0, 8, f"Market Cap: ${fundamentals['Market_Cap']:.2f}B", ln=True)
            pdf.cell(0, 8, f"Beta: {fundamentals['Beta']:.2f}", ln=True)
            pdf.cell(0, 8, f"Sector: {fundamentals['Sector']}", ln=True)
            pdf.ln(5)
            
            # Technical Analysis
            pdf.set_font("Helvetica", "B", 14)
            pdf.cell(0, 10, "Technical Analysis", ln=True)
            pdf.set_font("Helvetica", "", 11)
            
            pdf.cell(0, 8, f"RSI: {current_rsi:.2f}", ln=True)
            pdf.cell(0, 8, f"MACD Histogram: {current_macd_hist:.4f}", ln=True)
            pdf.cell(0, 8, f"Sentiment Score: {sentiment_score:.2f}/100", ln=True)
            pdf.ln(5)
            
            # Recommendation
            pdf.set_font("Helvetica", "B", 14)
            pdf.cell(0, 10, "Recommendation", ln=True)
            pdf.set_font("Helvetica", "B", 12)
            pdf.cell(0, 10, f"{signal} (Confidence: {confidence:.1f}%)", ln=True)
            pdf.ln(5)
            
            # Backtest Results
            if 'backtest_results' in st.session_state:
                results = st.session_state.backtest_results
                pdf.set_font("Helvetica", "B", 14)
                pdf.cell(0, 10, "Backtest Results", ln=True)
                pdf.set_font("Helvetica", "", 11)
                
                pdf.cell(0, 8, f"Total Return: {results['total_return']:.2f}%", ln=True)
                pdf.cell(0, 8, f"Win Rate: {results['win_rate']:.2f}%", ln=True)
                pdf.cell(0, 8, f"Profit Factor: {results['profit_factor']:.2f}", ln=True)
                pdf.cell(0, 8, f"Max Drawdown: {results['max_drawdown']:.2f}%", ln=True)
                pdf.cell(0, 8, f"Total Trades: {results['total_trades']}", ln=True)
            
            # Disclaimer
            pdf.ln(10)
            pdf.set_font("Helvetica", "I", 9)
            pdf.multi_cell(0, 5, "Disclaimer: This report is for informational and educational purposes only. "
                          "It does not constitute financial advice. Trading stocks carries risk of loss. "
                          "Please consult with a financial professional before making investment decisions.")
            
            # Footer
            pdf.ln(5)
            pdf.set_font("Helvetica", "", 8)
            pdf.cell(0, 5, f"Generated by NYSE Blue Chips Analyzer Optimizer", ln=True, align="C")
            pdf.cell(0, 5, f"Created by Ary HH (aryhharyanto@proton.me)", ln=True, align="C")
            
            # Save PDF
            pdf_output = bytes(pdf.output())
            
            st.download_button(
                label="📥 Download PDF Report",
                data=pdf_output,
                file_name=f"nyse_analysis_{ticker}_{datetime.now().strftime('%Y%m%d')}.pdf",
                mime="application/pdf"
            )
            
            st.success("✅ PDF Report generated successfully!")
    
    # API Integration Info
    st.markdown("---")
    st.subheader("🔗 API Integration (Future)")
    
    st.info("""
    **Future API Integrations:**
    - Yahoo Finance / Alpha Vantage: Real-time stock data
    - CNBC / Investing.com: Sentiment analysis from news
    - Email / Slack: Real-time alerts
    - Zapier: Automated trade signals to broker
    
    These integrations are planned for future releases to enable real-time data and automated trading.
    """)

# Footer
st.markdown("---")
st.markdown("""
<div class="footer">
    <p><strong>NYSE Blue Chips Analyzer Optimizer</strong></p>
    <p>Created by <strong>Ary HH</strong> (aryhharyanto@proton.me)</p>
    <p>Untuk NYSE blue chips analyzer optimizer Indonesia</p>
    <p style="font-size: 0.8rem; color: #999;">
        © 2026 Ary HH. All rights reserved. Proprietary and confidential - Not for redistribution.
    </p>
</div>
""", unsafe_allow_html=True)
