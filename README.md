# 🤖 Multi-Agent Financial Analysis System

A sophisticated, entirely local and free financial analysis system using LangGraph, LangChain, and Ollama for multi-agent orchestration of market research, technical analysis, and portfolio recommendations.

## 🎯 Features

### Multi-Agent Architecture
- **Supervisor Agent**: Orchestrates workflow and identifies assets to analyze
- **Market Analyst Agent**: Fetches OHLCV data and calculates technical indicators
- **Macro Reporter Agent**: Gathers news and macro-economic context
- **Financial Advisor Agent**: Synthesizes data into actionable portfolio strategies

### Technical Analysis
- ✅ RSI (Relative Strength Index)
- ✅ MACD (Moving Average Convergence Divergence)
- ✅ 50-day and 200-day Moving Averages
- ✅ Golden Cross/Death Cross detection
- ✅ Volatility analysis
- ✅ Volume analysis
- ✅ Buy/Sell/Hold signal generation

### Portfolio Strategies
The system generates THREE distinct investment strategies:

1. **Aggressive Growth** 🚀
   - 80%+ allocation to high-growth stocks and crypto
   - Focus on momentum and volatility
   - Target: 20-30% annual returns
   - High risk tolerance

2. **Average Growth** 📈
   - 60-70% blue-chip stocks
   - 20-30% established crypto (BTC, ETH)
   - 10% forex hedging
   - Target: 10-15% annual returns
   - Moderate risk tolerance

3. **Conservative** 🛡️
   - 60% dividend stocks (SCHD, utilities)
   - 30% stable forex pairs
   - 10% BTC or stablecoins only
   - Target: 5-8% annual returns + income
   - Low risk tolerance

### Data Sources (100% Free & Community)
- **Market Data**: yfinance (stocks, crypto, forex)
- **News & Sentiment**: DuckDuckGo Search
- **LLM**: Ollama (local llama3.1:8b)

## 📋 Prerequisites

### 1. Install Ollama
```bash
# macOS/Linux
curl -fsSL https://ollama.com/install.sh | sh

# Windows: Download from https://ollama.com/download
```

### 2. Pull the LLM Model
```bash
ollama pull llama3.1:8b
```

### 3. Verify Ollama is Running
```bash
ollama serve
# Should be available at http://localhost:11434
```

## 🚀 Installation

### Step 1: Clone or Download
```bash
# If you have the files, navigate to the directory
cd /path/to/financial_analysis_system
```

### Step 2: Create Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate it
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

## 💻 Usage

### Basic Usage
```python
from financial_analysis_system import run_analysis

# Run analysis
result = run_analysis("I want to invest $10,000 with moderate risk. Show me strategies for stocks, crypto, and forex.")
```

### Advanced Usage
```python
from financial_analysis_system import create_financial_analysis_graph

# Create custom workflow
graph = create_financial_analysis_graph()

# Define custom state
initial_state = {
    'messages': [],
    'user_query': "Analyze Bitcoin and Ethereum for aggressive growth",
    'assets': {},
    'news_summaries': {},
    'technical_signals': {},
    'macro_context': '',
    'portfolio_strategies': {},
    'next_agent': 'supervisor',
    'final_report': ''
}

# Execute
final_state = graph.invoke(initial_state)
print(final_state['final_report'])
```

### Example Queries

**Conservative Investor**
```python
run_analysis("Create a conservative portfolio focused on dividend income and capital preservation.")
```

**Aggressive Growth**
```python
run_analysis("I'm 25 years old with high risk tolerance. Show me aggressive crypto and growth stock opportunities.")
```

**Balanced Approach**
```python
run_analysis("I want to invest $50,000 balanced between stocks, crypto, and forex with moderate risk.")
```

**Specific Assets**
```python
run_analysis("Analyze AAPL, MSFT, BTC-USD, and ETH-USD with technical indicators and provide buy/sell signals.")
```

## 🏗️ System Architecture

```
┌─────────────────┐
│   User Query    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Supervisor    │──► Identifies assets & strategy type
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Market Analyst  │──► Fetches OHLCV + Technical Indicators
└────────┬────────┘     (RSI, MACD, MAs, Volatility)
         │
         ▼
┌─────────────────┐
│ Macro Reporter  │──► Searches news & macro context
└────────┬────────┘     (Interest rates, regulations, sentiment)
         │
         ▼
┌─────────────────┐
│Financial Advisor│──► Generates 3 portfolio strategies
└────────┬────────┘     (Aggressive, Average, Conservative)
         │
         ▼
┌─────────────────┐
│  Final Report   │
└─────────────────┘
```

## 📊 Technical Indicators Explained

### RSI (Relative Strength Index)
- **Range**: 0-100
- **Oversold**: < 30 (potential buy signal)
- **Overbought**: > 70 (potential sell signal)
- **Neutral**: 30-70

### MACD (Moving Average Convergence Divergence)
- **Signal**: Crossover of MACD line and Signal line
- **Bullish**: MACD crosses above Signal (histogram > 0)
- **Bearish**: MACD crosses below Signal (histogram < 0)

### Moving Averages
- **MA50**: 50-day moving average (short-term trend)
- **MA200**: 200-day moving average (long-term trend)
- **Golden Cross**: MA50 crosses above MA200 (bullish)
- **Death Cross**: MA50 crosses below MA200 (bearish)

## 🔧 Customization

### Adding New Assets
```python
# In supervisor agent, modify default assets
config = {
    "assets_to_analyze": [
        "SPY",      # S&P 500 ETF
        "QQQ",      # NASDAQ ETF
        "SCHD",     # Dividend ETF
        "BTC-USD",  # Bitcoin
        "ETH-USD",  # Ethereum
        "SOL-USD",  # Solana
        "EURUSD=X", # EUR/USD Forex
        "GBPUSD=X"  # GBP/USD Forex
    ],
    "investment_profile": "balanced",
    "analysis_focus": ["technical", "news", "macro"]
}
```

### Adjusting Technical Indicators
```python
# In TechnicalAnalyzer class
rsi = analyzer.calculate_rsi(close_prices, period=21)  # Change RSI period
```

### Modifying Search Topics
```python
# In MacroReporterAgent
topics = [
    "Federal Reserve interest rates 2025",
    "cryptocurrency regulation news",
    "AI stock market trends",  # Add new topic
    "renewable energy investment outlook"
]
```

## 🐛 Troubleshooting

### Issue: "Connection refused to localhost:11434"
**Solution**: Ensure Ollama is running
```bash
ollama serve
```

### Issue: "No data available for symbol"
**Solution**: Verify ticker symbol format
- Stocks: `AAPL`, `MSFT`, `SPY`
- Crypto: `BTC-USD`, `ETH-USD` (must include `-USD`)
- Forex: `EURUSD=X`, `GBPUSD=X` (must include `=X`)

### Issue: DuckDuckGo search failing
**Solution**: The search might be rate-limited. Add delays:
```python
import time
time.sleep(2)  # Add between searches
```

### Issue: LLM responses are slow
**Solution**: 
- Use smaller model: `ollama pull llama3.1:7b`
- Reduce temperature for faster inference
- Consider using `llama3.2:3b` for faster (but less accurate) results

## 📈 Sample Output

```
================================================================================
🚀 MULTI-AGENT FINANCIAL ANALYSIS SYSTEM
================================================================================
Query: I want to invest $10,000 with moderate risk...
================================================================================
📊 Supervisor: Analyzing 6 assets
📈 Market Analyst: Fetching market data...
  - Analyzing SPY
  - Analyzing QQQ
  - Analyzing BTC-USD
  - Analyzing ETH-USD
  - Analyzing SCHD
  - Analyzing EURUSD=X
✅ Market Analyst: Analysis complete
🌍 Macro Reporter: Gathering market news...
  - Searching: Federal Reserve interest rates 2025
  - Searching: cryptocurrency regulation news
✅ Macro Reporter: News gathered
💼 Financial Advisor: Creating portfolio strategies...
✅ Financial Advisor: Report complete

================================================================================
📊 FINAL REPORT
================================================================================
[Detailed portfolio strategies with specific allocations, entry points, and risk assessments]
================================================================================
```

## 🔐 Privacy & Security

- ✅ **100% Local**: All LLM processing happens on your machine
- ✅ **No API Keys**: No external AI service dependencies
- ✅ **Free Data**: Uses only community/free data sources
- ✅ **No Telemetry**: No data sent to external servers

## 📝 License

This project is provided as-is for educational and research purposes.

## ⚠️ Disclaimer

**This system is for educational and research purposes only. It does NOT constitute financial advice.**

- Always conduct your own research
- Consult with licensed financial advisors
- Past performance does not guarantee future results
- Crypto and stock markets carry significant risk
- Never invest more than you can afford to lose

## 🤝 Contributing

Suggestions for improvements:
- Add more technical indicators (Bollinger Bands, Fibonacci retracements)
- Implement backtesting functionality
- Add portfolio correlation analysis
- Integrate additional news sources
- Add sentiment analysis from social media
- Create a web dashboard interface

## 📚 Resources

- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [Ollama Documentation](https://ollama.com/docs)
- [yfinance Documentation](https://pypi.org/project/yfinance/)
- [Technical Analysis Primer](https://www.investopedia.com/technical-analysis-4689657)

---

**Built with ❤️ using open-source tools and community resources**
