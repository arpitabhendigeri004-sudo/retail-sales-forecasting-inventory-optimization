from sklearn.ensemble import RandomForestRegressor
from statsmodels.tsa.arima.model import ARIMA

def train_rf(X, y):
    model = RandomForestRegressor(n_estimators=100)
    model.fit(X, y)
    return model

def train_arima(series):
    model = ARIMA(series, order=(5,1,0))
    model_fit = model.fit()
    return model_fit