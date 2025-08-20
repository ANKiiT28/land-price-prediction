import pandas as pd

def load_data(source):
    data = pd.read_csv(source)
    data.ffill(inplace=True)  # Use ffill() instead of fillna(method='ffill')
    return data
    