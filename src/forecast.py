def forecast_rf(model, X):
    return model.predict(X)

def forecast_arima(model, steps):
    return model.forecast(steps=steps)