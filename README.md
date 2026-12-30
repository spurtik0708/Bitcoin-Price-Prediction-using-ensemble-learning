# Bitcoin Price Prediction

Ensemble learning for BTC price prediction (educational).

![Status](https://img.shields.io/badge/status-live-brightgreen)
![Author](https://img.shields.io/badge/author-Spurthik%20Gurram-blue)

## Live demo
Live: https://spurtik0708.github.io/Bitcoin-Price-Prediction-using-ensemble-learning/
Portfolio: https://spurthik.onrender.com/

## Features
- Ensemble notebook
- features.py returns/MA/volatility

## Tech stack
Python · scikit-learn · Jupyter

## How to run
Run notebook.

## Project structure
- Original implementation preserved
- `upgraded.html` / helper module: advanced version with new features
- `README.md`: this documentation

## Limitations
Not financial advice.

## Author
Spurthik Gurram — Data Analytics & Automation, PwC India.
Portfolio: https://spurthik.onrender.com/ · GitHub: https://github.com/spurtik0708

## Real-time layer
Original project: notebook ensemble model on Kaggle Bitcoin data.
Live demo: real BTC/USDT hourly candles (Binance public API, refreshes every minute),
24h/7-day moving averages, volatility, and an in-browser ensemble of trend,
momentum and linear-regression signals with a next-hour forecast.
Educational only — not financial advice.
Live backend (`live_app.py`, Render): retrains Spurthik's original model family
from utils.py — SVR linear/RBF, Linear Regression, Random Forest, KNN,
Decision Tree, ElasticNet (previous close -> next close) — on live Coinbase
BTC/USD hourly candles, chronological 80/20 backtest RMSE per model, ensemble
average next-hour prediction. LSTM stays in utils.py (too heavy for free live service).
Feature scaling added for SVR/ElasticNet stability.
