# Stock Price Prediction using Linear Regression ✅

A minimal example that trains a linear regression model to predict the next N closing prices for a single stock symbol (sample uses GOOG).

---

## ⚙️ Project structure

- `stock_price_prediction_using_linear_regression.py` — main script
- `stock_prices.csv` — sample dataset (includes `symbol` and `close` columns)

---

## 🔧 Requirements

- Python 3.8+ (3.11 recommended)
- Packages:
  - pandas
  - numpy
  - scikit-learn

Install with pip:

```bash
pip install pandas numpy scikit-learn
```

---

## ▶️ Usage

1. Place your CSV file next to the script. The file must include at least `symbol` and `close` columns.
2. Update the script constants if needed:
   - `forecast_out` — number of future days to predict (default: 5)
   - `test_size` — fraction of data to use for test (default: 0.2)
3. Run:

```bash
python stock_price_prediction_using_linear_regression.py
```

The script trains a `LinearRegression` model and prints an accuracy score and a small JSON-like response containing the test score and the forecast set.

Example output:

```
Model accuracy: 0.87
{'test_score': 0.87, 'forecast_set': array([146.9, 147.2, 147.6, 147.0, 147.5])}
```

---

## 📝 Notes & Troubleshooting

- If you see: `FileNotFoundError: Could not find 'stock_prices.csv'` — place the CSV in the script directory or provide a path.
- The script validates that the CSV includes `symbol` and `close` columns and raises a `ValueError` if they are missing.
- The sample CSV included in this repo is small; for real experiments use more historical data including `date` and other features.

---

## 💡 Improvements you might make

- Add more features (open, high, low, volume, moving averages)
- Use proper time-series validation, cross-validation, and scaling per fold
- Try different models (Ridge, Lasso, RandomForest) and compare

---

## License

MIT License — feel free to use and adapt.

---

If you'd like, I can add a `requirements.txt`, expand the sample CSV with dates, or add a small test that runs the script automatically. Tell me which and I'll add it. ✨
