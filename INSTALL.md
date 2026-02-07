# Installation Guide - NYSE Blue Chips Analyzer Optimizer

## System Requirements

- **Operating System**: Windows 10/11, macOS 10.14+, or Linux (Ubuntu 20.04+)
- **Python**: Version 3.8 or higher
- **RAM**: Minimum 4GB (8GB recommended)
- **Disk Space**: At least 500MB free space
- **Internet Connection**: Required for downloading packages and fetching stock data

## Step-by-Step Installation

### 1. Install Python

If you don't have Python installed:

**Windows:**
1. Download Python from https://www.python.org/downloads/
2. Run the installer and **check "Add Python to PATH"**
3. Verify installation:
   ```cmd
   python --version
   ```

**macOS:**
```bash
# Using Homebrew
brew install python3
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install python3 python3-pip
```

### 2. Clone or Download the Project

```bash
# If using git
git clone <repository-url>
cd nyse-analyzer

# Or download and extract the ZIP file
```

### 3. Create Virtual Environment (Recommended)

**Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

**Note**: Installation may take 5-10 minutes depending on your internet speed.

### 5. Verify Installation

```bash
# Test if all packages are installed correctly
python -c "import streamlit, pandas, numpy, yfinance; print('All packages installed successfully!')"
```

### 6. Run the Application

```bash
streamlit run app.py
```

The application will automatically open in your default web browser at `http://localhost:8501`

## Troubleshooting

### Common Issues and Solutions

#### 1. "streamlit: command not found"

**Solution**: Make sure your virtual environment is activated and streamlit is installed:
```bash
pip install streamlit
```

#### 2. "No module named 'yfinance'"

**Solution**: Install missing packages:
```bash
pip install yfinance
```

#### 3. Port 8501 already in use

**Solution**: Run on a different port:
```bash
streamlit run app.py --server.port 8502
```

#### 4. Slow data fetching

**Issue**: yfinance may be slow or timeout

**Solution**: 
- Check your internet connection
- Try again after a few minutes
- The app uses dummy data as fallback if API fails

#### 5. PDF generation error

**Solution**: Make sure fpdf is installed:
```bash
pip install fpdf
```

## Platform-Specific Notes

### Windows

- Use Command Prompt or PowerShell
- If you get SSL certificate errors, update certifi:
  ```cmd
  pip install --upgrade certifi
  ```

### macOS

- You may need to install Xcode Command Line Tools:
  ```bash
  xcode-select --install
  ```

### Linux

- Install additional dependencies if needed:
  ```bash
  sudo apt-get install python3-dev
  ```

## Performance Optimization

### For Faster Loading:

1. **Clear Streamlit Cache**:
   - Delete `.streamlit` folder in your home directory
   - Or use: `streamlit cache clear`

2. **Reduce Data Period**:
   - In the sidebar, select shorter timeframes (e.g., '3mo' instead of '1y')

3. **Disable Unused Features**:
   - Comment out heavy visualizations if not needed

## Updating the Application

```bash
# Pull latest changes (if using git)
git pull

# Update dependencies
pip install -r requirements.txt --upgrade

# Clear cache
streamlit cache clear
```

## Uninstallation

```bash
# Deactivate virtual environment
deactivate

# Remove project folder
cd ..
rm -rf nyse-analyzer  # Linux/macOS
# or
rmdir /s nyse-analyzer  # Windows
```

## Need Help?

If you encounter any issues:

1. Check the error message carefully
2. Verify all dependencies are installed correctly
3. Make sure you're using Python 3.8+
4. Try creating a fresh virtual environment

For technical support, contact: aryhharyanto@proton.me

---

**Happy Trading Analysis!** 📊🚀
