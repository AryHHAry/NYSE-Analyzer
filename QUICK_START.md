# Quick Start Guide

Panduan cepat untuk memulai menggunakan NYSE Blue Chips Analyzer Optimizer dalam 5 menit!

---

## 🚀 Cara Tercepat (Recommended)

### Windows
1. Double-click file `run.bat`
2. Tunggu aplikasi terbuka di browser
3. Selesai!

### Linux/Mac
1. Open Terminal
2. Navigate ke folder project:
   ```bash
   cd /path/to/nyse-analyzer
   ```
3. Jalankan:
   ```bash
   ./run.sh
   ```
4. Aplikasi akan terbuka di browser

---

## 📝 Manual Setup (Alternative)

### 1. Install Dependencies

```bash
# Buat virtual environment (opsional tapi recommended)
python -m venv venv

# Aktifkan virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

### 2. Run Aplikasi

```bash
streamlit run app.py
```

### 3. Open Browser

Buka browser dan kunjungi: `http://localhost:8501`

---

## 🎯 Tutorial 5 Menit

### Step 1: Pilih Saham (30 detik)
1. Di **sidebar kiri**, pilih saham dari dropdown "Kode Emiten"
2. Contoh: Pilih **AAPL** (Apple Inc.)

### Step 2: Set Parameter Trading (1 menit)
1. **Modal Awal**: Masukkan $10,000 (atau sesuai modal Anda)
2. **Gaya Trading**: Pilih "Swing Trading"
3. **Risiko per Trade**: Set 2%
4. Biarkan parameter lain default

### Step 3: Lihat Analisa Fundamental (1 menit)
1. Buka **Tab 1: Perencanaan**
2. Scroll ke bagian "Fundamental Insights"
3. Lihat metrik penting:
   - P/E Ratio (valuasi)
   - ROE (profitabilitas)
   - Dividend Yield (dividen)
   - Beta (risiko)

### Step 4: Jalankan Backtest (1 menit)
1. Masih di **Tab 1**
2. Scroll ke "Backtesting Engine"
3. Klik tombol **"🚀 Jalankan Backtest"**
4. Tunggu 10-20 detik
5. Lihat hasil:
   - Win Rate (persentase menang)
   - Profit Factor
   - Total Return

### Step 5: Lihat Rekomendasi (1 menit)
1. Buka **Tab 4: Analisa Emiten**
2. Lihat rekomendasi besar:
   - 🟢 **BUY** = Signal beli
   - 🟡 **HOLD** = Tahan posisi
   - 🔴 **SELL** = Signal jual
3. Perhatikan **Confidence Score** (tingkat keyakinan)
4. Baca **Rekomendasi Actionable** untuk action konkret

### Step 6: Export Hasil (30 detik)
1. Buka **Tab 6: Export Results**
2. Klik **"📥 Download Summary (CSV)"** untuk data mentah
3. Atau klik **"📥 Generate PDF Report"** untuk laporan lengkap

---

## 💡 Tips Cepat

### Untuk Analisa Cepat:
1. Pilih saham → Lihat Tab 4 → Lihat rekomendasi → Selesai!

### Untuk Analisa Mendalam:
1. Tab 1: Lihat fundamental + jalankan backtest
2. Tab 2: Lihat chart dan sentiment
3. Tab 3: Evaluasi performance
4. Tab 4: Baca rekomendasi detail
5. Tab 5: Simulasi skenario what-if
6. Tab 6: Export untuk dokumentasi

### Shortcut Keyboard:
- `R`: Refresh halaman
- `Ctrl + -/+`: Zoom in/out
- `Ctrl + 0`: Reset zoom

---

## 🔍 Contoh Use Case

### Skenario 1: "Saya mau beli saham AAPL, apakah sekarang waktu yang tepat?"

**Langkah:**
1. Pilih AAPL di sidebar
2. Buka Tab 4
3. Lihat rekomendasi:
   - Jika **BUY** dengan confidence >70% → Good timing
   - Jika **HOLD** → Tunggu sinyal lebih jelas
   - Jika **SELL** → Jangan beli dulu

### Skenario 2: "Saya ingin tahu strategi RSI optimal untuk MSFT"

**Langkah:**
1. Pilih MSFT di sidebar
2. Buka Tab 1
3. Atur parameter RSI (coba 30/70, 25/75, 20/80)
4. Klik "Jalankan Backtest" untuk setiap setting
5. Bandingkan Win Rate dan Profit Factor
6. Pilih setting dengan hasil terbaik

### Skenario 3: "Berapa position size yang aman untuk trade dengan modal $5000?"

**Langkah:**
1. Set Modal Awal = $5,000
2. Set Risiko = 2%
3. Buka Tab 1 → Risk Management Calculator
4. Set Stop Loss % (misal 5%)
5. Lihat output:
   - Position Size (berapa $ yang diinvest)
   - Jumlah Saham (berapa lembar)
   - Risiko ($) (maksimal kerugian)

---

## ⚠️ Troubleshooting Cepat

**Masalah**: Aplikasi tidak bisa dibuka
- **Solusi**: Pastikan Python terinstall, jalankan `python --version`

**Masalah**: Error saat install dependencies
- **Solusi**: Update pip dulu: `pip install --upgrade pip`

**Masalah**: Data tidak muncul
- **Solusi**: Refresh halaman (tekan R) atau check internet connection

**Masalah**: Backtest lambat
- **Solusi**: Pilih periode lebih pendek (3mo instead of 1y)

**Masalah**: Chart tidak muncul
- **Solusi**: Clear browser cache, reload page

---

## 📖 Pelajari Lebih Lanjut

- **USER_GUIDE.md**: Panduan lengkap semua fitur
- **INSTALL.md**: Panduan instalasi detail
- **ARCHITECTURE.md**: Dokumentasi teknis

---

## 📞 Butuh Bantuan?

**Email**: aryhharyanto@proton.me

---

**Selamat menggunakan NYSE Blue Chips Analyzer! 🎉**

Happy trading! 📊🚀
