#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
df = pd.read_csv("C:/Users/emman/Downloads/customer_shopping_behavior.csv")
df
df.isnull().sum()
df['Review Rating'] = df.groupby('Category')['Review Rating'].transform(lambda x: x.fillna(x.median()))
df.isnull().sum()

df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(' ','_')
df = df.rename(columns = {'purchase_amount_(usd)' : 'purchase_amount'})
df['frequency_of_purchases'].head(20)

#Create a column age_group
labels = ['Young Adults', 'Adults', 'Middle-Aged', 'Senior']
df['age_group'] = pd.qcut(df['age'], q=4, labels=labels)
df['age_group'].head(10)

#Create column purchase_frequency_days
frequency_map = {
    'Fortnightly': 14,
     'Weekly': 7,
     'Bi-weekly': 14,
     'Monthly': 30,
     'Bi-Annually': 730,
     'Annually': 365,
     'Every 3 months': 91,
     'Every 6 months': 182,
     'Quarterly': 91
}
df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequency_map)
df[['purchase_frequency_days','frequency_of_purchases']].head(6)

df.columns
(df['promo_code_used'] == df['discount_applied']).all()

df = df.drop(columns = ['promo_code_used'])
df.columns

#%pip install psycopg2-binary

#Connect to PostGrelSQL
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

url = URL.create(
    drivername="postgresql+psycopg2",
    username='postgres',
    password=["DB_PASSWORD"],
    host='localhost',
    port=5432,
    database="customer_behavior"
)

engine = create_engine(url)


#Step 2: Load DataFrame into PostgreSQL
table_name = "customer" # choose any table name
database = "customer_behavior"
df.to_sql(table_name, engine, if_exists = "replace", index=False)

print(f"Data Successfully Loaded into Table '{table_name}' in database '{database}'.")


# In[ ]:




