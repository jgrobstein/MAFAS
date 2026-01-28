"""
Multi-Agent Financial Analysis System
Using LangGraph, ChatOllama (llama3.1:8b), and community tools
Entirely local and free implementation
"""

import config as cfg
import json
import operator
import numpy as np
import pandas as pd
import yfinance as yf
from typing import Annotated, TypedDict, Literal, Sequence
from datetime import datetime, timedelta
from langchain_ollama import ChatOllama
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, SystemMessage
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode


# ============================================================================
# STATE DEFINITION
# ============================================================================

class AgentState(TypedDict):
    """State shared across all agents in the workflow"""
    messages: Annotated[Sequence[BaseMessage], operator.add]
    user_query: str
    assets: dict  # {symbol: {data, indicators, signals}}
    news_summaries: dict  # {category: summary}
    technical_signals: dict  # {symbol: signal}
    macro_context: str
    portfolio_strategies: dict  # {aggressive, average, conservative}
    next_agent: str
    final_report: str


# ============================================================================
# TECHNICAL ANALYSIS UTILITIES
# ============================================================================

class TechnicalAnalyzer:
    """Calculate technical indicators for financial assets"""

    @staticmethod
    def calculate_rsi(prices: pd.Series, period: int = cfg.RSI_PERIOD) -> float:
        """Calculate Relative Strength Index"""
        delta = prices.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        return rsi.iloc[-1] if not rsi.empty else 50.0

    @staticmethod
    def calculate_macd(prices: pd.Series) -> dict:
        """Calculate MACD (Moving Average Convergence Divergence)"""
        exp1 = prices.ewm(span=cfg.MACD_FAST, adjust=False).mean()
        exp2 = prices.ewm(span=cfg.MACD_SLOW, adjust=False).mean()
        macd = exp1 - exp2
        signal = macd.ewm(span=cfg.MACD_SIGNAL, adjust=False).mean()
        histogram = macd - signal

        return {
            'macd': macd.iloc[-1] if not macd.empty else 0.0,
            'signal': signal.iloc[-1] if not signal.empty else 0.0,
            'histogram': histogram.iloc[-1] if not histogram.empty else 0.0
        }

    @staticmethod
    def calculate_moving_averages(prices: pd.Series) -> dict:
        """Calculate 50-day and 200-day moving averages"""
        ma_50 = prices.rolling(window=cfg.MA_SHORT).mean().iloc[-1] if len(prices) >= 50 else prices.mean()
        ma_200 = prices.rolling(window=cfg.MA_LONG).mean().iloc[-1] if len(prices) >= 200 else prices.mean()
        current_price = prices.iloc[-1]

        return {
            'ma_50': ma_50,
            'ma_200': ma_200,
            'current_price': current_price,
            'above_ma50': current_price > ma_50,
            'above_ma200': current_price > ma_200,
            'golden_cross': ma_50 > ma_200
        }


# ============================================================================
# DATA FETCHER
# ============================================================================

class MarketDataFetcher:
    """Fetch market data using yfinance"""

    @staticmethod
    def fetch_asset_data(symbol: str, period: str = cfg.MARKET_DATA_PERIOD) -> dict:
        """Fetch OHLCV data and calculate indicators"""
        try:
            ticker = yf.Ticker(symbol)
            hist = ticker.history(period=period)

            if hist.empty:
                return {"error": f"No data available for {symbol}"}

            # Calculate technical indicators
            analyzer = TechnicalAnalyzer()
            close_prices = hist['Close']

            rsi = analyzer.calculate_rsi(close_prices)
            macd = analyzer.calculate_macd(close_prices)
            mas = analyzer.calculate_moving_averages(close_prices)

            # Calculate volatility
            volatility = close_prices.pct_change().std() * np.sqrt(252)

            # Get current info
            info = ticker.info

            return {
                'symbol': symbol,
                'current_price': close_prices.iloc[-1],
                'change_1d': ((close_prices.iloc[-1] / close_prices.iloc[-2]) - 1) * 100 if len(close_prices) > 1 else 0,
                'change_1m': ((close_prices.iloc[-1] / close_prices.iloc[-21]) - 1) * 100 if len(close_prices) > 21 else 0,
                'change_1y': ((close_prices.iloc[-1] / close_prices.iloc[0]) - 1) * 100,
                'volatility': volatility * 100,
                'rsi': rsi,
                'macd': macd,
                'moving_averages': mas,
                'volume': hist['Volume'].iloc[-1],
                'avg_volume': hist['Volume'].mean(),
                'market_cap': info.get('marketCap', 'N/A'),
                'sector': info.get('sector', 'N/A'),
                'historical_data': hist.tail(30).to_dict()
            }
        except Exception as e:
            return {"error": f"Error fetching {symbol}: {str(e)}"}


# ============================================================================
# AGENT IMPLEMENTATIONS
# ============================================================================

class SupervisorAgent:
    """Orchestrates the workflow and decides which assets to analyze"""

    def __init__(self, llm):
        self.llm = llm

    def run(self, state: AgentState) -> AgentState:
        """Analyze user query and determine assets to research"""

        system_prompt = """You are a Financial Analysis Supervisor. Your job is to:
1. Parse the user's query to identify which assets they want analyzed (stocks, crypto, forex)
2. Extract specific ticker symbols if mentioned
3. Determine the overall investment profile (aggressive, balanced, conservative)
4. Decide which assets to analyze based on the query

Return a JSON with:
- assets_to_analyze: list of ticker symbols (stocks use Yahoo format, crypto use -USD suffix like BTC-USD)
- investment_profile: "aggressive" | "balanced" | "conservative"
- analysis_focus: list of focus areas like ["technical", "news", "macro"]

If no specific assets mentioned, suggest a diversified list including:
- Stocks: SPY, QQQ, VI, SCHD, VOO, MSFT, NVDA, GOOGL, INTC, AMZN, SLV, SVM
- Crypto: BTC-USD, ETH-USD, XRP-USD, SOL-USD, ADA-USD
- Forex: EURUSD=X, USDJPY=X, USDGBP=X, USDCAD=X
"""

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"User Query: {state['user_query']}")
        ]

        response = self.llm.invoke(messages)

        # Parse response (handle potential JSON parsing issues)
        try:
            # Extract JSON from response
            content = response.content
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0]
            elif "```" in content:
                content = content.split("```")[1].split("```")[0]

            config = json.loads(content.strip())
        except:
            # Default configuration
            config = {
                "assets_to_analyze": ["SPY", "QQQ", "SCHD", "VOO", "MSFT", "NVDA", "GOOGL", "INTC", "AMZN", "BTC-USD", "ETH-USD", "XRP-USD", "EUR-USD"],
                "investment_profile": "balanced",
                "analysis_focus": ["technical", "news", "macro"]
            }

        state['assets'] = {symbol: {} for symbol in config['assets_to_analyze']}
        state['messages'] = state['messages'] + [response]
        state['next_agent'] = 'market_analyst'

        print(f"📊 Supervisor: Analyzing {len(config['assets_to_analyze'])} assets")
        return state


class MarketAnalystAgent:
    """Fetches market data and calculates technical indicators"""

    def __init__(self, llm):
        self.llm = llm
        self.fetcher = MarketDataFetcher()

    def run(self, state: AgentState) -> AgentState:
        """Fetch and analyze market data for all assets"""

        print("📈 Market Analyst: Fetching market data...")

        for symbol in state['assets'].keys():
            print(f"  - Analyzing {symbol}")
            data = self.fetcher.fetch_asset_data(symbol)
            state['assets'][symbol] = data

            # Generate signal
            if 'error' not in data:
                signal = self._generate_signal(data)
                state['technical_signals'][symbol] = signal

        # Summarize findings with LLM
        summary_prompt = f"""Analyze these technical indicators and provide a brief summary:

{json.dumps(state['technical_signals'], indent=2)}

Provide a concise 2-3 sentence technical market summary."""

        messages = [
            SystemMessage(content="You are a technical market analyst."),
            HumanMessage(content=summary_prompt)
        ]

        response = self.llm.invoke(messages)
        state['messages'] = state['messages'] + [response]
        state['next_agent'] = 'macro_reporter'

        print("✅ Market Analyst: Analysis complete")
        return state

    def _generate_signal(self, data: dict) -> str:
        """Generate buy/sell/hold signal based on technical indicators"""
        if 'error' in data:
            return 'HOLD'

        score = 0

        # RSI signal
        if data['rsi'] < 30:
            score += 2  # Oversold - bullish
        elif data['rsi'] > 70:
            score -= 2  # Overbought - bearish

        # MACD signal
        if data['macd']['histogram'] > 0:
            score += 1
        else:
            score -= 1

        # Moving average signal
        if data['moving_averages']['golden_cross']:
            score += 2
        if data['moving_averages']['above_ma50']:
            score += 1
        if data['moving_averages']['above_ma200']:
            score += 1

        # Generate signal
        if score >= 3:
            return 'STRONG BUY'
        elif score >= 1:
            return 'BUY'
        elif score <= -3:
            return 'STRONG SELL'
        elif score <= -1:
            return 'SELL'
        else:
            return 'HOLD'


class MacroReporterAgent:
    """Gathers macro news and sentiment using DuckDuckGo search"""

    def __init__(self, llm):
        self.llm = llm
        self.search = DuckDuckGoSearchRun()

    def run(self, state: AgentState) -> AgentState:
        """Search for relevant macro news and events"""

        print("🌍 Macro Reporter: Gathering market news...")

        # Search topics
        topics = [
            "current Federal Reserve interest rates",
            "cryptocurrency regulation news",
            "current stock market outlook",
            "economic indicators inflation"
        ]

        news_summaries = {}

        for topic in topics:
            try:
                print(f"  - Searching: {topic}")
                results = self.search.run(topic)
                news_summaries[topic] = results[:500]  # Limit to 500 chars
            except Exception as e:
                print(f"  ⚠️  Search failed for {topic}: {str(e)}")
                news_summaries[topic] = "No recent data available"

        state['news_summaries'] = news_summaries

        # Generate macro context with LLM
        macro_prompt = f"""Based on these news summaries, provide a concise macro economic context (3-4 sentences):

{json.dumps(news_summaries, indent=2)}

Focus on: interest rate trends, regulatory environment, market sentiment, and economic outlook."""

        messages = [
            SystemMessage(content="You are a macro economics reporter."),
            HumanMessage(content=macro_prompt)
        ]

        response = self.llm.invoke(messages)
        state['macro_context'] = response.content
        state['messages'] = state['messages'] + [response]
        state['next_agent'] = 'financial_advisor'

        print("✅ Macro Reporter: News gathered")
        return state


class FinancialAdvisorAgent:
    """Consolidates all data and creates portfolio recommendations"""

    def __init__(self, llm):
        self.llm = llm

    def run(self, state: AgentState) -> AgentState:
        """Generate comprehensive financial report with three strategies"""

        print("💼 Financial Advisor: Creating portfolio strategies...")

        # Prepare data summary
        asset_summary = self._prepare_asset_summary(state['assets'], state['technical_signals'])

        advisor_prompt = f"""You are a professional financial advisor. Create a comprehensive investment report with THREE distinct portfolio strategies.

MARKET DATA:
{asset_summary}

MACRO CONTEXT:
{state['macro_context']}

TECHNICAL SIGNALS:
{json.dumps(state['technical_signals'], indent=2)}

Create THREE portfolio strategies:

1. AGGRESSIVE GROWTH (High Risk/High Reward):
   - 80%+ allocation to growth stocks and crypto
   - Focus on high momentum and volatility assets
   - Target: 20-30% annual returns
   - Risk tolerance: High

2. AVERAGE GROWTH (Balanced):
   - 60-70% stocks (blue-chip + growth)
   - 20-30% crypto (BTC, ETH)
   - 10% forex/cash hedging
   - Target: 10-15% annual returns
   - Risk tolerance: Moderate

3. CONSERVATIVE (Capital Preservation):
   - 60% dividend stocks (SCHD, utilities)
   - 30% stable forex pairs
   - 10% crypto (BTC only or stablecoins)
   - Target: 5-8% annual returns + income
   - Risk tolerance: Low

For EACH strategy provide:
- Specific asset allocation percentages
- Top 3-5 recommended positions with entry points
- Risk assessment
- Expected volatility
- Rebalancing timeline

Format as a professional report with clear sections."""

        messages = [
            SystemMessage(content="You are a certified financial advisor creating detailed portfolio strategies."),
            HumanMessage(content=advisor_prompt)
        ]

        response = self.llm.invoke(messages)

        state['final_report'] = response.content
        state['messages'] = state['messages'] + [response]
        state['next_agent'] = 'END'

        print("✅ Financial Advisor: Report complete")
        return state

    def _prepare_asset_summary(self, assets: dict, signals: dict) -> str:
        """Create formatted summary of asset data"""
        summary = []

        for symbol, data in assets.items():
            if 'error' in data:
                summary.append(f"{symbol}: Data unavailable")
                continue

            summary.append(f"""
{symbol}:
- Current Price: ${data['current_price']:.2f}
- 1D Change: {data['change_1d']:.2f}%
- 1M Change: {data['change_1m']:.2f}%
- 1Y Change: {data['change_1y']:.2f}%
- Volatility: {data['volatility']:.2f}%
- RSI: {data['rsi']:.2f}
- MACD: {data['macd']['histogram']:.4f}
- MA50: ${data['moving_averages']['ma_50']:.2f}
- MA200: ${data['moving_averages']['ma_200']:.2f}
- Signal: {signals.get(symbol, 'N/A')}
""")

        return "\n".join(summary)


# ============================================================================
# WORKFLOW ORCHESTRATION
# ============================================================================

def route_agent(state: AgentState) -> str:
    """Route to next agent based on state"""
    next_agent = state.get('next_agent', 'END')

    if next_agent == 'END':
        return END
    return next_agent


def create_financial_analysis_graph():
    """Build the LangGraph workflow"""

    # Initialize LLM (local Ollama)
    llm = ChatOllama(
        model=cfg.OLLAMA_MODEL,
        base_url=cfg.OLLAMA_BASE_URL,
        temperature=cfg.LLM_TEMPERATURE
    )

    # Initialize agents
    supervisor = SupervisorAgent(llm)
    market_analyst = MarketAnalystAgent(llm)
    macro_reporter = MacroReporterAgent(llm)
    financial_advisor = FinancialAdvisorAgent(llm)

    # Create graph
    workflow = StateGraph(AgentState)

    # Add nodes
    workflow.add_node("supervisor", supervisor.run)
    workflow.add_node("market_analyst", market_analyst.run)
    workflow.add_node("macro_reporter", macro_reporter.run)
    workflow.add_node("financial_advisor", financial_advisor.run)

    # Add edges
    workflow.set_entry_point("supervisor")
    workflow.add_conditional_edges(
        "supervisor",
        route_agent,
        {
            "market_analyst": "market_analyst",
            END: END
        }
    )
    workflow.add_conditional_edges(
        "market_analyst",
        route_agent,
        {
            "macro_reporter": "macro_reporter",
            END: END
        }
    )
    workflow.add_conditional_edges(
        "macro_reporter",
        route_agent,
        {
            "financial_advisor": "financial_advisor",
            END: END
        }
    )
    workflow.add_conditional_edges(
        "financial_advisor",
        route_agent,
        {END: END}
    )

    return workflow.compile()


# ============================================================================
# MAIN EXECUTION
# ============================================================================

def run_analysis(user_query: str):
    """Execute the complete financial analysis workflow"""

    print("="*80)
    print("🚀 MULTI-AGENT FINANCIAL ANALYSIS SYSTEM")
    print("="*80)
    print(f"Query: {user_query}")
    print("="*80)

    # Initialize state
    initial_state = {
        'messages': [],
        'user_query': user_query,
        'assets': {},
        'news_summaries': {},
        'technical_signals': {},
        'macro_context': '',
        'portfolio_strategies': {},
        'next_agent': 'supervisor',
        'final_report': ''
    }

    # Create and run workflow
    graph = create_financial_analysis_graph()

    # Execute
    final_state = graph.invoke(initial_state)

    print("\n" + "="*80)
    print("📊 FINAL REPORT")
    print("="*80)
    print(final_state['final_report'])
    print("="*80)

    return final_state


if __name__ == "__main__":
    # Example queries
    queries = [
        "I want to invest $10,000 with moderate risk. Show me strategies for stocks, crypto, and forex.",
        "Analyze Bitcoin and Ethereum with S&P 500 - I'm looking for aggressive growth opportunities.",
        "Create a conservative portfolio focused on dividend income and capital preservation."
    ]

    # Run first example
    result = run_analysis(queries[0])

    # Save detailed results
    with open('/home/claude/analysis_results.json', 'w') as f:
        # Convert state to serializable format
        output = {
            'query': result['user_query'],
            'assets_analyzed': list(result['assets'].keys()),
            'technical_signals': result['technical_signals'],
            'macro_context': result['macro_context'],
            'final_report': result['final_report']
        }
        json.dump(output, f, indent=2)

    print("\n✅ Results saved to analysis_results.json")
