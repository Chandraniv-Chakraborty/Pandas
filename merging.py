#pd.merge(df1,df2, on="Column Name", how="Type of join")
import pandas as pd

df_customers = pd.DataFrame({
    'CustomerID':[1,2,3],
    'Name': ['Ramesh','Suresh','Kalpesh']
})

df_orders = pd.DataFrame({
    'CustomerID': [1,2,4],
    'OrderAmount': [250 , 450,350]
})

df_merged = pd.merge(df_customers,df_orders, on ="CustomerID", how="inner")
print(df_merged)

df_merged = pd.merge(df_customers,df_orders, on ="CustomerID", how="outer")
print(df_merged)

df_merged = pd.merge(df_customers,df_orders, on ="CustomerID", how="left")
print(df_merged)

df_merged = pd.merge(df_customers,df_orders, on ="CustomerID", how="right")
print(df_merged)

"""
for cross join
1df = n rows
2df = m rows
output = m*n rows
"""
