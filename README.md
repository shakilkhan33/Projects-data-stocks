# Stocks Subsequence Pattern Model

This small Python project analyzes historical stock candlestick patterns and builds a simple subsequence-based model to predict short-term direction (up/down).

## What it does
- Downloads historical price data (example uses AMZN) with `yfinance`.
- Encodes daily candlestick shapes into short character codes.
- Detects change points and segments the price series into pattern sequences.
- Builds a frequency/accuracy table (PSet/PRSet) of subsequences and uses it to predict next-day trend.
- Visualizes candlesticks and segments and evaluates prediction accuracy on a test interval.

## Files
- [Data stocks.py](Data%20stocks.py) — main script that performs data fetching, encoding, segmentation, visualization and simple prediction/evaluation.

## Requirements
- Python 3.8+
- Packages: `yfinance`, `numpy`, `pandas`, `matplotlib`, `scikit-learn`

Install with pip:

```bash
pip install yfinance numpy pandas matplotlib scikit-learn
```

## Usage
1. Open `Data stocks.py` and edit ticker symbols or date ranges if needed.
2. Run the script (it will fetch data, plot visualizations, and print model outputs):

```bash
python "Data stocks.py"
```

## Notes
- The model is a simple pattern-matching classifier intended for experimentation and research exploration, not production trading.
- Visualizations use `matplotlib`; enable `plt.show()` where needed to view plots interactively.
- Date ranges in the script are currently set to January/February 2020 for training and testing respectively.

## Next steps (suggested)
- Add command-line arguments for ticker, date range, and window size.
- Save/load PRSet results to avoid recomputing for large histories.
- Add unit tests for core functions like `encoder`, `segmentation`, and `subsequence_model_predict`.

---
Generated from `Data stocks.py` to summarize project purpose and usage.
