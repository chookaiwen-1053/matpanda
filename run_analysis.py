# You can modify this file if you want
import pandas as pd
import matplotlib.pyplot as plt
from helpers import add_revenue
from helpers import get_top_products

# Load data
df = pd.read_csv('sales.csv')

# Add revenue column using the provided function
df = add_revenue(df)
df = df.rename(columns={'revenue': 'Total_revenue'})

# Save updated CSV
df.to_csv('sales_with_revenue.csv', index=False)

# Create and save a simple bar plot
plt.figure(figsize=(8, 5))
plt.bar(df['product'], df['revenue'])
plt.title('Revenue by Product')
plt.ylabel('Revenue ($)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('revenue_plot.png')

# Find the product with the highest revenue
top_products = get_top_products(df, 1)
print(f"Top products by revenue: {top_products}")


print("✅ Done! Check for sales_with_revenue.csv and revenue_plot.png")