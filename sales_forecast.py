import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

try:
    # Load cleaned data
    print("Loading cleaned data...")
    df = pd.read_csv('cleaned_sales_data.csv', encoding='latin-1')
    print(f"Loaded {len(df)} rows")

    # Convert date to datetime
    df['Date'] = pd.to_datetime(df['Date'])

    # Group by date and calculate daily revenue
    print("Analyzing sales trends...")
    daily_sales = df.groupby('Date')['Price'].sum().reset_index()
    daily_sales.columns = ['Date', 'Revenue']
    print(f"Found {len(daily_sales)} unique days")

    # Create day numbers for regression
    daily_sales['Day_Number'] = range(len(daily_sales))

    # Prepare data for model
    X = daily_sales[['Day_Number']]
    y = daily_sales['Revenue']

    # Train linear regression model
    print("Building forecast model...")
    model = LinearRegression()
    model.fit(X, y)

    # Predict next 30 days
    future_days = np.array(range(len(daily_sales), len(daily_sales) + 30)).reshape(-1, 1)
    predictions = model.predict(future_days)

    # Calculate total predicted revenue
    print("\n=== SALES FORECAST ===")
    print(f"Historical period: {len(daily_sales)} days")
    print(f"Average daily revenue: NPR {y.mean():,.2f}")
    print(f"Predicted revenue for next 30 days: NPR {predictions.sum():,.2f}")
    print(f"Predicted average daily revenue: NPR {predictions.mean():,.2f}")

    # Create visualization
    print("\nCreating chart...")
    plt.figure(figsize=(12, 6))
    plt.plot(daily_sales['Day_Number'], y, label='Actual Sales', color='blue', linewidth=2)
    plt.plot(future_days, predictions, label='Forecast', color='red', linestyle='--', linewidth=2)
    plt.xlabel('Days')
    plt.ylabel('Revenue (NPR)')
    plt.title('Sales Forecast - Next 30 Days')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig('sales_forecast.png', dpi=300, bbox_inches='tight')
    print("Chart saved as 'sales_forecast.png'")
    
    print("\nDone! Press Enter to exit...")
    input()

except Exception as e:
    print(f"ERROR: {e}")
    input()