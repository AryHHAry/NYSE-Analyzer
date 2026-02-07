# User Guide - NYSE Blue Chips Analyzer Optimizer

## Panduan Lengkap Penggunaan

Selamat datang di NYSE Blue Chips Analyzer Optimizer! Tool ini dirancang untuk membantu Anda menganalisis dan mengoptimasi strategi trading saham blue chips di NYSE.

---

## 🎯 Memulai

### 1. Jalankan Aplikasi

```bash
streamlit run app.py
```

Aplikasi akan terbuka di browser pada `http://localhost:8501`

### 2. Pilih Bahasa

Di pojok kanan atas, pilih bahasa yang diinginkan:
- 🇮🇩 Bahasa Indonesia
- 🇬🇧 English

---

## 📊 Interface Overview

### Sidebar (Parameter Trading)

Di sidebar kiri, Anda dapat mengatur:

1. **Nama Trader**: Identitas Anda (default: Anonymous)
2. **Tanggal Trading**: Tanggal analisis
3. **Modal Awal**: Jumlah modal dalam USD (default: $10,000)
4. **Gaya Trading**: 
   - Scalping (jangka sangat pendek)
   - Day Trading (dalam hari yang sama)
   - Swing Trading (beberapa hari/minggu)
   - Position Trading (jangka panjang)
5. **Timeframe**: 1m, 5m, 15m, 1h, 4h, 1d, 1w, 1mo
6. **Kode Emiten**: Pilih saham NYSE (AAPL, MSFT, GOOGL, dll.)
7. **Sektor**: Technology, Finance, Healthcare, dll.
8. **Risiko per Trade**: 0.5% - 5% dari modal

---

## 📋 Tab 1: PERENCANAAN

### Strategy Builder

**Fungsi**: Membangun strategi trading dengan indikator teknikal

**Parameter yang dapat diatur**:
- **RSI Period**: Periode untuk RSI (default: 14)
- **RSI Oversold**: Level oversold (default: 30)
- **RSI Overbought**: Level overbought (default: 70)
- **MACD Fast/Slow/Signal**: Parameter MACD
- **Bollinger Bands**: Period dan standar deviasi
- **EMA Period**: Periode Exponential Moving Average

**Tips Penggunaan**:
- RSI < 30 → Sinyal BUY (oversold)
- RSI > 70 → Sinyal SELL (overbought)
- Untuk swing trading, gunakan periode lebih panjang (20-30)
- Untuk day trading, gunakan periode lebih pendek (10-14)

### Backtesting Engine

**Fungsi**: Menguji strategi Anda dengan data historis

**Cara Menggunakan**:
1. Pilih periode backtest (3mo, 6mo, 1y, 2y)
2. Klik tombol "🚀 Jalankan Backtest"
3. Lihat hasil:
   - **Total Return**: Persentase profit/loss
   - **Win Rate**: Persentase trade yang profit
   - **Profit Factor**: Rasio profit vs loss
   - **Max Drawdown**: Kerugian maksimal dari puncak

**Interpretasi Hasil**:
- Win Rate > 50% → Strategi bagus
- Profit Factor > 2.0 → Strategi sangat menguntungkan
- Max Drawdown < 20% → Risiko terkontrol

### Risk Management Calculator

**Fungsi**: Menghitung position size dan risiko optimal

**Output**:
- **Position Size**: Jumlah USD yang sebaiknya diinvestasikan
- **Jumlah Saham**: Berapa lembar saham yang dibeli
- **Risiko ($)**: Total risiko dalam dollar
- **Risk-to-Reward Ratio**: Perbandingan potensi profit vs loss

**Tips**:
- Gunakan risiko 1-2% per trade untuk pemula
- Risk-to-Reward minimal 1:2 (profit target 2x dari stop loss)
- Selalu set stop loss sebelum entry

### Fundamental Insights

**Fungsi**: Analisis fundamental perusahaan

**Metrik yang ditampilkan**:
- **P/E Ratio**: Valuasi harga vs earnings
  - < 15: Undervalued
  - 15-25: Fair value
  - > 30: Overvalued
- **EPS**: Earnings Per Share
- **ROE**: Return on Equity (> 15% = bagus)
- **Dividend Yield**: Dividen tahunan (> 3% = menarik)
- **Market Cap**: Kapitalisasi pasar
- **Beta**: Volatilitas vs pasar (< 1 = lebih stabil)

---

## 🎯 Tab 2: EKSEKUSI

### Advanced Charting

**Fungsi**: Visualisasi harga dan indikator

**Fitur**:
- **Jenis Chart**: Candlestick, Line, OHLC
- **Indikator**: EMA, Bollinger Bands, Volume
- **RSI Chart**: Menampilkan overbought/oversold zones
- **MACD Chart**: Signal line dan histogram

**Cara Membaca**:
- Candlestick hijau = bullish (naik)
- Candlestick merah = bearish (turun)
- Harga di atas EMA = trend naik
- Harga di bawah EMA = trend turun

### Order Management

**Fungsi**: Simulasi penempatan order (dummy)

**Tipe Order**:
- **Market**: Eksekusi langsung di harga pasar
- **Limit**: Eksekusi di harga tertentu
- **Stop**: Trigger order saat harga mencapai level tertentu
- **Trailing Stop**: Stop loss yang mengikuti harga
- **OCO** (One-Cancels-Other): Kombinasi order

**Time in Force**:
- **Day**: Order berlaku sampai akhir hari
- **GTC** (Good Till Cancelled): Sampai dibatalkan
- **IOC** (Immediate or Cancel): Eksekusi langsung atau batal
- **FOK** (Fill or Kill): Semua atau tidak sama sekali

### Sentiment Analysis

**Fungsi**: Menganalisis sentimen pasar dari berita dan social media

**Skor Sentiment**:
- 70-100: Sangat Positif 🚀
- 50-70: Positif 👍
- 30-50: Netral 😐
- 0-30: Negatif 👎

**Tips**:
- Kombinasikan dengan analisis teknikal
- Sentiment positif + RSI oversold = strong buy signal
- Sentiment negatif + RSI overbought = strong sell signal

---

## 📊 Tab 3: EVALUASI

### Trading Journal

**Fungsi**: Mencatat semua trading activity

**Informasi yang Tersimpan**:
- Entry/Exit date dan price
- Jumlah saham
- Profit/Loss
- Strategy yang digunakan

**Export**: Download sebagai CSV untuk analisis lebih lanjut

### Performance Analytics

**Fungsi**: Evaluasi kinerja trading

**Visualisasi**:
- **Win/Loss Distribution**: Pie chart persentase menang/kalah
- **Profit Distribution**: Histogram distribusi profit
- **Monthly Performance**: Bar chart profit per bulan

**Metrik Kunci**:
- Total Trades
- Win Rate
- Profit Factor
- Max Drawdown
- Average Win

### Correlation Matrix

**Fungsi**: Melihat korelasi antar saham dan S&P 500

**Interpretasi**:
- Korelasi 1.0 = Bergerak sama persis
- Korelasi 0.0 = Tidak ada hubungan
- Korelasi -1.0 = Bergerak berlawanan

**Tips**:
- Diversifikasi dengan saham yang korelasi rendah
- High correlation dengan S&P 500 = ikut market trend
- Low correlation = pergerakan independen

---

## 🔍 Tab 4: ANALISA EMITEN

### Rekomendasi Hold/Buy/Sell

**Output Utama**:
- **🟢 BUY**: Signal untuk membeli
- **🟡 HOLD**: Pertahankan posisi
- **🔴 SELL**: Signal untuk menjual
- **Confidence Score**: Tingkat keyakinan (0-100%)

**Dasar Keputusan**:
1. **Fundamental**: P/E, ROE, Dividend
2. **Teknikal**: RSI, MACD, Bollinger Bands
3. **Sentiment**: News dan social media

### Analisa Detail

**Fundamental Points**:
- Evaluasi valuasi (P/E)
- Profitabilitas (ROE)
- Dividen
- Volatilitas (Beta)

**Technical Points**:
- RSI level
- MACD direction
- Bollinger Bands position
- Sentiment score

### Rekomendasi Actionable

**Contoh Output**:
- ✅ "Pertimbangkan untuk membeli AAPL pada level $175"
- 🎯 "Entry point: $175, Target: $192.50, Stop Loss: $166.25"
- 💡 "RSI rendah (28.5) - momentum buy kuat"

### Confidence Interval

**Fungsi**: Proyeksi harga 30 hari ke depan dengan uncertainty

**Interpretasi**:
- **Expected Price**: Harga yang diprediksi
- **Upper/Lower Bound**: Range harga dengan 95% confidence
- **Historical Volatility**: Ukuran ketidakpastian

---

## 🎮 Tab 5: SCENARIO SIMULATION

### What-If Analysis

**Fungsi**: Simulasi berbagai skenario trading

**Parameter yang Bisa Diubah**:
- Modal awal
- Risiko per trade
- Stop loss
- Target profit
- Estimasi win rate
- Trades per bulan

**Output**:
- Position size optimal
- Monthly return projection
- Annual return
- Final capital after 1 year
- 12-month capital projection chart

### Risk Analysis

**Fungsi**: Analisis risiko strategi

**Metrik**:
- **Max Drawdown**: Estimasi kerugian maksimal
- **Breakeven Win Rate**: Win rate minimal untuk profit

**Tips**:
- Max drawdown < 20% = aman
- Win rate harus > Breakeven WR
- Edge = Win Rate - Breakeven WR (semakin besar semakin baik)

### Multi-Ticker Portfolio

**Fungsi**: Simulasi portfolio dengan beberapa saham

**Cara Menggunakan**:
1. Pilih 3-5 saham
2. Atur alokasi (total harus 100%)
3. Lihat weighted return portfolio

---

## 📥 Tab 6: EXPORT RESULTS

### Export Options

**CSV Export**:
- Summary: Data ringkasan analisis
- Historical Data: Data harga historis

**Excel Export**:
- Complete Report: Semua data dalam satu file
- Multiple sheets: Summary, Historical, Backtest

**PDF Export**:
- Professional report format
- Includes:
  - Summary
  - Fundamental analysis
  - Technical analysis
  - Recommendation
  - Backtest results
  - Disclaimer

---

## 💡 Best Practices

### Untuk Pemula:

1. **Mulai dengan modal kecil** ($1,000 - $5,000)
2. **Gunakan risiko 1% per trade**
3. **Fokus pada 2-3 saham** yang Anda pahami
4. **Selalu set stop loss**
5. **Jangan trading berdasarkan emosi**

### Untuk Trader Berpengalaman:

1. **Backtest strategi** minimal 6 bulan
2. **Gunakan multiple timeframes** untuk konfirmasi
3. **Kombinasikan fundamental + technical**
4. **Monitor correlation** untuk diversifikasi
5. **Keep trading journal** untuk improvement

### Risk Management:

1. **Never risk more than 2%** per trade
2. **Risk-to-Reward minimal 1:2**
3. **Diversifikasi** (3-5 saham berbeda)
4. **Set max daily loss** (misal 6% dari modal)
5. **Use position sizing calculator**

---

## ⚠️ Important Notes

### Disclaimer

**Tool ini BUKAN saran investasi!**

- Untuk edukasi dan analisis saja
- Hasil backtest bukan jaminan profit di masa depan
- Trading saham mengandung risiko kerugian
- Konsultasikan dengan financial advisor sebelum trading

### Data Sources

- **Stock Data**: Yahoo Finance (via yfinance)
- **Fundamental**: Company filings
- **Sentiment**: Dummy data (untuk demo)
- **Alerts**: Dummy implementation

### Limitations

1. **Sentiment analysis** menggunakan dummy data
2. **Order execution** adalah simulasi
3. **Real-time data** mungkin delay
4. **Backtest** tidak memperhitungkan slippage dan fees

---

## 🆘 Troubleshooting

### Data tidak muncul?
→ Check internet connection, refresh page

### Backtest error?
→ Pilih periode yang lebih pendek, coba ticker lain

### Chart tidak loading?
→ Clear browser cache, reload page

### Export PDF gagal?
→ Check fpdf installation: `pip install fpdf`

---

## 📞 Support

Butuh bantuan? Kontak:

**Email**: aryhharyanto@proton.me

---

**Selamat Trading! 📊🚀**
