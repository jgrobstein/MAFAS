from datetime import datetime
from financial_analysis_system import run_analysis
from config import OUTPUT_DIR


def fab(query: str):
    return run_analysis(query)


if __name__ == "__main__":
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"fa_{timestamp}.md"
    filepath = OUTPUT_DIR / filename
    filepath.parent.mkdir(parents=True, exist_ok=True)
    query = """
    I have $20,000 to invest and I'm comfortable with moderate risk.
    I'm interested in a balanced portfolio across stocks, crypto, and forex.
    My timeline is 3-5 years. Show me strategies for all three risk profiles.
    """
    print("=" * 30)
    print("Financial Advisor Online")
    print("=" * 30)
    print()
    result = fab(query)
    filepath.write_text(result['final_report'])
