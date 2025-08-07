import pandas as pd
import matplotlib.pyplot as plt

# بارگذاری داده‌ها
df = pd.read_csv('Bike_Sales_Sort_Lab_4_1_2.csv')
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True, errors='coerce')
df['Country'] = df['Country'].str.strip().str.lower()
df['State'] = df['State'].str.strip().str.lower()
df['Age_Group'] = df['Age_Group'].str.strip().str.lower()

# --------------------------
# نمودار 1: تعداد کل خرید در هر گروه سنی
age_group_counts = df['Age_Group'].value_counts()
age_group_counts.plot(kind='bar', title='Total Purchases by Age Group', figsize=(6, 4))
plt.xlabel('Age Group')
plt.ylabel('Number of Purchases')
plt.tight_layout()
plt.show()

# --------------------------
# نمودار 2: میانگین سود در هر کشور
avg_profit_by_country = df.groupby('Country')['Profit'].mean().sort_values(ascending=False)
avg_profit_by_country.head(10).plot(kind='bar', title='Average Profit by Country', figsize=(8, 4))
plt.xlabel('Country')
plt.ylabel('Average Profit')
plt.tight_layout()
plt.show()

# --------------------------
# نمودار 3: فروش ماهانه در سال‌های مختلف
df['YearMonth'] = df['Date'].dt.to_period('M')
monthly_sales = df.groupby('YearMonth')['Revenue'].sum()
monthly_sales.tail(24).plot(kind='line', title='Monthly Revenue (Last 2 Years)', figsize=(10, 4))
plt.xlabel('Month')
plt.ylabel('Revenue')
plt.tight_layout()
plt.show()

# --------------------------
# نمودار 4: پرفروش‌ترین محصولات
top_products = df['Product'].value_counts().head(10)
top_products.plot(kind='barh', title='Top 10 Best Selling Products', figsize=(8, 5))
plt.xlabel('Number of Sales')
plt.ylabel('Product')
plt.tight_layout()
plt.show()

# --------------------------
# نمودار 5 (جدید): توزیع خرید بر اساس گروه سنی (نمودار دایره‌ای)
age_group_counts = df['Age_Group'].value_counts()
age_group_counts.plot(kind='pie', autopct='%1.1f%%', startangle=90, title='Purchases by Age Group', figsize=(6, 6))
plt.ylabel('')  # حذف لیبل y اضافی
plt.tight_layout()
plt.show()

