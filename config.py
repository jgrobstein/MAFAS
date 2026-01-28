# Configuration file for Multi-Agent Financial Analysis System
from pathlib import Path


# ============================================================================
# LLM CONFIGURATION
# ============================================================================

# Ollama settings
OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_MODEL = "llama3.2:latest"
LLM_TEMPERATURE = 0.1  # Lower = more deterministic, Higher = more creative

# Alternative models (uncomment to use)
# OLLAMA_MODEL = "llama3.1:7b"  # Faster, slightly less accurate
# OLLAMA_MODEL = "llama3.2:3b"  # Much faster, good for testing
# OLLAMA_MODEL = "mistral:7b"   # Alternative model


# ============================================================================
# DATA SOURCE CONFIGURATION
# ============================================================================

# yfinance settings
MARKET_DATA_PERIOD = "1y"  # Options: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max
MARKET_DATA_INTERVAL = "1d"  # Options: 1m, 2m, 5m, 15m, 30m, 60m, 90m, 1h, 1d, 5d, 1wk, 1mo, 3mo

# Technical indicator periods
RSI_PERIOD = 14
MACD_FAST = 12
MACD_SLOW = 26
MACD_SIGNAL = 9
MA_SHORT = 50
MA_LONG = 200


# ============================================================================
# DEFAULT ASSET LISTS
# ============================================================================

# Stocks
DEFAULT_STOCKS = [
    "SPY",      # S&P 500 ETF
    "QQQ",      # NASDAQ 100 ETF
    "SCHD",     # Dividend Appreciation ETF
    "VOO",      # Vanguard S&P 500 ETF
    "VTI",      # Total Stock Market ETF
]

GROWTH_STOCKS = [
    "AAPL",     # Apple
    "MSFT",     # Microsoft
    "NVDA",     # NVIDIA
    "GOOGL",    # Google
    "AMZN",     # Amazon
    "TSLA",     # Tesla
    "META",     # Meta
]

DIVIDEND_STOCKS = [
    "SCHD",     # Schwab Dividend ETF
    "VYM",      # Vanguard High Dividend
    "JEPI",     # JPMorgan Equity Premium Income
    "JEPQ",     # JPMorgan NASDAQ Equity Premium Income
    "O",        # Realty Income
    "KO",       # Coca-Cola
    "JNJ",      # Johnson & Johnson
]

# Cryptocurrencies (must include -USD suffix)
DEFAULT_CRYPTO = [
    "BTC-USD",  # Bitcoin
    "ETH-USD",  # Ethereum
]

CRYPTO_EXTENDED = [
    "BTC-USD",  # Bitcoin
    "ETH-USD",  # Ethereum
    "SOL-USD",  # Solana
    "BNB-USD",  # Binance Coin
    "ADA-USD",  # Cardano
    "AVAX-USD", # Avalanche
]

# Forex (must include =X suffix)
DEFAULT_FOREX = [
    "EURUSD=X", # EUR/USD
    "GBPUSD=X", # GBP/USD
]

FOREX_EXTENDED = [
    "EURUSD=X", # EUR/USD
    "GBPUSD=X", # GBP/USD
    "USDJPY=X", # USD/JPY
    "AUDUSD=X", # AUD/USD
    "USDCAD=X", # USD/CAD
]


# ============================================================================
# SEARCH CONFIGURATION
# ============================================================================

# DuckDuckGo search topics
MACRO_NEWS_TOPICS = [
    "Federal Reserve interest rates {current_year}",
    "cryptocurrency regulation news",
    "stock market outlook {current_year}",
    "economic indicators inflation",
    "geopolitical risks market impact"
]

# Maximum search results to process
MAX_SEARCH_RESULTS = 5

# Search delay to avoid rate limiting (seconds)
SEARCH_DELAY = 2


# ============================================================================
# SIGNAL GENERATION THRESHOLDS
# ============================================================================

# RSI thresholds
RSI_OVERSOLD = 30
RSI_OVERBOUGHT = 70

# Signal scoring thresholds
STRONG_BUY_THRESHOLD = 3
BUY_THRESHOLD = 1
STRONG_SELL_THRESHOLD = -3
SELL_THRESHOLD = -1


# ============================================================================
# PORTFOLIO STRATEGY PARAMETERS
# ============================================================================

# Aggressive Strategy
AGGRESSIVE_EQUITY_ALLOCATION = 0.80  # 80% stocks/crypto
AGGRESSIVE_CRYPTO_ALLOCATION = 0.30  # 30% of portfolio in crypto
AGGRESSIVE_TARGET_RETURN = 0.25      # 25% annual target
AGGRESSIVE_MAX_VOLATILITY = 0.40     # 40% acceptable volatility

# Average/Balanced Strategy
BALANCED_EQUITY_ALLOCATION = 0.70    # 70% stocks
BALANCED_CRYPTO_ALLOCATION = 0.20    # 20% crypto
BALANCED_FOREX_ALLOCATION = 0.10     # 10% forex/cash
BALANCED_TARGET_RETURN = 0.12        # 12% annual target
BALANCED_MAX_VOLATILITY = 0.20       # 20% acceptable volatility

# Conservative Strategy
CONSERVATIVE_EQUITY_ALLOCATION = 0.60  # 60% dividend stocks
CONSERVATIVE_CRYPTO_ALLOCATION = 0.10  # 10% crypto (BTC only)
CONSERVATIVE_FOREX_ALLOCATION = 0.30   # 30% stable forex/bonds
CONSERVATIVE_TARGET_RETURN = 0.07      # 7% annual target
CONSERVATIVE_MAX_VOLATILITY = 0.10     # 10% acceptable volatility


# ============================================================================
# OUTPUT CONFIGURATION
# ============================================================================

# Output directory
home_dir = Path.home()
OUTPUT_DIR = home_dir / "reports"

# Save detailed results
SAVE_DETAILED_RESULTS = True

# Include historical data in output
INCLUDE_HISTORICAL_DATA = False  # Set to True for full data export

# Report format
REPORT_FORMAT = "markdown"  # Options: markdown, json, html


# ============================================================================
# AGENT BEHAVIOR
# ============================================================================

# Verbose logging
VERBOSE = True

# Maximum retries for failed API calls
MAX_RETRIES = 3

# Timeout for each agent (seconds)
AGENT_TIMEOUT = 300  # 5 minutes

# Enable caching for repeated queries
ENABLE_CACHING = False


# ============================================================================
# ADVANCED SETTINGS
# ============================================================================

# Custom system prompts (optional)
SUPERVISOR_CUSTOM_PROMPT = None
MARKET_ANALYST_CUSTOM_PROMPT = None
MACRO_REPORTER_CUSTOM_PROMPT = None
FINANCIAL_ADVISOR_CUSTOM_PROMPT = None

# Enable experimental features
ENABLE_BACKTESTING = False
ENABLE_SENTIMENT_ANALYSIS = False
ENABLE_SOCIAL_MEDIA_SEARCH = False


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def get_current_year():
    """Get current year for dynamic search queries"""
    from datetime import datetime
    return datetime.now().year


def get_search_topics():
    """Get search topics with current year filled in"""
    year = get_current_year()
    return [topic.format(current_year=year) for topic in MACRO_NEWS_TOPICS]


def get_default_assets(profile="balanced"):
    """Get default asset list based on investment profile"""
    if profile == "aggressive":
        return {
            "stocks": GROWTH_STOCKS[:5],
            "crypto": CRYPTO_EXTENDED[:4],
            "forex": []
        }
    elif profile == "conservative":
        return {
            "stocks": DIVIDEND_STOCKS[:5],
            "crypto": ["BTC-USD"],
            "forex": DEFAULT_FOREX
        }
    else:  # balanced
        return {
            "stocks": DEFAULT_STOCKS + GROWTH_STOCKS[:2],
            "crypto": DEFAULT_CRYPTO,
            "forex": DEFAULT_FOREX
        }


def validate_ticker_symbol(symbol):
    """Validate ticker symbol format"""
    symbol = symbol.upper().strip()

    # Crypto should have -USD suffix
    if symbol in ["BTC", "ETH", "SOL", "BNB", "ADA", "AVAX"]:
        symbol = f"{symbol}-USD"

    # Forex should have =X suffix
    if symbol in ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD"]:
        symbol = f"{symbol}=X"

    return symbol
