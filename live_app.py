"""Real-time layer using Spurthik's original model family (utils.py):
previous close -> next close, trained on live BTC/USD hourly candles.
Models: SVR linear, SVR RBF, Linear Regression, Random Forest, KNN,
Decision Tree, ElasticNet. LSTM excluded from live service (heavy);
it remains in utils.py. Educational only, not financial advice."""
import os, json, urllib.request
from flask import Flask, jsonify, send_from_directory
import numpy as np
from sklearn.svm import SVR
from sklearn.linear_model import LinearRegression, ElasticNet
from sklearn.ensemble import RandomForestRegressor
from sklearn.neighbors import KNeighborsRegressor
from sklearn import tree
from sklearn.metrics import mean_squared_error
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

app = Flask(__name__)
MODELS = lambda: {
 "SVR_linear": make_pipeline(StandardScaler(), SVR(kernel='linear', C=1e3)),
 "SVR_rbf": make_pipeline(StandardScaler(), SVR(kernel='rbf', C=1e3, gamma=0.1)),
 "linear_regression": LinearRegression(),
 "random_forests": RandomForestRegressor(n_estimators=10, random_state=0),
 "KNN": KNeighborsRegressor(n_neighbors=2),
 "DT": tree.DecisionTreeRegressor(random_state=0),
 "elastic_net": make_pipeline(StandardScaler(), ElasticNet(random_state=0)),
}
def candles(limit=500):
    req=urllib.request.Request("https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=3600",
        headers={"User-Agent":"bitcoin-prediction-live"})
    with urllib.request.urlopen(req, timeout=15) as r: data=json.load(r)
    data=sorted(data)[-limit:]  # [time, low, high, open, close, volume]
    return [float(k[4]) for k in data], [int(k[0])*1000 for k in data]

def predict_all(prices):
    X=np.array(prices[:-1]).reshape(-1,1); y=np.array(prices[1:])
    split=int(len(X)*0.8)  # chronological backtest (no shuffling future into past)
    out={}
    for name,model in MODELS().items():
        model.fit(X[:split],y[:split])
        pred_test=model.predict(X[split:])
        rmse=float(np.sqrt(mean_squared_error(y[split:],pred_test)))
        model.fit(X,y)
        nxt=float(model.predict([[prices[-1]]])[0])
        out[name]={"next_hour":round(nxt,2),"backtest_rmse":round(rmse,2)}
    # repeat-last-price baseline on same backtest window
    baseline_rmse=float(np.sqrt(mean_squared_error(y[split:],X[split:])))
    for v in out.values(): v["baseline_rmse"]=round(baseline_rmse,2)
    ensemble=sum(v["next_hour"] for v in out.values())/len(out)
    return out, round(ensemble,2)

@app.route("/")
def home(): return send_from_directory(".", "index.html")
@app.route("/api/predict")
def api():
    prices,times=candles()
    models,ensemble=predict_all(prices)
    return jsonify(symbol="BTC-USD",interval="1h",candles=len(prices),
      last_price=prices[-1],last_time_ms=times[-1],prices=prices[-168:],
      models=models,ensemble_next_hour=ensemble,
      note="Original model family from utils.py retrained on live candles. Educational only.")
@app.route("/health")
def health(): return jsonify(ok=True)
if __name__=="__main__":
    app.run(host="0.0.0.0",port=int(os.environ.get("PORT",5000)))
