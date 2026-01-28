"""
Example Usage Scripts for Multi-Agent Financial Analysis System

This file contains various example queries and use cases to demonstrate
the system's capabilities.
"""

from financial_analysis_system import run_analysis, create_financial_analysis_graph
import json
from datetime import datetime


def example_1_moderate_risk():
    """Example 1: Moderate risk investor with $10K"""
    print("\n" + "="*80)
    print("EXAMPLE 1: Moderate Risk Investment")
    print("="*80)
    
    query = """
    I have $10,000 to invest and I'm comfortable with moderate risk.
    I'm interested in a balanced portfolio across stocks, crypto, and forex.
    My timeline is 3-5 years. Show me strategies for all three risk profiles.
    """
    
    result = run_analysis(query)
    return result


def example_2_aggressive_growth():
    """Example 2: Aggressive growth focused on tech and crypto"""
    print("\n" + "="*80)
    print("EXAMPLE 2: Aggressive Growth Strategy")
    print("="*80)
    
    query = """
    I'm 28 years old with high risk tolerance and a 10+ year timeline.
    I want aggressive growth focused on:
    - Tech stocks (AAPL, MSFT, NVDA)
    - Crypto (BTC, ETH, SOL)
    - Growth ETFs (QQQ, ARKK)
    
    I'm willing to accept 30%+ volatility for potential 20-30% annual returns.
    """
    
    result = run_analysis(query)
    return result


def example_3_conservative_income():
    """Example 3: Conservative dividend income portfolio"""
    print("\n" + "="*80)
    print("EXAMPLE 3: Conservative Income Portfolio")
    print("="*80)
    
    query = """
    I'm 55 years old planning for retirement in 5 years.
    I need a conservative portfolio focused on:
    - Capital preservation
    - Steady dividend income
    - Minimal volatility
    
    I prefer blue-chip dividend stocks, stable forex, and minimal crypto exposure.
    Target: 5-8% annual returns with quarterly dividend income.
    """
    
    result = run_analysis(query)
    return result


def example_4_specific_assets():
    """Example 4: Analyze specific assets with technical signals"""
    print("\n" + "="*80)
    print("EXAMPLE 4: Specific Asset Analysis")
    print("="*80)
    
    query = """
    Please analyze these specific assets and provide buy/sell signals:
    - Apple (AAPL)
    - Microsoft (MSFT)
    - Bitcoin (BTC-USD)
    - Ethereum (ETH-USD)
    - S&P 500 ETF (SPY)
    
    Focus on:
    - Technical indicators (RSI, MACD, Moving Averages)
    - Recent price momentum
    - Current market sentiment
    - Entry/exit points
    """
    
    result = run_analysis(query)
    return result


def example_5_crypto_focused():
    """Example 5: Crypto-heavy portfolio"""
    print("\n" + "="*80)
    print("EXAMPLE 5: Crypto-Focused Portfolio")
    print("="*80)
    
    query = """
    I believe in crypto long-term and want a crypto-heavy portfolio.
    I have $25,000 to invest across:
    - Bitcoin (BTC)
    - Ethereum (ETH)
    - Solana (SOL)
    - Some stable forex pairs for hedging
    
    I understand the high volatility and want strategies for:
    - Aggressive: 90% crypto
    - Moderate: 70% crypto, 20% stocks, 10% forex
    - Conservative: 50% crypto (BTC/ETH only), 40% dividend stocks, 10% cash
    """
    
    result = run_analysis(query)
    return result


def example_6_international_exposure():
    """Example 6: International diversification"""
    print("\n" + "="*80)
    print("EXAMPLE 6: International Diversification")
    print("="*80)
    
    query = """
    I want international exposure with focus on:
    - Forex pairs (EUR/USD, GBP/USD, USD/JPY)
    - International ETFs
    - Global blue-chip stocks
    - Bitcoin as a global hedge
    
    Goal: Diversify away from US-only exposure while maintaining 10-12% returns.
    Risk tolerance: Moderate
    Timeline: 5-7 years
    """
    
    result = run_analysis(query)
    return result


def example_7_dollar_cost_averaging():
    """Example 7: DCA strategy planning"""
    print("\n" + "="*80)
    print("EXAMPLE 7: Dollar-Cost Averaging Strategy")
    print("="*80)
    
    query = """
    I want to implement a dollar-cost averaging (DCA) strategy.
    I can invest $500/month consistently.
    
    Help me design:
    - Monthly allocation across stocks, crypto, and forex
    - Rebalancing frequency
    - Target assets for each risk profile
    
    Timeline: 10+ years
    Risk tolerance: Starting moderate, willing to increase over time
    """
    
    result = run_analysis(query)
    return result


def analyze_market_conditions():
    """Custom analysis of current market conditions"""
    print("\n" + "="*80)
    print("CUSTOM: Current Market Condition Analysis")
    print("="*80)
    
    query = """
    Analyze current market conditions across:
    - Stock market (SPY, QQQ technical indicators)
    - Crypto market (BTC, ETH momentum)
    - Forex trends (EUR/USD, USD/JPY)
    - Macro economic news (Fed policy, inflation, regulations)
    
    Provide an overall market sentiment and recommend whether now is a good time
    to enter positions or wait for better opportunities.
    """
    
    result = run_analysis(query)
    
    # Save detailed market report
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"/home/claude/market_report_{timestamp}.txt"
    
    with open(filename, 'w') as f:
        f.write("MARKET CONDITIONS REPORT\n")
        f.write("="*80 + "\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("="*80 + "\n\n")
        f.write(result['final_report'])
    
    print(f"\n✅ Detailed report saved to: {filename}")
    return result


def compare_strategies_side_by_side():
    """Compare all three strategies for a balanced query"""
    print("\n" + "="*80)
    print("COMPARISON: All Three Strategies Side-by-Side")
    print("="*80)
    
    query = """
    I have $50,000 to invest. I want to see ALL THREE strategies 
    (Aggressive, Average, Conservative) laid out side-by-side with:
    
    For EACH strategy show:
    1. Exact asset allocation (percentages and dollar amounts)
    2. Specific ticker symbols with entry prices
    3. Expected annual returns
    4. Expected volatility/drawdown
    5. Recommended holding period
    6. Rebalancing schedule
    
    Assets to consider:
    - Stocks: SPY, QQQ, SCHD, AAPL, MSFT, VOO
    - Crypto: BTC-USD, ETH-USD
    - Forex: EURUSD=X
    
    Make it very clear which strategy suits which investor profile.
    """
    
    result = run_analysis(query)
    
    # Extract and save comparison
    comparison = {
        'query': query,
        'total_investment': '$50,000',
        'assets_analyzed': result['assets'],
        'technical_signals': result['technical_signals'],
        'macro_context': result['macro_context'],
        'strategies': result['final_report']
    }
    
    with open('/home/claude/strategy_comparison.json', 'w') as f:
        json.dump(comparison, f, indent=2, default=str)
    
    print("\n✅ Comparison saved to: strategy_comparison.json")
    return result


# Interactive menu
def run_examples_menu():
    """Interactive menu to run different examples"""
    
    examples = {
        '1': ('Moderate Risk Investment ($10K)', example_1_moderate_risk),
        '2': ('Aggressive Growth (Tech & Crypto)', example_2_aggressive_growth),
        '3': ('Conservative Income (Retirement)', example_3_conservative_income),
        '4': ('Specific Asset Analysis', example_4_specific_assets),
        '5': ('Crypto-Focused Portfolio', example_5_crypto_focused),
        '6': ('International Diversification', example_6_international_exposure),
        '7': ('Dollar-Cost Averaging Strategy', example_7_dollar_cost_averaging),
        '8': ('Current Market Conditions', analyze_market_conditions),
        '9': ('Compare All Strategies', compare_strategies_side_by_side),
    }
    
    print("\n" + "="*80)
    print("🤖 MULTI-AGENT FINANCIAL ANALYSIS SYSTEM - EXAMPLES")
    print("="*80)
    print("\nAvailable Examples:")
    for key, (description, _) in examples.items():
        print(f"  {key}. {description}")
    print("  0. Run All Examples")
    print("  Q. Quit")
    print("="*80)
    
    choice = input("\nSelect an example (1-9, 0 for all, Q to quit): ").strip()
    
    if choice.upper() == 'Q':
        print("Goodbye! 👋")
        return
    
    if choice == '0':
        print("\n🚀 Running all examples...\n")
        for key, (description, func) in examples.items():
            print(f"\n{'='*80}")
            print(f"Running: {description}")
            print(f"{'='*80}")
            try:
                func()
                print(f"✅ {description} completed successfully")
            except Exception as e:
                print(f"❌ Error in {description}: {str(e)}")
    
    elif choice in examples:
        description, func = examples[choice]
        print(f"\n🚀 Running: {description}\n")
        try:
            result = func()
            print(f"\n✅ {description} completed successfully")
            
            # Ask to save results
            save = input("\nSave results to file? (y/n): ").strip().lower()
            if save == 'y':
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"/home/claude/example_{choice}_{timestamp}.json"
                with open(filename, 'w') as f:
                    output = {
                        'example': description,
                        'query': result['user_query'],
                        'technical_signals': result['technical_signals'],
                        'macro_context': result['macro_context'],
                        'report': result['final_report']
                    }
                    json.dump(output, f, indent=2, default=str)
                print(f"✅ Results saved to: {filename}")
        
        except Exception as e:
            print(f"❌ Error: {str(e)}")
            import traceback
            traceback.print_exc()
    
    else:
        print("❌ Invalid choice. Please try again.")
        run_examples_menu()


if __name__ == "__main__":
    # Check if running interactively
    import sys
    
    if len(sys.argv) > 1:
        # Run specific example from command line
        example_num = sys.argv[1]
        
        examples_map = {
            '1': example_1_moderate_risk,
            '2': example_2_aggressive_growth,
            '3': example_3_conservative_income,
            '4': example_4_specific_assets,
            '5': example_5_crypto_focused,
            '6': example_6_international_exposure,
            '7': example_7_dollar_cost_averaging,
            '8': analyze_market_conditions,
            '9': compare_strategies_side_by_side,
        }
        
        if example_num in examples_map:
            examples_map[example_num]()
        else:
            print(f"❌ Invalid example number: {example_num}")
            print("Valid options: 1-9")
    else:
        # Run interactive menu
        run_examples_menu()
