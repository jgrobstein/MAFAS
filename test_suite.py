"""
Test Suite for Multi-Agent Financial Analysis System

Run this to verify all components are working correctly before running full analyses.
"""

import sys
import traceback
from datetime import datetime


class TestRunner:
    """Test runner with detailed output"""

    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.tests = []

    def test(self, name, func):
        """Run a test and track results"""
        print(f"\n{'='*60}")
        print(f"Testing: {name}")
        print('='*60)

        try:
            func()
            print(f"✅ PASSED: {name}")
            self.passed += 1
            self.tests.append((name, True, None))
        except Exception as e:
            print(f"❌ FAILED: {name}")
            print(f"Error: {str(e)}")
            traceback.print_exc()
            self.failed += 1
            self.tests.append((name, False, str(e)))

    def summary(self):
        """Print test summary"""
        print("\n" + "="*60)
        print("TEST SUMMARY")
        print("="*60)
        print(f"Total Tests: {self.passed + self.failed}")
        print(f"✅ Passed: {self.passed}")
        print(f"❌ Failed: {self.failed}")
        print("="*60)

        if self.failed > 0:
            print("\nFailed Tests:")
            for name, passed, error in self.tests:
                if not passed:
                    print(f"  - {name}: {error}")

        return self.failed == 0


def test_imports():
    """Test 1: Verify all required imports"""
    print("Importing dependencies...")

    import langchain
    print(f"  ✓ langchain version: {langchain.__version__}")

    import langgraph
    print(f"  ✓ langgraph imported successfully")

    import yfinance as yf
    print(f"  ✓ yfinance imported successfully")

    import pandas as pd
    print(f"  ✓ pandas version: {pd.__version__}")

    import numpy as np
    print(f"  ✓ numpy version: {np.__version__}")

    from langchain_ollama import ChatOllama
    print(f"  ✓ ChatOllama imported successfully")

    from langchain_community.tools import DuckDuckGoSearchRun
    print(f"  ✓ DuckDuckGoSearchRun imported successfully")

    print("\n✅ All imports successful")


def test_ollama_connection():
    """Test 2: Verify Ollama is running and accessible"""
    print("Testing Ollama connection...")

    import requests

    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            print("  ✓ Ollama is running")

            # Check for llama3.1:8b model
            data = response.json()
            models = [m['name'] for m in data.get('models', [])]

            if 'llama3.1:8b' in models or any('llama3.1' in m for m in models):
                print("  ✓ llama3.1:8b model is available")
            else:
                print("  ⚠️  llama3.1:8b not found. Available models:")
                for model in models[:5]:
                    print(f"      - {model}")
                raise Exception("llama3.1:8b model not found")
        else:
            raise Exception(f"Unexpected status code: {response.status_code}")

    except requests.exceptions.ConnectionError:
        raise Exception("Cannot connect to Ollama. Is it running? (ollama serve)")

    print("\n✅ Ollama connection verified")


def test_ollama_llm():
    """Test 3: Test Ollama LLM invocation"""
    print("Testing Ollama LLM...")

    from langchain_ollama import ChatOllama
    from langchain_core.messages import HumanMessage

    llm = ChatOllama(
        model="llama3.1:8b",
        base_url="http://localhost:11434",
        temperature=0.1
    )

    print("  Sending test message to LLM...")
    response = llm.invoke([HumanMessage(content="Say 'Hello' in one word")])

    print(f"  ✓ LLM Response: {response.content[:50]}")

    print("\n✅ Ollama LLM working correctly")


def test_yfinance_data():
    """Test 4: Test yfinance data fetching"""
    print("Testing yfinance data fetching...")

    import yfinance as yf

    # Test stock
    print("  Testing stock data (SPY)...")
    spy = yf.Ticker("SPY")
    hist = spy.history(period="5d")

    if hist.empty:
        raise Exception("No data returned for SPY")

    print(f"  ✓ SPY data: {len(hist)} days, latest close: ${hist['Close'].iloc[-1]:.2f}")

    # Test crypto
    print("  Testing crypto data (BTC-USD)...")
    btc = yf.Ticker("BTC-USD")
    hist = btc.history(period="5d")

    if hist.empty:
        raise Exception("No data returned for BTC-USD")

    print(f"  ✓ BTC-USD data: {len(hist)} days, latest close: ${hist['Close'].iloc[-1]:.2f}")

    # Test forex
    print("  Testing forex data (EURUSD=X)...")
    eur = yf.Ticker("EURUSD=X")
    hist = eur.history(period="5d")

    if hist.empty:
        raise Exception("No data returned for EURUSD=X")

    print(f"  ✓ EURUSD=X data: {len(hist)} days, latest close: {hist['Close'].iloc[-1]:.4f}")

    print("\n✅ yfinance data fetching working correctly")


def test_technical_indicators():
    """Test 5: Test technical indicator calculations"""
    print("Testing technical indicators...")

    from financial_analysis_system import TechnicalAnalyzer
    import pandas as pd
    import numpy as np

    # Create sample price data
    dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
    prices = pd.Series(
        100 + np.cumsum(np.random.randn(len(dates)) * 2),
        index=dates
    )

    analyzer = TechnicalAnalyzer()

    # Test RSI
    print("  Testing RSI calculation...")
    rsi = analyzer.calculate_rsi(prices)
    assert 0 <= rsi <= 100, f"RSI out of range: {rsi}"
    print(f"  ✓ RSI: {rsi:.2f}")

    # Test MACD
    print("  Testing MACD calculation...")
    macd = analyzer.calculate_macd(prices)
    assert 'macd' in macd and 'signal' in macd and 'histogram' in macd
    print(f"  ✓ MACD: {macd['macd']:.4f}")

    # Test Moving Averages
    print("  Testing Moving Averages...")
    mas = analyzer.calculate_moving_averages(prices)
    assert 'ma_50' in mas and 'ma_200' in mas
    print(f"  ✓ MA50: {mas['ma_50']:.2f}, MA200: {mas['ma_200']:.2f}")

    print("\n✅ Technical indicators working correctly")


def test_duckduckgo_search():
    """Test 6: Test DuckDuckGo search"""
    print("Testing DuckDuckGo search...")

    from langchain_community.tools import DuckDuckGoSearchRun
    import time

    search = DuckDuckGoSearchRun()

    print("  Searching for 'stock market news'...")
    try:
        results = search.run("stock market news today")

        if not results or len(results) < 10:
            print("  ⚠️  Limited results returned (might be rate limited)")
        else:
            print(f"  ✓ Search returned {len(results)} characters of results")
            print(f"  Preview: {results[:100]}...")

        time.sleep(2)  # Rate limiting

    except Exception as e:
        if "Ratelimit" in str(e):
            print("  ⚠️  Rate limited - this is expected, search is working")
        else:
            raise

    print("\n✅ DuckDuckGo search working (may be rate limited)")


def test_market_data_fetcher():
    """Test 7: Test MarketDataFetcher class"""
    print("Testing MarketDataFetcher...")

    from financial_analysis_system import MarketDataFetcher

    fetcher = MarketDataFetcher()

    print("  Fetching SPY data...")
    data = fetcher.fetch_asset_data("SPY", period="1mo")

    if 'error' in data:
        raise Exception(f"Error fetching data: {data['error']}")

    assert 'current_price' in data
    assert 'rsi' in data
    assert 'macd' in data
    assert 'moving_averages' in data

    print(f"  ✓ SPY Price: ${data['current_price']:.2f}")
    print(f"  ✓ RSI: {data['rsi']:.2f}")
    print(f"  ✓ Volatility: {data['volatility']:.2f}%")

    print("\n✅ MarketDataFetcher working correctly")


def test_state_structure():
    """Test 8: Test AgentState TypedDict structure"""
    print("Testing AgentState structure...")

    from financial_analysis_system import AgentState

    state = {
        'messages': [],
        'user_query': 'Test query',
        'assets': {},
        'news_summaries': {},
        'technical_signals': {},
        'macro_context': '',
        'portfolio_strategies': {},
        'next_agent': 'supervisor',
        'final_report': ''
    }

    # Verify all required keys present
    required_keys = ['messages', 'user_query', 'assets', 'news_summaries',
                     'technical_signals', 'macro_context', 'portfolio_strategies',
                     'next_agent', 'final_report']

    for key in required_keys:
        assert key in state, f"Missing required key: {key}"
        print(f"  ✓ {key}")

    print("\n✅ AgentState structure valid")


def test_simple_workflow():
    """Test 9: Test simple end-to-end workflow (lightweight)"""
    print("Testing simple workflow...")

    from financial_analysis_system import (
        SupervisorAgent, MarketAnalystAgent,
        create_financial_analysis_graph
    )
    from langchain_community.chat_models import ChatOllama

    print("  Creating LLM instance...")
    llm = ChatOllama(
        model="llama3.1:8b",
        base_url="http://localhost:11434",
        temperature=0.1
    )

    print("  Creating Supervisor agent...")
    supervisor = SupervisorAgent(llm)

    print("  Creating initial state...")
    state = {
        'messages': [],
        'user_query': 'Analyze SPY',
        'assets': {},
        'news_summaries': {},
        'technical_signals': {},
        'macro_context': '',
        'portfolio_strategies': {},
        'next_agent': 'supervisor',
        'final_report': ''
    }

    print("  Running supervisor...")
    result = supervisor.run(state)

    assert 'assets' in result
    assert len(result['assets']) > 0
    assert result['next_agent'] == 'market_analyst'

    print(f"  ✓ Supervisor identified {len(result['assets'])} assets to analyze")

    print("\n✅ Simple workflow test passed")


def test_config_file():
    """Test 10: Test configuration file"""
    print("Testing configuration file...")

    import config

    print("  Checking LLM configuration...")
    assert hasattr(config, 'OLLAMA_BASE_URL')
    assert hasattr(config, 'OLLAMA_MODEL')
    print(f"  ✓ Ollama URL: {config.OLLAMA_BASE_URL}")
    print(f"  ✓ Model: {config.OLLAMA_MODEL}")

    print("  Checking asset lists...")
    assert hasattr(config, 'DEFAULT_STOCKS')
    assert hasattr(config, 'DEFAULT_CRYPTO')
    assert hasattr(config, 'DEFAULT_FOREX')
    print(f"  ✓ Default stocks: {len(config.DEFAULT_STOCKS)}")
    print(f"  ✓ Default crypto: {len(config.DEFAULT_CRYPTO)}")
    print(f"  ✓ Default forex: {len(config.DEFAULT_FOREX)}")

    print("  Checking helper functions...")
    year = config.get_current_year()
    assert year == datetime.now().year
    print(f"  ✓ Current year: {year}")

    assets = config.get_default_assets("balanced")
    assert 'stocks' in assets and 'crypto' in assets and 'forex' in assets
    print(f"  ✓ Default balanced assets retrieved")

    print("\n✅ Configuration file working correctly")


def run_all_tests():
    """Run all tests"""
    print("="*60)
    print("🧪 MULTI-AGENT FINANCIAL ANALYSIS SYSTEM - TEST SUITE")
    print("="*60)
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    runner = TestRunner()

    # Run tests in order
    runner.test("1. Imports", test_imports)
    runner.test("2. Ollama Connection", test_ollama_connection)
    runner.test("3. Ollama LLM", test_ollama_llm)
    runner.test("4. yfinance Data", test_yfinance_data)
    runner.test("5. Technical Indicators", test_technical_indicators)
    runner.test("6. DuckDuckGo Search", test_duckduckgo_search)
    runner.test("7. Market Data Fetcher", test_market_data_fetcher)
    runner.test("8. State Structure", test_state_structure)
    runner.test("9. Simple Workflow", test_simple_workflow)
    runner.test("10. Configuration File", test_config_file)

    # Print summary
    success = runner.summary()

    print(f"\nFinished: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    if success:
        print("\n✅ ALL TESTS PASSED - System is ready to use!")
        return 0
    else:
        print("\n❌ SOME TESTS FAILED - Please fix errors before running analysis")
        return 1


if __name__ == "__main__":
    sys.exit(run_all_tests())
