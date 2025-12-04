import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set visualization style
sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (12, 6) # Increased figure size for better visibility

# --- Step 1: Load the Dataset with ALL fixes ---
try:
    # 1. encoding='latin-1' (Fixes UnicodeDecodeError)
    # 2. sep=',' (Default, but good to explicitly state. If it fails, try sep=';' or sep='\t')
    # 3. on_bad_lines='skip' (Fixes ParserError by ignoring messy rows)
    df = pd.read_csv('saless.csv', encoding='latin-1', sep=',', on_bad_lines='skip')
    print("Dataset loaded successfully.")
except FileNotFoundError:
    print("Error: 'saless.csv' not found. Please ensure the file is in the correct directory.")
    exit()

# Print initial info
print("\n--- Initial Dataset Info ---")
print(df.head())
print(df.info())

# --- Step 2: Data Preparation (Using the correct column names) ---
# Fix 1: Use 'Order_Date' (not 'Date')
# Fix 2: Use dayfirst=True to handle DD/MM/YYYY format (Fixes ValueError)
df['Order_Date'] = pd.to_datetime(df['Order_Date'], dayfirst=True)

# Extract month and year for time-series analysis
df['YearMonth'] = df['Order_Date'].dt.to_period('M')

# --- Step 3: Sales Analysis and Visualization ---

## 📈 1. Monthly Sales Trend
print("\n--- Monthly Sales Trend Analysis ---")
monthly_sales = df.groupby('YearMonth')['Sales'].sum().reset_index()
monthly_sales['YearMonth'] = monthly_sales['YearMonth'].astype(str)

plt.figure(figsize=(15, 6))
sns.lineplot(x='YearMonth', y='Sales', data=monthly_sales, marker='o', color='skyblue')
plt.title('Monthly Total Sales Trend (Order Date)')
plt.xlabel('Month-Year')
plt.ylabel('Total Sales ($)')
plt.xticks(rotation=60)
plt.tight_layout()
plt.show()

## 🗺️ 2. Sales by Region
print("\n--- Sales by Region Analysis ---")
regional_sales = df.groupby('Region')['Sales'].sum().sort_values(ascending=False).reset_index()

plt.figure(figsize=(10, 5))
sns.barplot(x='Region', y='Sales', data=regional_sales, palette='viridis')
plt.title('Total Sales by Region')
plt.xlabel('Region')
plt.ylabel('Total Sales ($)')
plt.show()



## 🛍️ 3. Top 10 Products by Sales
print("\n--- Top 10 Products by Sales Analysis ---")
# Fix: Use 'Product_Name' instead of 'Product'. Changed to Top 10 for better view.
product_sales = df.groupby('Product_Name')['Sales'].sum().nlargest(10).reset_index()

plt.figure(figsize=(12, 7))
sns.barplot(x='Product_Name', y='Sales', data=product_sales, palette='magma')
plt.title('Top 10 Products by Total Sales')
plt.xlabel('Product Name')
plt.ylabel('Total Sales ($)')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()



## 📊 4. Sales by Category
print("\n--- Sales by Category Analysis ---")
# Added visualization using the 'Category' column found in your data
category_sales = df.groupby('Category')['Sales'].sum().sort_values(ascending=False).reset_index()

plt.figure(figsize=(8, 6))
sns.pie(data=category_sales, x='Sales', labels='Category', autopct='%1.1f%%', startangle=90, colors=sns.color_palette('pastel'))
plt.title('Sales Distribution by Category')
plt.ylabel('') # Hide the y-label for the pie chart
plt.tight_layout()
plt.show()