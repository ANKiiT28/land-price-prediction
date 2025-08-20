import pandas as pd
from data.load_data import load_data
from models.model import LandPriceModel
from utils.helpers import calculate_metrics, plot_results

# Test reading the CSV file
data = pd.read_csv(r'e:/code/Python2.0/PROJECT/land-price-prediction/src/data/land_prices.csv')
print(data.head())

def main():
    # Load the dataset
    data = load_data(r'e:/code/Python2.0/PROJECT/land-price-prediction/src/data/land_prices.csv')

    # Separate features and target variable
    X = data[['Area']]
    y = data['Price']

    # Initialize the model with the required argument
    model = LandPriceModel(model='linear_regression')  # Replace 'linear_regression' with the appropriate model name

    # Train the model
    model.train(X, y)

    # Make predictions
    predictions = model.predict(X)

    # Calculate metrics
    metrics = calculate_metrics(y, predictions)
    print(metrics)

    # Plot results
    plot_results(y, predictions)

if __name__ == "__main__":
    main()