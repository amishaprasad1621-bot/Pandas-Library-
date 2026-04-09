#!/usr/bin/env python
# coding: utf-8

# In[3]:


df.head(10)


# ##Qestion 1
# A. Display the first 10 rows

# In[2]:


import pandas as pd 
df = pd.read_csv("Advanced_pandas_sales_dataset.csv")
df.head()


# #B.Display the dataset structure using info() 

# In[4]:


df.info()


# #c. Find the number of rows and columns

# In[5]:


print(df.shape)


# #Identify the data types of each column

# In[6]:


print(df.dtypes)


# #Q2: Sales Filtering Analysis
# A. Orders where Sales > 3500

# In[7]:


high_sales = df[df['Sales'] > 3500]
print(high_sales)


# #B. Orders where Region = "East" and Sales > 2500

# In[9]:


east_high_sales = df[(df['Region'] == 'East') & (df['Sales'] > 2500)]
print(east_high_sales)


# #Insight: High-value orders help identify key transactions that drive revenue. 
# #Filtering by region allows us to pinpoint high-performance geographic areas.

# #Q3: Customer Purchase Analysis

# In[21]:


top_5_customers = df.groupby('Customer')['Sales'].sum().sort_values(ascending=False).head(5)
print(top_5_customers)


# #Q4: Regional Sales Performance

# In[23]:


regional_sales = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
print(regional_sales)


# In[26]:


highest_region = regional_sales.idxmax()
print(highest_region)


# #Q5: Product Performance Analysis

# In[30]:


product_quantity = df.groupby('Product')['Quantity'].sum().sort_values(ascending=False)
print(product_quantity)


# In[32]:


most_popular = product_quantity.idxmax()
print(most_popular)


# #Q6: Multi-Level Grouping

# In[39]:


region_category_sales = df.groupby(['Region', 'Category'])['Sales'].sum().reset_index()
print("Total Sales by Region and Category:")
print(region_category_sales)


# #Q7: Pivot Table Creation

# In[41]:


pivot_table = df.pivot_table(index='Region', columns='Product', values='Sales', aggfunc='sum')
print(pivot_table)


# #Assuming 'Laptop' is a product name in the dataset:

# In[43]:


top_laptop_region = pivot_table['Laptop'].idxmax()
print(top_laptop_region)


# #Q8: Profitability Analysis

# In[46]:


avg_profit = df.groupby('Category')['Profit'].mean().sort_values(ascending=False)
print(avg_profit)


# In[48]:


most_profitable_cat = avg_profit.idxmax()
print(most_profitable_cat)


# #Q9: Discount Impact Study

# In[50]:


discount_profit = df.groupby('Discount')['Profit'].mean()
print(discount_profit)


# #Observation: Check if profit decreases as discount increases.
# 
# #Usually, higher discounts lead to lower profit margins. 

# #Q10: End-to-End Data Wrangling Task

# In[53]:


wrangled_data = df[df['Sales'] > 3000].groupby(['Region', 'Product'])['Sales'].sum().unstack()
print(wrangled_data)


# #Business Insight: This highlights big-ticket items across different regions, 
# 
# #helping the business focus inventory on high-value products where they sell most.

# In[ ]:




