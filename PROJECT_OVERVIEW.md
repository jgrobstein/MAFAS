# Multi-Agent Financial Analysis System - Project Overview

## 🎯 Project Summary

A sophisticated, **100% local and free** financial analysis system that uses:
- **LangGraph** for multi-agent orchestration
- **LangChain** for LLM integration
- **Ollama** (llama3.1:8b) for local AI processing
- **yfinance** for market data (stocks, crypto, forex)
- **DuckDuckGo** for news and sentiment analysis

The system employs four specialized AI agents working in sequence:
1. **Supervisor** - Orchestrates workflow and identifies assets
2. **Market Analyst** - Fetches data and calculates technical indicators
3. **Macro Reporter** - Gathers news and economic context
4. **Financial Advisor** - Synthesizes everything into actionable strategies

## 📦 Complete File List

### Core System Files
1. **financial_analysis_system.py** (19KB)
   - Main implementation with all agents
   - Technical analysis utilities (RSI, MACD, MAs)
   - LangGraph workflow orchestration
   - Complete multi-agent system

2. **config.py** (7.4KB)
   - All configurable settings
   - Default asset lists (stocks, crypto, forex)
   - Technical indicator parameters
   - Portfolio strategy thresholds
   - Helper functions

3. **requirements.txt** (455 bytes)
   - All Python dependencies
   - Exact versions for reproducibility

### Usage & Examples
4. **example_usage.py** (11KB)
   - 9 pre-built example scenarios
   - Interactive menu system
   - Save results functionality
   - Custom query examples

5. **test_suite.py** (13KB)
   - 10 comprehensive tests
   - Validates all components
   - Detailed error reporting
   - System health check

### Documentation
6. **README.md** (10KB)
   - Complete system documentation
   - Architecture diagrams
   - Customization guide
   - Troubleshooting section
   - Example outputs

7. **QUICKSTART.md** (7.4KB)
   - Quick reference guide
   - Common commands
   - Troubleshooting quick fixes
   - Configuration tips
   - Best practices

### Setup
8. **setup.sh** (3.8KB)
   - Automated setup script
   - Checks all dependencies
   - Creates virtual environment
   - Installs packages
   - Verifies installation

## 🚀 Getting Started (5 Minutes)

### Step 1: Prerequisites
```bash
# Install Ollama (if not already installed)
curl -fsSL https://ollama.com/install.sh | sh

# Pull the model
ollama pull llama3.1:8b

# Start Ollama
ollama serve
```

### Step 2: Setup
```bash
# Extract all files to a directory
cd /path/to/financial_analysis_system

# Make setup script executable and run it
chmod +x setup.sh
./setup.sh
```

### Step 3: Run Tests
```bash
# Activate virtual environment
source venv/bin/activate

# Run test suite
python test_suite.py
```

### Step 4: Start Analyzing
```bash
# Interactive examples
python example_usage.py

# Or run custom analysis
python financial_analysis_system.py
```

## 🎨 Key Features

### Multi-Agent Architecture
- **Modular Design**: Each agent has specific responsibilities
- **Sequential Processing**: Data flows through agents in order
- **State Management**: Shared state via TypedDict
- **Error Handling**: Graceful degradation if data unavailable

### Technical Analysis Suite
- ✅ **RSI** (Relative Strength Index) - Momentum indicator
- ✅ **MACD** (Moving Average Convergence Divergence) - Trend indicator
- ✅ **Moving Averages** (50/200 day) - Trend identification
- ✅ **Golden/Death Cross** Detection
- ✅ **Volatility** Analysis (Annualized)
- ✅ **Volume** Analysis
- ✅ **Buy/Sell/Hold** Signal Generation

### Three Portfolio Strategies

#### 1. Aggressive Growth 🚀
- **Allocation**: 80%+ high-growth assets
- **Assets**: Tech stocks, major crypto, growth ETFs
- **Target Return**: 20-30% annually
- **Risk**: High volatility (30-40%)
- **Best For**: Young investors, 10+ year timeline

#### 2. Average/Balanced 📈
- **Allocation**: 60-70% stocks, 20-30% crypto, 10% forex
- **Assets**: Blue-chip stocks, BTC/ETH, stable forex
- **Target Return**: 10-15% annually
- **Risk**: Moderate volatility (15-25%)
- **Best For**: Mid-career investors, 5-10 year timeline

#### 3. Conservative 🛡️
- **Allocation**: 60% dividend stocks, 30% forex, 10% crypto
- **Assets**: Dividend ETFs, stable forex, BTC only
- **Target Return**: 5-8% annually + income
- **Risk**: Low volatility (8-12%)
- **Best For**: Near-retirement, capital preservation

## 📊 System Architecture

```
User Query
    ↓
┌─────────────────┐
│   Supervisor    │ ← Parses query, identifies assets
└────────┬────────┘
         ↓
┌─────────────────┐
│ Market Analyst  │ ← Fetches OHLCV + Technical Indicators
└────────┬────────┘   (RSI, MACD, MAs, Volatility)
         ↓
┌─────────────────┐
│ Macro Reporter  │ ← DuckDuckGo search for news
└────────┬────────┘   (Interest rates, regulations, sentiment)
         ↓
┌─────────────────┐
│Financial Advisor│ ← Generates 3 portfolio strategies
└────────┬────────┘   (Aggressive, Average, Conservative)
         ↓
    Final Report
```

## 🔧 Customization Examples

### Change Assets
Edit `config.py`:
```python
DEFAULT_STOCKS = ["SPY", "QQQ", "YOUR_STOCKS"]
DEFAULT_CRYPTO = ["BTC-USD", "ETH-USD", "SOL-USD"]
DEFAULT_FOREX = ["EURUSD=X", "GBPUSD=X"]
```

### Adjust Risk Profiles
Edit `config.py`:
```python
AGGRESSIVE_EQUITY_ALLOCATION = 0.90  # 90% instead of 80%
CONSERVATIVE_CRYPTO_ALLOCATION = 0.05  # 5% instead of 10%
```

### Change LLM Model
Edit `config.py`:
```python
OLLAMA_MODEL = "llama3.1:7b"  # Faster
# or
OLLAMA_MODEL = "mistral:7b"   # Alternative model
```

## 🎯 Example Use Cases

### 1. Quick Market Check
```bash
python example_usage.py 8
# Analyzes current market conditions across stocks, crypto, forex
```

### 2. Portfolio Strategy Comparison
```bash
python example_usage.py 9
# Generates all three strategies side-by-side with exact allocations
```

### 3. Specific Asset Analysis
```bash
python example_usage.py 4
# Technical analysis of AAPL, MSFT, BTC-USD, ETH-USD
```

### 4. Custom Query
```python
from financial_analysis_system import run_analysis

result = run_analysis("""
I'm 30 years old with $25,000 to invest. 
I want aggressive growth focused on tech and crypto.
Timeline: 10+ years. Show me specific entry points.
""")
```

## 📈 Expected Output

Each analysis provides:
1. **Asset-by-Asset Breakdown**
   - Current price and price changes
   - Technical indicators (RSI, MACD, MAs)
   - Buy/Sell/Hold signal
   - Volatility metrics

2. **Macro Economic Context**
   - Federal Reserve policy
   - Crypto regulations
   - Market sentiment
   - Economic indicators

3. **Three Portfolio Strategies**
   - Exact percentage allocations
   - Specific ticker recommendations
   - Entry price suggestions
   - Risk assessments
   - Expected returns
   - Rebalancing schedules

## 🛡️ Privacy & Security

- ✅ **100% Local**: All AI processing on your machine
- ✅ **No API Keys**: No external AI services
- ✅ **Free Data**: Community data sources only
- ✅ **No Telemetry**: Nothing sent to external servers
- ✅ **Open Source**: Full code transparency

## ⚠️ Important Disclaimers

**This system is for educational purposes only. NOT financial advice.**

- Always do your own research
- Consult licensed financial advisors
- Past performance ≠ future results
- Markets carry significant risk
- Never invest more than you can afford to lose

## 🧪 Testing & Validation

The test suite validates:
1. All Python imports
2. Ollama connection and model availability
3. LLM inference capability
4. yfinance data fetching (stocks, crypto, forex)
5. Technical indicator calculations
6. DuckDuckGo search functionality
7. MarketDataFetcher class
8. State structure validity
9. Basic workflow execution
10. Configuration file

Run anytime with: `python test_suite.py`

## 📝 Technical Requirements

### Minimum Requirements
- **OS**: Linux, macOS, or Windows
- **Python**: 3.9+
- **RAM**: 8GB (16GB recommended)
- **Storage**: 10GB for Ollama model
- **Internet**: Required for market data and news

### Recommended Setup
- **RAM**: 16GB+
- **CPU**: 4+ cores
- **SSD**: For faster model loading
- **GPU**: Optional (Ollama can use GPU if available)

## 🔗 Resources & Documentation

- **Full README**: See `README.md` for complete documentation
- **Quick Start**: See `QUICKSTART.md` for command reference
- **Examples**: See `example_usage.py` for 9 scenarios
- **Config**: See `config.py` for all settings
- **Tests**: See `test_suite.py` for validation

## 📊 Performance Benchmarks

Typical analysis times (depends on hardware):
- **Quick Analysis** (3-5 assets): 2-3 minutes
- **Standard Analysis** (6-8 assets): 4-6 minutes
- **Comprehensive Analysis** (10+ assets): 8-12 minutes

Using faster models (llama3.1:7b or llama3.2:3b) can reduce time by 30-50%.

## 🎓 Learning Opportunities

This project demonstrates:
- Multi-agent AI systems with LangGraph
- State management in agent workflows
- Local LLM deployment with Ollama
- Financial data analysis with yfinance
- Web scraping and search integration
- Technical analysis implementation
- Report generation with AI
- Production-ready error handling
- Comprehensive testing strategies

## 🚀 Future Enhancements

Potential additions:
- Backtesting functionality
- Portfolio correlation analysis
- Social media sentiment analysis
- Additional technical indicators (Bollinger Bands, Fibonacci)
- Web dashboard interface
- Real-time price alerts
- Multiple LLM support
- Historical performance tracking

## 🤝 Contributing

This is a complete, working system ready for:
- Personal use and experimentation
- Educational purposes
- Extension and customization
- Integration into larger projects

Feel free to:
- Modify for your needs
- Add new agents or features
- Experiment with different LLMs
- Integrate additional data sources

## 📜 License

Provided as-is for educational and research purposes.

---

**Built with ❤️ using 100% open-source and free tools**

**Project Version**: 1.0
**Last Updated**: January 28, 2026
**Model Used**: llama3.1:8b (via Ollama)
**Framework**: LangGraph + LangChain

---

## Quick Command Reference

```bash
# Setup
./setup.sh

# Activate environment
source venv/bin/activate

# Run tests
python test_suite.py

# Interactive examples
python example_usage.py

# Run specific example
python example_usage.py 1

# Check Ollama
curl http://localhost:11434/api/tags

# Start Ollama if needed
ollama serve
```

---

**For full documentation, see README.md**
**For quick reference, see QUICKSTART.md**
**For examples, run example_usage.py**
