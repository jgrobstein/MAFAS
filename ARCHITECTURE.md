# System Architecture Diagram

## Overall System Flow

```
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                    MULTI-AGENT FINANCIAL ANALYSIS SYSTEM                ┃
┃                         (100% Local & Free)                             ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

                              ┌──────────────┐
                              │  User Query  │
                              │  "Analyze    │
                              │   my $10K"   │
                              └──────┬───────┘
                                     │
                                     ▼
                    ┌────────────────────────────────┐
                    │    SUPERVISOR AGENT (Agent 1)  │
                    │  ┌──────────────────────────┐  │
                    │  │ • Parse user intent      │  │
                    │  │ • Identify assets        │  │
                    │  │ • Determine risk profile │  │
                    │  │ • Route to Market Analyst│  │
                    │  └──────────────────────────┘  │
                    │  LLM: llama3.1:8b (Ollama)    │
                    └───────────────┬────────────────┘
                                    │
                    State: {assets: {}, signals: {}}
                                    │
                                    ▼
                    ┌────────────────────────────────┐
                    │  MARKET ANALYST AGENT (Agent 2)│
                    │  ┌──────────────────────────┐  │
                    │  │ Data Fetcher (yfinance)  │  │
                    │  │  • Stocks (SPY, AAPL...)│  │
                    │  │  • Crypto (BTC-USD...)  │  │
                    │  │  • Forex (EURUSD=X...)  │  │
                    │  ├──────────────────────────┤  │
                    │  │ Technical Indicators     │  │
                    │  │  • RSI                   │  │
                    │  │  • MACD                  │  │
                    │  │  • MA (50/200 day)       │  │
                    │  │  • Volatility            │  │
                    │  │  • Volume                │  │
                    │  ├──────────────────────────┤  │
                    │  │ Signal Generator         │  │
                    │  │  • STRONG BUY            │  │
                    │  │  • BUY / HOLD / SELL     │  │
                    │  │  • STRONG SELL           │  │
                    │  └──────────────────────────┘  │
                    │  LLM: llama3.1:8b (Ollama)    │
                    └───────────────┬────────────────┘
                                    │
            State: {assets: {data, indicators}, signals}
                                    │
                                    ▼
                    ┌────────────────────────────────┐
                    │  MACRO REPORTER AGENT (Agent 3)│
                    │  ┌──────────────────────────┐  │
                    │  │ News Search (DuckDuckGo) │  │
                    │  │  • Fed interest rates    │  │
                    │  │  • Crypto regulations    │  │
                    │  │  • Market outlook        │  │
                    │  │  • Economic indicators   │  │
                    │  ├──────────────────────────┤  │
                    │  │ Context Synthesis        │  │
                    │  │  • Macro environment     │  │
                    │  │  • Risk factors          │  │
                    │  │  • Opportunities         │  │
                    │  └──────────────────────────┘  │
                    │  LLM: llama3.1:8b (Ollama)    │
                    └───────────────┬────────────────┘
                                    │
        State: {assets, signals, news_summaries, macro_context}
                                    │
                                    ▼
                    ┌────────────────────────────────┐
                    │ FINANCIAL ADVISOR AGENT (Agent 4)│
                    │  ┌──────────────────────────┐  │
                    │  │ Strategy Generator       │  │
                    │  │                          │  │
                    │  │ ┌──────────────────────┐│  │
                    │  │ │ AGGRESSIVE GROWTH    ││  │
                    │  │ │ • 80%+ Equities      ││  │
                    │  │ │ • High Crypto        ││  │
                    │  │ │ • Growth Focus       ││  │
                    │  │ │ • Target: 20-30%     ││  │
                    │  │ └──────────────────────┘│  │
                    │  │                          │  │
                    │  │ ┌──────────────────────┐│  │
                    │  │ │ AVERAGE GROWTH       ││  │
                    │  │ │ • 60-70% Stocks      ││  │
                    │  │ │ • 20-30% Crypto      ││  │
                    │  │ │ • 10% Forex/Cash     ││  │
                    │  │ │ • Target: 10-15%     ││  │
                    │  │ └──────────────────────┘│  │
                    │  │                          │  │
                    │  │ ┌──────────────────────┐│  │
                    │  │ │ CONSERVATIVE         ││  │
                    │  │ │ • 60% Dividend Stocks││  │
                    │  │ │ • 30% Forex/Bonds    ││  │
                    │  │ │ • 10% BTC Only       ││  │
                    │  │ │ • Target: 5-8%       ││  │
                    │  │ └──────────────────────┘│  │
                    │  └──────────────────────────┘  │
                    │  LLM: llama3.1:8b (Ollama)    │
                    └───────────────┬────────────────┘
                                    │
                    State: {final_report with all 3 strategies}
                                    │
                                    ▼
                         ┌─────────────────────┐
                         │   FINAL REPORT      │
                         │  ┌───────────────┐  │
                         │  │ Market Data   │  │
                         │  │ Tech Signals  │  │
                         │  │ Macro Context │  │
                         │  │ 3 Strategies  │  │
                         │  └───────────────┘  │
                         └──────────┬──────────┘
                                    │
                         ┌──────────┴──────────┐
                         │   Saved to JSON     │
                         │   outputs/          │
                         └─────────────────────┘
```

## Technical Stack Detail

```
┌─────────────────────────────────────────────────────────────────┐
│                        TECHNOLOGY STACK                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌─────────────────────┐     ┌──────────────────────┐         │
│  │   LLM (Local)       │     │   Orchestration      │         │
│  │                     │     │                      │         │
│  │  • Ollama Server    │────▶│  • LangGraph         │         │
│  │  • llama3.1:8b      │     │  • StateGraph        │         │
│  │  • localhost:11434  │     │  • Agent Routing     │         │
│  └─────────────────────┘     └──────────────────────┘         │
│            │                            │                       │
│            │                            │                       │
│            ▼                            ▼                       │
│  ┌─────────────────────┐     ┌──────────────────────┐         │
│  │   Data Sources      │     │   Processing         │         │
│  │                     │     │                      │         │
│  │  • yfinance         │────▶│  • pandas            │         │
│  │    - Stocks         │     │  • numpy             │         │
│  │    - Crypto         │     │  • Technical         │         │
│  │    - Forex          │     │    Indicators        │         │
│  │                     │     │                      │         │
│  │  • DuckDuckGo       │────▶│  • BeautifulSoup     │         │
│  │    - News           │     │  • Text Processing   │         │
│  │    - Sentiment      │     │                      │         │
│  └─────────────────────┘     └──────────────────────┘         │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow Diagram

```
┌───────────────────────────────────────────────────────────────────┐
│                         DATA FLOW                                 │
└───────────────────────────────────────────────────────────────────┘

User Query
    │
    ├─────▶ "Analyze $10K investment"
    │
    ▼
Supervisor
    │
    ├─────▶ Extract: ["SPY", "QQQ", "BTC-USD", "ETH-USD"]
    │
    ▼
Market Analyst
    │
    ├─────▶ yfinance API ────▶ OHLCV Data
    │                              │
    │                              ▼
    │                         ┌──────────────┐
    │                         │ SPY:         │
    │                         │  Price: $450 │
    │                         │  RSI: 65     │
    │                         │  MACD: +2.1  │
    │                         │  Signal: BUY │
    │                         └──────────────┘
    │
    ▼
Macro Reporter
    │
    ├─────▶ DuckDuckGo Search ────▶ News Articles
    │                                   │
    │                                   ▼
    │                              "Fed holds rates"
    │                              "Crypto ETF approved"
    │                              "Market optimistic"
    │
    ▼
Financial Advisor
    │
    ├─────▶ Synthesize All Data
    │            │
    │            ├─────▶ Aggressive: 40% SPY, 40% BTC, 20% QQQ
    │            │
    │            ├─────▶ Average: 50% SPY, 25% QQQ, 15% BTC, 10% ETH
    │            │
    │            └─────▶ Conservative: 70% SPY, 20% SCHD, 10% Cash
    │
    ▼
Final Report (JSON + Text)
```

## State Management

```
┌─────────────────────────────────────────────────────────────────┐
│                      AGENT STATE (TypedDict)                    │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Initial State (Empty)                                          │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ {                                                       │   │
│  │   messages: [],                                         │   │
│  │   user_query: "",                                       │   │
│  │   assets: {},                                           │   │
│  │   news_summaries: {},                                   │   │
│  │   technical_signals: {},                                │   │
│  │   macro_context: "",                                    │   │
│  │   portfolio_strategies: {},                             │   │
│  │   next_agent: "supervisor",                             │   │
│  │   final_report: ""                                      │   │
│  │ }                                                       │   │
│  └─────────────────────────────────────────────────────────┘   │
│                            │                                    │
│                            ▼                                    │
│  After Supervisor                                               │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ {                                                       │   │
│  │   user_query: "Analyze $10K...",                        │   │
│  │   assets: {                                             │   │
│  │     "SPY": {},                                          │   │
│  │     "BTC-USD": {}                                       │   │
│  │   },                                                    │   │
│  │   next_agent: "market_analyst"                          │   │
│  │ }                                                       │   │
│  └─────────────────────────────────────────────────────────┘   │
│                            │                                    │
│                            ▼                                    │
│  After Market Analyst                                           │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ {                                                       │   │
│  │   assets: {                                             │   │
│  │     "SPY": {                                            │   │
│  │       current_price: 450.25,                            │   │
│  │       rsi: 65.3,                                        │   │
│  │       macd: {macd: 2.1, signal: 1.8}                   │   │
│  │     }                                                   │   │
│  │   },                                                    │   │
│  │   technical_signals: {                                  │   │
│  │     "SPY": "BUY"                                        │   │
│  │   },                                                    │   │
│  │   next_agent: "macro_reporter"                          │   │
│  │ }                                                       │   │
│  └─────────────────────────────────────────────────────────┘   │
│                            │                                    │
│                            ▼                                    │
│  After Macro Reporter                                           │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ {                                                       │   │
│  │   news_summaries: {                                     │   │
│  │     "Fed rates": "Held at 5.25%...",                   │   │
│  │     "Crypto news": "ETF approved..."                   │   │
│  │   },                                                    │   │
│  │   macro_context: "Economic outlook positive...",       │   │
│  │   next_agent: "financial_advisor"                       │   │
│  │ }                                                       │   │
│  └─────────────────────────────────────────────────────────┘   │
│                            │                                    │
│                            ▼                                    │
│  After Financial Advisor (Complete)                             │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ {                                                       │   │
│  │   final_report: "Portfolio Strategies:\n\n...",        │   │
│  │   next_agent: "END"                                     │   │
│  │ }                                                       │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## Component Interaction

```
┌─────────────────────────────────────────────────────────────────┐
│               COMPONENT INTERACTION MATRIX                      │
└─────────────────────────────────────────────────────────────────┘

    Component          │  Uses           │  Produces
───────────────────────┼─────────────────┼──────────────────────
Supervisor            │  LLM            │  Asset list
                      │  User query     │  Risk profile
                      │                 │  Next agent routing
───────────────────────┼─────────────────┼──────────────────────
Market Analyst        │  yfinance       │  OHLCV data
                      │  pandas/numpy   │  Technical indicators
                      │  LLM            │  Buy/Sell signals
                      │                 │  Data summary
───────────────────────┼─────────────────┼──────────────────────
Macro Reporter        │  DuckDuckGo     │  News summaries
                      │  LLM            │  Macro context
                      │  BeautifulSoup  │  Sentiment analysis
───────────────────────┼─────────────────┼──────────────────────
Financial Advisor     │  All agent data │  3 portfolio strategies
                      │  LLM            │  Final report
                      │                 │  Recommendations
───────────────────────┴─────────────────┴──────────────────────
```

## Technical Indicator Pipeline

```
┌─────────────────────────────────────────────────────────────────┐
│            TECHNICAL INDICATOR CALCULATION PIPELINE             │
└─────────────────────────────────────────────────────────────────┘

    Raw OHLCV Data (yfinance)
            │
            ├────────────────┬────────────────┬──────────────┐
            │                │                │              │
            ▼                ▼                ▼              ▼
        Close Price      Volume          Open/High      Historical
            │                │              Low            Patterns
            │                │              │                │
            ▼                ▼              ▼                │
    ┌──────────────┐  ┌──────────┐  ┌──────────┐          │
    │     RSI      │  │  Volume  │  │  Price   │          │
    │  Calculation │  │ Analysis │  │  Action  │          │
    │              │  │          │  │          │          │
    │ Delta → Gain │  │ Avg Vol  │  │ High/Low │          │
    │ Loss → RS    │  │ Spike    │  │ Ranges   │          │
    │ 100-100/(1+RS│  │ Detect   │  │          │          │
    └──────┬───────┘  └────┬─────┘  └────┬─────┘          │
           │               │             │                 │
           ▼               ▼             ▼                 │
    ┌──────────────────────────────────────────┐          │
    │          MACD Calculation                │          │
    │                                          │          │
    │  EMA(12) ─────┐                         │          │
    │               ├──▶ MACD Line             │          │
    │  EMA(26) ─────┘                         │          │
    │                    │                     │          │
    │                    ▼                     │          │
    │               EMA(9) ──▶ Signal Line     │          │
    │                    │                     │          │
    │                    ▼                     │          │
    │            MACD - Signal = Histogram     │          │
    └─────────────────────┬────────────────────┘          │
                          │                               │
                          ▼                               │
    ┌──────────────────────────────────────────┐          │
    │     Moving Averages (MA50, MA200)       │          │
    │                                          │          │
    │  Rolling Mean(50)  ──▶ MA50             │          │
    │  Rolling Mean(200) ──▶ MA200            │          │
    │                                          │          │
    │  MA50 > MA200 ? Golden Cross : Normal   │          │
    └─────────────────────┬────────────────────┘          │
                          │                               │
                          ▼                               │
    ┌──────────────────────────────────────────┐          │
    │        Signal Scoring System             │◀─────────┘
    │                                          │
    │  Score = 0                               │
    │  IF RSI < 30: score += 2                │
    │  IF RSI > 70: score -= 2                │
    │  IF MACD hist > 0: score += 1           │
    │  IF Golden Cross: score += 2            │
    │  IF Price > MA50: score += 1            │
    │  IF Price > MA200: score += 1           │
    │                                          │
    │  IF score >= 3: STRONG BUY              │
    │  IF score >= 1: BUY                     │
    │  IF score <= -3: STRONG SELL            │
    │  IF score <= -1: SELL                   │
    │  ELSE: HOLD                              │
    └─────────────────────┬────────────────────┘
                          │
                          ▼
                    Final Signal
```

## Error Handling & Resilience

```
┌─────────────────────────────────────────────────────────────────┐
│                  ERROR HANDLING STRATEGY                        │
└─────────────────────────────────────────────────────────────────┘

    API Call Attempt
         │
         ▼
    ┌─────────┐
    │ Success?│──Yes──▶ Process Data
    └────┬────┘
         │ No
         ▼
    ┌──────────────────┐
    │  Error Type?     │
    └──────┬───────────┘
           │
           ├─────▶ Network Error ────▶ Retry (max 3)
           │
           ├─────▶ Rate Limit   ────▶ Wait & Retry
           │
           ├─────▶ Invalid Data ────▶ Log & Skip Asset
           │
           ├─────▶ Model Error  ────▶ Fallback Prompt
           │
           └─────▶ Unknown      ────▶ Graceful Degradation
                                         │
                                         ▼
                                    Continue with
                                    Available Data
```

## Legend

```
┌─────────────────────────────────────────────┐
│              DIAGRAM LEGEND                 │
├─────────────────────────────────────────────┤
│                                             │
│  ┌────────┐    Component/Process           │
│  │        │                                 │
│  └────────┘                                 │
│                                             │
│  ┏━━━━━━━━┓    System/Major Section        │
│  ┃        ┃                                 │
│  ┗━━━━━━━━┛                                 │
│                                             │
│     │         Sequential Flow               │
│     ▼                                       │
│                                             │
│     ├──▶      Branch/Option                │
│                                             │
│  ─────▶      Data/Control Flow             │
│                                             │
│     •         List Item/Detail             │
│                                             │
└─────────────────────────────────────────────┘
```
