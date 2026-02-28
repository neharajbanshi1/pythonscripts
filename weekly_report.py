import pandas as pd
from datetime import datetime

# Load cleaned data
print("Loading data...")
df = pd.read_csv('cleaned_sales_data.csv', encoding='latin-1')
df['Date'] = pd.to_datetime(df['Date'])

# Get the most recent week of data
df_sorted = df.sort_values('Date', ascending=False)
latest_date = df_sorted['Date'].max()
week_start = latest_date - pd.Timedelta(days=7)

week_data = df[(df['Date'] >= week_start) & (df['Date'] <= latest_date)]

# Calculate weekly metrics
total_revenue = week_data['Price'].sum()
total_orders = len(week_data)
avg_order_value = total_revenue / total_orders if total_orders > 0 else 0

# Get top products
top_products = week_data.groupby('Product')['Price'].sum().nlargest(5)

# Get top locations
top_locations = week_data.groupby('Customer_Location')['Price'].sum().nlargest(3)

# Generate report
report = f"""
{'='*60}
           WEEKLY SALES REPORT
{'='*60}
Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Week Period: {week_start.strftime('%Y-%m-%d')} to {latest_date.strftime('%Y-%m-%d')}

KEY METRICS:
-----------
Total Revenue:        NPR {total_revenue:,.2f}
Total Orders:         {total_orders}
Average Order Value:  NPR {avg_order_value:,.2f}

TOP 5 PRODUCTS BY REVENUE:
-------------------------
"""

for i, (product, revenue) in enumerate(top_products.items(), 1):
    report += f"{i}. {product:<30} NPR {revenue:>10,.2f}\n"

report += f"\nTOP 3 CUSTOMER LOCATIONS:\n"
report += "------------------------\n"

for i, (location, revenue) in enumerate(top_locations.items(), 1):
    report += f"{i}. {location:<20} NPR {revenue:>10,.2f}\n"

report += f"\n{'='*60}\n"

# Print report
print(report)

# Save report to file
filename = f'weekly_report_{datetime.now().strftime("%Y%m%d")}.txt'
with open(filename, 'w') as f:
    f.write(report)

print(f"✅ Report saved as: {filename}")