import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
# --- 1. Synthetic Data Generation ---
np.random.seed(42)  # for reproducibility
# Generate synthetic data representing customer purchases
num_customers = 500
num_products = 10
customers = np.random.randint(1, num_customers + 1, size=1000)
products = np.random.randint(1, num_products + 1, size=1000)
df = pd.DataFrame({'CustomerID': customers, 'ProductID': products})
# Add some realistic noise to simulate co-purchase patterns
df['PurchaseAmount'] = np.random.randint(10, 100, size=1000)
df['PurchaseDate'] = pd.to_datetime(['2023-10-26'] * 1000) + pd.to_timedelta(np.random.randint(0, 30, size=1000), unit='D')
# --- 2. Data Cleaning and Preparation ---
# (In a real-world scenario, this would involve handling missing values, outliers, etc.)
# For this synthetic data, we assume data is clean.
# --- 3. Analysis: Product Affinity ---
# Create a pivot table to show co-purchase patterns
product_affinity = pd.pivot_table(df, values='PurchaseAmount', index='CustomerID', columns='ProductID', aggfunc='sum', fill_value=0)
# --- 4. Visualization: Heatmap of Product Affinity ---
plt.figure(figsize=(10, 8))
sns.heatmap(product_affinity, annot=False, cmap="YlGnBu", fmt=".0f")
plt.title('Product Affinity Heatmap')
plt.xlabel('Product ID')
plt.ylabel('Customer ID')
plt.tight_layout()
# Save the heatmap
output_filename = 'product_affinity_heatmap.png'
plt.savefig(output_filename)
print(f"Plot saved to {output_filename}")
# --- 5. Customer Segmentation (Simplified Example) ---
#  In a real-world scenario, more sophisticated clustering techniques (e.g., K-means) would be used.
# Here, we just illustrate a simple segmentation based on total spending.
customer_total_spending = product_affinity.sum(axis=1)
customer_segments = pd.qcut(customer_total_spending, q=3, labels=['Low', 'Medium', 'High'])
print("\nCustomer Segmentation based on total spending:\n", customer_segments.value_counts())
# --- 6. Further Analysis (Not implemented here for brevity) ---
#  Further analysis could involve:
#  - More advanced clustering techniques (e.g., K-means, hierarchical clustering)
#  - Association rule mining (e.g., Apriori algorithm) to identify frequent co-purchase patterns
#  - Market basket analysis to understand customer purchasing behavior
#  - Building predictive models to forecast future sales and customer behavior.