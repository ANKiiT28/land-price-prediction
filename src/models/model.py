from sklearn.linear_model import LinearRegression

class LandPriceModel:
    def __init__(self, model='linear_regression'):
        if model == 'linear_regression':
            self.model = LinearRegression()
        else:
            raise ValueError(f"Model '{model}' is not supported.")

    def train(self, X, y):
        self.model.fit(X, y)

    def predict(self, X):
        return self.model.predict(X)