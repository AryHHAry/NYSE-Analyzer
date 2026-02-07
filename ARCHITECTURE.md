# Architecture Documentation - NYSE Blue Chips Analyzer Optimizer

## System Overview

NYSE Blue Chips Analyzer Optimizer adalah web application berbasis Python yang menggunakan Streamlit framework untuk menyediakan interface interaktif dalam menganalisis dan mengoptimasi strategi trading saham blue chips di NYSE.

---

## Technology Stack

### Core Framework
- **Streamlit 1.31.0**: Web application framework
- **Python 3.8+**: Programming language

### Data Processing & Analysis
- **Pandas 2.0.3**: Data manipulation dan analysis
- **NumPy 1.24.3**: Numerical computing
- **yfinance 0.2.28**: Yahoo Finance data fetching

### Visualization
- **Matplotlib 3.7.2**: Static plotting
- **Plotly 5.17.0**: Interactive charts
- **Seaborn 0.12.2**: Statistical visualization

### Machine Learning & Optimization
- **scikit-learn 1.3.0**: ML algorithms dan classification
- **statsmodels 0.14.0**: Statistical models
- **PuLP 2.7.0**: Linear programming optimization

### Export & Reporting
- **fpdf 1.7.2**: PDF generation
- **openpyxl 3.1.2**: Excel file handling
- **Pillow 10.0.0**: Image processing

---

## Project Structure

```
nyse-analyzer/
│
├── app.py                      # Main Streamlit application
├── utils.py                    # Helper functions and calculations
├── requirements.txt            # Python dependencies
│
├── .streamlit/
│   └── config.toml            # Streamlit configuration
│
├── README.md                   # Project overview
├── INSTALL.md                  # Installation guide
├── USER_GUIDE.md              # User manual
├── ARCHITECTURE.md            # This file
├── LICENSE                     # Proprietary license
└── .gitignore                 # Git ignore rules
```

---

## Module Architecture

### 1. app.py - Main Application

**Responsibilities**:
- User interface rendering
- Session state management
- Tab-based navigation
- Data visualization
- User input handling

**Main Sections**:
```python
├── Configuration & Imports
├── Language Selection
├── Sidebar Parameters
├── Tab 1: Perencanaan (Planning)
│   ├── Strategy Builder
│   ├── Backtesting Engine
│   ├── Risk Management
│   └── Fundamental Insights
├── Tab 2: Eksekusi (Execution)
│   ├── Advanced Charting
│   ├── Order Management
│   └── Sentiment Analysis
├── Tab 3: Evaluasi (Evaluation)
│   ├── Trading Journal
│   ├── Performance Analytics
│   └── Correlation Matrix
├── Tab 4: Analisa Emiten (Stock Analysis)
│   ├── Buy/Sell Signal Generation
│   ├── Detailed Analysis
│   └── Confidence Intervals
├── Tab 5: Scenario Simulation
│   ├── What-If Analysis
│   ├── Risk Analysis
│   └── Multi-Ticker Portfolio
└── Tab 6: Export Results
    ├── CSV Export
    ├── Excel Export
    └── PDF Report
```

### 2. utils.py - Utility Functions

**Core Functions**:

#### Trading Metrics
```python
calculate_win_rate()           # Win percentage calculation
calculate_profit_factor()      # Gross profit/loss ratio
calculate_position_size()      # Position sizing based on risk
calculate_max_drawdown()       # Maximum equity drawdown
calculate_risk_reward_ratio()  # Risk-to-reward calculation
```

#### Data Fetching
```python
get_stock_data()              # Fetch historical stock data
get_fundamental_data()        # Fetch fundamental metrics
generate_dummy_stock_data()   # Fallback dummy data
generate_dummy_fundamentals() # Fallback dummy fundamentals
```

#### Technical Indicators
```python
calculate_rsi()               # Relative Strength Index
calculate_macd()              # MACD indicator
calculate_bollinger_bands()   # Bollinger Bands
calculate_ema()               # Exponential Moving Average
```

#### Analysis Functions
```python
calculate_beta()              # Volatility vs market
calculate_correlation()       # Asset correlation
calculate_sentiment_score()   # Sentiment aggregation
generate_buy_sell_signal()    # AI/ML signal generation
```

#### Strategy Functions
```python
run_backtest()               # Backtesting engine
optimize_strategy()          # Strategy optimization
```

---

## Data Flow

### 1. User Input Flow
```
User Input (Sidebar)
    ↓
Session State Update
    ↓
Data Fetching (yfinance)
    ↓
Cache Layer (@st.cache_data)
    ↓
Data Processing (utils.py)
    ↓
Visualization (Plotly/Matplotlib)
    ↓
Display to User
```

### 2. Analysis Flow
```
Stock Selection
    ↓
Historical Data Fetch
    ↓
Technical Indicators Calculation
    ↓
Fundamental Analysis
    ↓
Sentiment Analysis (Dummy)
    ↓
ML Signal Generation
    ↓
Recommendation Display
```

### 3. Backtest Flow
```
Strategy Parameters
    ↓
Historical Data
    ↓
Indicator Calculation
    ↓
Signal Generation
    ↓
Trade Simulation
    ↓
Metrics Calculation
    ↓
Equity Curve Generation
    ↓
Results Display
```

---

## Key Algorithms

### 1. RSI Calculation
```
RSI = 100 - (100 / (1 + RS))
where RS = Average Gain / Average Loss
```

### 2. MACD Calculation
```
MACD Line = EMA(12) - EMA(26)
Signal Line = EMA(9) of MACD Line
Histogram = MACD Line - Signal Line
```

### 3. Position Size Calculation
```
Risk Amount = Account Balance × Risk %
Position Size = Risk Amount / Stop Loss %
```

### 4. Win Rate Calculation
```
Win Rate = (Winning Trades / Total Trades) × 100%
```

### 5. Profit Factor Calculation
```
Profit Factor = Gross Profit / Gross Loss
```

### 6. Buy/Sell Signal Generation
```python
Score = 0

# Fundamental scoring
if P/E < 20: score += 1
if ROE > 15: score += 1
if Dividend Yield > 3: score += 0.5

# Technical scoring
if RSI < 30: score += 2  # Oversold
if RSI > 70: score -= 2  # Overbought
if MACD_Hist > 0: score += 1

# Sentiment scoring
if Sentiment > 70: score += 1

# Decision
if score >= 2: signal = "Buy"
elif score <= -2: signal = "Sell"
else: signal = "Hold"
```

---

## State Management

### Session State Variables
```python
st.session_state = {
    'language': 'id' | 'en',
    'backtest_results': {
        'trades': DataFrame,
        'equity_curve': List,
        'metrics': Dict
    }
}
```

### Caching Strategy
```python
@st.cache_data(ttl=3600)  # 1 hour cache
def load_stock_data(ticker, period):
    # Expensive operation cached for 1 hour
    pass
```

---

## API Integration Points (Future)

### Current Status: Dummy Implementation

**Planned Integrations**:

1. **Yahoo Finance / Alpha Vantage**
   - Endpoint: Real-time stock data
   - Method: REST API
   - Authentication: API Key

2. **CNBC / Investing.com**
   - Endpoint: News sentiment
   - Method: Web scraping / API
   - Purpose: Sentiment analysis

3. **Email / Slack**
   - Purpose: Real-time alerts
   - Method: Webhook / SMTP

4. **Zapier**
   - Purpose: Automated trade signals
   - Method: Webhook integration

**Implementation Hook Structure**:
```python
# Future API call structure
def fetch_real_sentiment(ticker):
    """
    Future implementation for real sentiment data
    Currently returns dummy data
    """
    # TODO: Implement API call
    # response = requests.get(f"https://api.example.com/sentiment/{ticker}")
    # return response.json()
    
    # Dummy implementation
    return generate_dummy_sentiment(ticker)
```

---

## Performance Optimization

### 1. Caching
- Stock data cached for 1 hour
- Fundamental data cached for 1 hour
- Reduces API calls and load time

### 2. Lazy Loading
- Charts only rendered when tab is active
- Heavy computations deferred until needed

### 3. Data Sampling
- For large datasets, use sampling for visualization
- Full data available for export

---

## Security Considerations

### Current Implementation
- No authentication (local deployment)
- No database (stateless)
- No sensitive data storage

### Future Considerations (Enterprise)
- User authentication (OAuth 2.0)
- API key management
- Data encryption at rest
- 2FA implementation
- SEC compliance logging

---

## Scalability

### Current Limitations
- Single-user local deployment
- Limited by local resources
- No concurrent user support

### Scaling Strategy (Future)
1. **Horizontal Scaling**: Deploy on cloud (AWS, GCP, Azure)
2. **Database**: PostgreSQL for persistent storage
3. **Caching**: Redis for distributed caching
4. **Load Balancing**: Nginx for traffic distribution
5. **CDN**: CloudFlare for static assets

---

## Error Handling

### Strategy
```python
try:
    data = yfinance.download(ticker)
    if data.empty:
        # Fallback to dummy data
        data = generate_dummy_data()
except Exception as e:
    # Log error and use dummy data
    st.warning("Using dummy data due to API error")
    data = generate_dummy_data()
```

### User Feedback
- Clear error messages
- Fallback to dummy data when API fails
- Warning boxes for important notes

---

## Testing Strategy

### Manual Testing
- Test each tab functionality
- Verify calculations
- Check export functionality
- Test with different parameters

### Future Automated Testing
```python
# Unit tests
pytest tests/test_utils.py

# Integration tests
pytest tests/test_integration.py

# UI tests
pytest tests/test_ui.py
```

---

## Deployment

### Local Deployment
```bash
streamlit run app.py
```

### Production Deployment (Future)
1. **Streamlit Cloud**: One-click deployment
2. **Docker**: Containerized deployment
3. **AWS/GCP/Azure**: Cloud deployment

**Docker Example**:
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py"]
```

---

## Monitoring & Analytics

### Future Implementation
- User activity logging
- Performance metrics
- Error tracking (Sentry)
- Usage analytics
- A/B testing framework

---

## Maintenance

### Update Procedure
1. Update dependencies: `pip install -r requirements.txt --upgrade`
2. Test all features
3. Clear cache: `streamlit cache clear`
4. Deploy new version

### Backup Strategy
- Regular code backups (Git)
- User data backups (if database implemented)
- Configuration backups

---

## Future Roadmap

### Phase 1 (Current) ✅
- Core functionality
- Dummy data implementation
- Basic UI/UX

### Phase 2 (Q2 2026)
- Real-time API integration
- Advanced ML models
- User authentication

### Phase 3 (Q3 2026)
- Multi-user support
- Database implementation
- Enterprise features

### Phase 4 (Q4 2026)
- Mobile app
- Automated trading integration
- Advanced AI predictions

---

## Contact & Support

**Developer**: Ary HH  
**Email**: aryhharyanto@proton.me  
**Purpose**: NYSE blue chips analyzer optimizer Indonesia

---

**Document Version**: 1.0  
**Last Updated**: February 2026
