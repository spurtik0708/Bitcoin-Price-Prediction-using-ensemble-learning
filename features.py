"""BTC feature engineering: returns, rolling means, volatility."""
def add_features(df):
    df=df.copy(); df['return']=df['Close'].pct_change()
    for w in (7,30): df[f'ma{w}']=df['Close'].rolling(w).mean()
    df['volatility']=df['return'].rolling(30).std(); return df.dropna()
