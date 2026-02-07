# API Integration Guide (Future Implementation)

Dokumentasi untuk integrasi API eksternal yang direncanakan untuk versi mendatang.

---

## 🎯 Overview

NYSE Blue Chips Analyzer Optimizer v1.0 saat ini menggunakan dummy data untuk beberapa fitur. Dokumen ini menjelaskan rencana integrasi API real untuk fitur-fitur tersebut.

---

## 📊 Data Sources API

### 1. Yahoo Finance / Alpha Vantage

**Purpose**: Real-time stock data, historical prices, fundamental metrics

**Current Status**: ✅ Partially implemented (yfinance)

**Future Enhancement**:
- Real-time streaming data
- Pre-market and after-hours data
- More detailed fundamental data
- Institutional ownership data

**Implementation Example**:
```python
import yfinance as yf

def get_realtime_data(ticker):
    """
    Get real-time stock data
    """
    stock = yf.Ticker(ticker)
    
    # Real-time quote
    info = stock.info
    
    return {
        'price': info.get('currentPrice'),
        'volume': info.get('volume'),
        'bid': info.get('bid'),
        'ask': info.get('ask'),
        'day_high': info.get('dayHigh'),
        'day_low': info.get('dayLow'),
        'timestamp': datetime.now()
    }
```

**Alpha Vantage Alternative**:
```python
import requests

ALPHA_VANTAGE_API_KEY = 'YOUR_API_KEY'

def get_fundamental_data(ticker):
    """
    Get fundamental data from Alpha Vantage
    """
    url = f'https://www.alphavantage.co/query'
    params = {
        'function': 'OVERVIEW',
        'symbol': ticker,
        'apikey': ALPHA_VANTAGE_API_KEY
    }
    
    response = requests.get(url, params=params)
    data = response.json()
    
    return {
        'pe_ratio': float(data.get('PERatio', 0)),
        'eps': float(data.get('EPS', 0)),
        'dividend_yield': float(data.get('DividendYield', 0)),
        'market_cap': float(data.get('MarketCapitalization', 0))
    }
```

**Rate Limits**:
- yfinance: No official limits, but use caching
- Alpha Vantage Free: 5 calls/minute, 500 calls/day
- Alpha Vantage Premium: Higher limits

**Cost**:
- yfinance: Free
- Alpha Vantage: Free tier available, Premium from $49.99/month

---

### 2. News & Sentiment API

**Purpose**: Real-time sentiment analysis from news sources

**Current Status**: ❌ Using dummy data

**Planned Sources**:
- NewsAPI.org
- Finnhub
- Benzinga
- Twitter/X API for social sentiment

**Implementation Example**:

```python
import requests

NEWS_API_KEY = 'YOUR_NEWS_API_KEY'

def get_news_sentiment(ticker):
    """
    Get news sentiment from NewsAPI
    """
    url = 'https://newsapi.org/v2/everything'
    params = {
        'q': ticker,
        'apiKey': NEWS_API_KEY,
        'language': 'en',
        'sortBy': 'publishedAt',
        'pageSize': 20
    }
    
    response = requests.get(url, params=params)
    articles = response.json().get('articles', [])
    
    # Simple sentiment analysis
    positive_count = 0
    negative_count = 0
    
    for article in articles:
        title = article.get('title', '').lower()
        description = article.get('description', '').lower()
        
        # Simple keyword-based sentiment
        positive_keywords = ['gain', 'rise', 'profit', 'growth', 'beat', 'strong']
        negative_keywords = ['loss', 'fall', 'decline', 'weak', 'miss', 'drop']
        
        text = f"{title} {description}"
        
        if any(word in text for word in positive_keywords):
            positive_count += 1
        if any(word in text for word in negative_keywords):
            negative_count += 1
    
    return {
        'positive_count': positive_count,
        'negative_count': negative_count,
        'total_articles': len(articles),
        'articles': articles
    }
```

**Advanced Sentiment with NLP**:
```python
from textblob import TextBlob

def analyze_sentiment_nlp(text):
    """
    Advanced sentiment analysis using TextBlob
    """
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity  # -1 to 1
    
    if polarity > 0.1:
        return 'positive'
    elif polarity < -0.1:
        return 'negative'
    else:
        return 'neutral'
```

**Rate Limits**:
- NewsAPI Free: 100 requests/day
- NewsAPI Developer: 250 requests/day ($449/month)
- Finnhub Free: 60 API calls/minute

**Cost**:
- NewsAPI: Free tier available, paid from $449/month
- Finnhub: Free tier available, Premium from $59.99/month

---

### 3. Alert & Notification Systems

**Purpose**: Real-time alerts via email, Slack, SMS

**Current Status**: ❌ Dummy implementation

#### Email Alerts

**Implementation**:
```python
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_email_alert(ticker, price, alert_type):
    """
    Send price alert via email
    """
    sender_email = "your_email@gmail.com"
    receiver_email = "user_email@example.com"
    password = "your_app_password"
    
    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = receiver_email
    message["Subject"] = f"NYSE Alert: {ticker} - {alert_type}"
    
    body = f"""
    Alert triggered for {ticker}
    
    Type: {alert_type}
    Current Price: ${price:.2f}
    Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    
    Check your NYSE Blue Chips Analyzer for details.
    """
    
    message.attach(MIMEText(body, "plain"))
    
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender_email, password)
        server.sendmail(sender_email, receiver_email, message.as_string())
```

#### Slack Alerts

**Implementation**:
```python
import requests

SLACK_WEBHOOK_URL = 'https://hooks.slack.com/services/YOUR/WEBHOOK/URL'

def send_slack_alert(ticker, price, alert_type):
    """
    Send alert to Slack channel
    """
    message = {
        "text": f"🚨 NYSE Alert: {ticker}",
        "blocks": [
            {
                "type": "header",
                "text": {
                    "type": "plain_text",
                    "text": f"Alert: {ticker} - {alert_type}"
                }
            },
            {
                "type": "section",
                "fields": [
                    {
                        "type": "mrkdwn",
                        "text": f"*Current Price:*\n${price:.2f}"
                    },
                    {
                        "type": "mrkdwn",
                        "text": f"*Time:*\n{datetime.now().strftime('%H:%M:%S')}"
                    }
                ]
            }
        ]
    }
    
    response = requests.post(SLACK_WEBHOOK_URL, json=message)
    return response.status_code == 200
```

#### SMS Alerts (Twilio)

**Implementation**:
```python
from twilio.rest import Client

TWILIO_ACCOUNT_SID = 'YOUR_ACCOUNT_SID'
TWILIO_AUTH_TOKEN = 'YOUR_AUTH_TOKEN'
TWILIO_PHONE_NUMBER = '+1234567890'

def send_sms_alert(ticker, price, alert_type, user_phone):
    """
    Send SMS alert via Twilio
    """
    client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
    
    message = client.messages.create(
        body=f"NYSE Alert: {ticker} {alert_type} at ${price:.2f}",
        from_=TWILIO_PHONE_NUMBER,
        to=user_phone
    )
    
    return message.sid
```

**Cost**:
- Email (Gmail): Free
- Slack: Free (webhook)
- Twilio SMS: ~$0.0075 per SMS

---

### 4. Automated Trading Integration

**Purpose**: Execute trades automatically via broker API

**Current Status**: ❌ Not implemented

**Planned Integration**: Zapier + Interactive Brokers / TD Ameritrade

#### Via Zapier Webhook

**Implementation**:
```python
import requests

ZAPIER_WEBHOOK_URL = 'https://hooks.zapier.com/hooks/catch/YOUR/WEBHOOK/ID'

def send_trade_signal(ticker, action, quantity, price):
    """
    Send trade signal to Zapier webhook
    Zapier will forward to broker API
    """
    payload = {
        'ticker': ticker,
        'action': action,  # 'BUY' or 'SELL'
        'quantity': quantity,
        'price': price,
        'timestamp': datetime.now().isoformat(),
        'source': 'NYSE_Blue_Chips_Analyzer'
    }
    
    response = requests.post(ZAPIER_WEBHOOK_URL, json=payload)
    
    return {
        'success': response.status_code == 200,
        'response': response.json()
    }
```

#### Direct Interactive Brokers Integration

**Implementation** (requires ib_insync):
```python
from ib_insync import IB, Stock, MarketOrder

def execute_trade_ib(ticker, action, quantity):
    """
    Execute trade via Interactive Brokers API
    """
    ib = IB()
    ib.connect('127.0.0.1', 7497, clientId=1)
    
    # Create contract
    contract = Stock(ticker, 'SMART', 'USD')
    
    # Create order
    order = MarketOrder(action, quantity)
    
    # Place order
    trade = ib.placeOrder(contract, order)
    
    ib.disconnect()
    
    return {
        'orderId': trade.order.orderId,
        'status': trade.orderStatus.status
    }
```

**Requirements**:
- Interactive Brokers account
- TWS or IB Gateway running
- ib_insync Python package

**Cost**:
- Zapier: Free tier (100 tasks/month), paid from $19.99/month
- Interactive Brokers: Commission-based

---

## 🔐 Security Best Practices

### 1. API Key Management

**Never hardcode API keys!**

Use environment variables:
```python
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv('ALPHA_VANTAGE_API_KEY')
```

Create `.env` file:
```
ALPHA_VANTAGE_API_KEY=your_key_here
NEWS_API_KEY=your_key_here
SLACK_WEBHOOK_URL=your_webhook_url
```

Add `.env` to `.gitignore`!

### 2. Rate Limiting

Implement rate limiting:
```python
from time import sleep
from functools import wraps

def rate_limit(calls_per_minute):
    """
    Rate limiting decorator
    """
    min_interval = 60.0 / calls_per_minute
    
    def decorator(func):
        last_called = [0.0]
        
        @wraps(func)
        def wrapper(*args, **kwargs):
            elapsed = time.time() - last_called[0]
            left_to_wait = min_interval - elapsed
            
            if left_to_wait > 0:
                sleep(left_to_wait)
            
            ret = func(*args, **kwargs)
            last_called[0] = time.time()
            return ret
        
        return wrapper
    return decorator

@rate_limit(calls_per_minute=5)
def get_data(ticker):
    # API call here
    pass
```

### 3. Error Handling

Robust error handling:
```python
import requests
from requests.exceptions import RequestException

def safe_api_call(url, params, max_retries=3):
    """
    API call with retry logic
    """
    for attempt in range(max_retries):
        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        
        except RequestException as e:
            if attempt == max_retries - 1:
                # Last attempt failed
                print(f"API call failed after {max_retries} attempts: {e}")
                return None
            
            # Wait before retry
            sleep(2 ** attempt)  # Exponential backoff
    
    return None
```

---

## 📅 Implementation Roadmap

### Phase 1 (Q2 2026)
- ✅ Yahoo Finance real-time data
- ✅ Email alerts
- ✅ Basic sentiment from NewsAPI

### Phase 2 (Q3 2026)
- 📋 Slack/SMS alerts
- 📋 Advanced NLP sentiment
- 📋 Finnhub integration

### Phase 3 (Q4 2026)
- 📋 Zapier automation
- 📋 Interactive Brokers integration
- 📋 WebSocket real-time streaming

---

## 💰 Cost Estimation

### Monthly API Costs (Estimated)

| Service | Tier | Cost |
|---------|------|------|
| Alpha Vantage | Premium | $49.99 |
| NewsAPI | Developer | $449.00 |
| Twilio SMS | ~100 SMS | $0.75 |
| Zapier | Starter | $19.99 |
| **Total** | | **~$519.73/month** |

### Free Tier Option

| Service | Tier | Cost |
|---------|------|------|
| yfinance | Free | $0 |
| NewsAPI | Free | $0 |
| Email (Gmail) | Free | $0 |
| Slack Webhook | Free | $0 |
| **Total** | | **$0/month** |

---

## 🧪 Testing API Integrations

### Test Script Example

```python
def test_api_integrations():
    """
    Test all API integrations
    """
    print("Testing API Integrations...")
    print("-" * 50)
    
    # Test Yahoo Finance
    try:
        data = get_stock_data('AAPL')
        print("✅ Yahoo Finance: OK")
    except Exception as e:
        print(f"❌ Yahoo Finance: {e}")
    
    # Test NewsAPI
    try:
        news = get_news_sentiment('AAPL')
        print("✅ NewsAPI: OK")
    except Exception as e:
        print(f"❌ NewsAPI: {e}")
    
    # Test Email Alert
    try:
        send_email_alert('AAPL', 175.50, 'Price Above')
        print("✅ Email Alert: OK")
    except Exception as e:
        print(f"❌ Email Alert: {e}")
    
    print("-" * 50)
    print("Testing complete!")

if __name__ == '__main__':
    test_api_integrations()
```

---

## 📞 Support

For API integration questions:
**Email**: aryhharyanto@proton.me

---

**Last Updated**: February 2026  
**Version**: 1.0
