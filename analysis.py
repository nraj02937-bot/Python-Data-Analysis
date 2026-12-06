# Module 04 - Python Data Analysis Application
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import requests

# 1. DATASET LOADING - REST API se data lena
print("1. Fetching data from API...")
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
data = response.json()
df = pd.DataFrame(data)
print(f"Total Records: {len(df)}")

# 2. DATA CLEANING
print("\n2. Cleaning Data...")
df = df.dropna()
df['name'] = df['name'].str.strip()
print(df[['name','email','address']].head())

# 3. ANALYSIS with NumPy & Pandas
print("\n3. Analysis...")
print(df.describe())
print("\nCity wise count:")
print(df['address'].apply(lambda x: x['city']).value_counts())

# 4. VISUALIZATION
plt.figure(figsize=(8,5))
sns.countplot(y=df['address'].apply(lambda x: x['city']))
plt.title("Users by City - Data Analysis")
plt.tight_layout()
plt.show()

print("\nReport Generated Successfully!")