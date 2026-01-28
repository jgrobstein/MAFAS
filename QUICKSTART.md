# Quick Reference Guide - Multi-Agent Financial Analysis System

## 🚀 Quick Start Commands

### Setup and Installation
```bash
# Make setup script executable
chmod +x setup.sh

# Run setup (installs everything)
./setup.sh

# Activate virtual environment
source venv/bin/activate
```

### Running Tests
```bash
# Run full test suite
python test_suite.py

# Quick test to verify Ollama is running
curl http://localhost:11434/api/tags
```

### Running Analyses
```bash
# Interactive examples menu
python example_usage.py

# Run specific example
python example_usage.py 1  # Moderate risk
python example_usage.py 2  # Aggressive growth
python example_usage.py 3  # Conservative income

# Run custom analysis
python financial_analysis_system.py
```

---

## 📊 Asset Symbol Format Reference

### Stocks (Standard Yahoo Finance Format)
```
SPY       # S&P 500 ETF
QQQ       # NASDAQ 100 ETF
AAPL      # Apple Inc.
MSFT      # Microsoft
SCHD      # Dividend Appreciation ETF
VOO       # Vanguard S&P 500
```

### Cryptocurrencies (Must include -USD suffix)
```
BTC-USD   # Bitcoin
ETH-USD   # Ethereum
SOL-USD   # Solana
BNB-USD   # Binance Coin
ADA-USD   # Cardano
```

### Forex (Must include =X suffix)
```
EURUSD=X  # Euro / US Dollar
GBPUSD=X  # British Pound / US Dollar
USDJPY=X  # US Dollar / Japanese Yen
AUDUSD=X  # Australian Dollar / US Dollar
```

---

## 🔧 Common Configuration Changes

### Change LLM Model
Edit `config.py`:
```python
OLLAMA_MODEL = "llama3.1:7b"  # Faster
# or
OLLAMA_MODEL = "llama3.2:3b"  # Much faster for testing
```

### Adjust Technical Indicator Periods
Edit `config.py`:
```python
RSI_PERIOD = 21  # Default: 14
MA_SHORT = 20    # Default: 50
MA_LONG = 100    # Default: 200
```

### Change Data Period
Edit `config.py`:
```python
MARKET_DATA_PERIOD = "6mo"  # Options: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y
```

### Add Custom Assets
Edit `config.py`:
```python
DEFAULT_STOCKS = [
    "SPY", "QQQ", "YOUR_STOCK_HERE"
]

DEFAULT_CRYPTO = [
    "BTC-USD", "ETH-USD", "YOUR_CRYPTO-USD"
]
```

---

## 🐛 Troubleshooting Quick Fixes

### Problem: "Connection refused to localhost:11434"
```bash
# Start Ollama
ollama serve

# In new terminal, verify it's running
curl http://localhost:11434/api/tags
```

### Problem: "Model llama3.1:8b not found"
```bash
# Download the model
ollama pull llama3.1:8b

# Verify it's installed
ollama list
```

### Problem: "No data available for symbol"
- **Stock**: Use standard ticker (e.g., `AAPL`, not `APPLE`)
- **Crypto**: Must include `-USD` suffix (e.g., `BTC-USD`)
- **Forex**: Must include `=X` suffix (e.g., `EURUSD=X`)

### Problem: "ModuleNotFoundError"
```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Problem: DuckDuckGo rate limiting
Edit `config.py`:
```python
SEARCH_DELAY = 5  # Increase from 2 to 5 seconds
```

### Problem: Analysis too slow
```python
# Use faster model
OLLAMA_MODEL = "llama3.1:7b"

# Or reduce assets
python example_usage.py 4  # Analyzes fewer specific assets
```

---

## 💡 Usage Tips

### For Quick Market Check
```python
from financial_analysis_system import MarketDataFetcher

fetcher = MarketDataFetcher()
spy_data = fetcher.fetch_asset_data("SPY")
print(f"SPY: ${spy_data['current_price']:.2f}, RSI: {spy_data['rsi']:.2f}")
```

### For Specific Assets Only
```python
from financial_analysis_system import run_analysis

result = run_analysis("Analyze only AAPL, MSFT, and BTC-USD with technical signals")
```

### For Testing Without Network
```python
# Disable search temporarily
from financial_analysis_system import create_financial_analysis_graph
# Comment out or skip the macro_reporter node
```

---

## 📋 Technical Signal Interpretation

### RSI (Relative Strength Index)
- **< 30**: Oversold → Potential BUY signal
- **30-70**: Neutral range
- **> 70**: Overbought → Potential SELL signal

### MACD Histogram
- **Positive**: Bullish momentum
- **Negative**: Bearish momentum
- **Crossing zero**: Signal line crossover

### Moving Averages
- **Price > MA50 & MA200**: Strong uptrend
- **MA50 > MA200**: Golden Cross (bullish)
- **MA50 < MA200**: Death Cross (bearish)

### Signal Summary
- **STRONG BUY**: Score ≥ 3 (very bullish)
- **BUY**: Score ≥ 1 (bullish)
- **HOLD**: Score between -1 and 1 (neutral)
- **SELL**: Score ≤ -1 (bearish)
- **STRONG SELL**: Score ≤ -3 (very bearish)

---

## 📁 File Structure

```
financial_analysis_system/
├── financial_analysis_system.py  # Main system
├── example_usage.py              # Example scenarios
├── config.py                     # Configuration settings
├── test_suite.py                 # Testing suite
├── setup.sh                      # Setup script
├── requirements.txt              # Dependencies
├── README.md                     # Full documentation
├── QUICKSTART.md                 # This file
├── venv/                         # Virtual environment
└── outputs/                      # Analysis results
    ├── *.json                    # JSON results
    └── *.txt                     # Text reports
```

---

## 🔗 Important Links

- **Ollama**: https://ollama.com
- **Ollama Models**: https://ollama.com/library
- **yfinance Docs**: https://pypi.org/project/yfinance/
- **LangChain**: https://python.langchain.com/
- **LangGraph**: https://langchain-ai.github.io/langgraph/

---

## 💬 Example Queries

### Conservative Investor
```
"Create a conservative portfolio focused on dividend income and capital 
preservation. I'm 5 years from retirement."
```

### Growth Investor
```
"I'm 25 with high risk tolerance. Show me aggressive growth opportunities 
in tech stocks and crypto."
```

### Balanced Investor
```
"I have $50,000 to invest balanced between stocks, crypto, and forex 
with moderate risk."
```

### Technical Analysis
```
"Analyze AAPL, MSFT, BTC-USD, and ETH-USD. Provide technical signals 
and entry points."
```

### Market Timing
```
"Analyze current market conditions. Is now a good time to invest or 
should I wait?"
```

---

## 🎯 Best Practices

1. **Start with tests**: Always run `python test_suite.py` first
2. **Check Ollama**: Verify `ollama serve` is running
3. **Use examples**: Start with `python example_usage.py` to understand output
4. **Customize config**: Edit `config.py` for your needs
5. **Save results**: Results auto-save to `/outputs` directory
6. **Monitor resources**: Ollama uses significant CPU/RAM
7. **Rate limiting**: Add delays if DuckDuckGo blocks searches
8. **Verify symbols**: Always check ticker format before running

---

## 📈 Performance Optimization

### For Faster Results
```python
# In config.py
OLLAMA_MODEL = "llama3.1:7b"         # Smaller model
MARKET_DATA_PERIOD = "3mo"           # Less historical data
MAX_SEARCH_RESULTS = 3               # Fewer search results
```

### For Better Accuracy
```python
# In config.py
OLLAMA_MODEL = "llama3.1:8b"         # Larger model
LLM_TEMPERATURE = 0.1                # More deterministic
MARKET_DATA_PERIOD = "1y"            # More historical data
```

---

## 🆘 Getting Help

1. **Check test suite**: `python test_suite.py`
2. **Review logs**: Check console output for errors
3. **Verify Ollama**: `ollama list` and `ollama serve`
4. **Check symbols**: Ensure correct format (BTC-USD, EURUSD=X)
5. **Read README**: Full documentation in `README.md`

---

**Last Updated**: January 2026
**System Version**: 1.0
