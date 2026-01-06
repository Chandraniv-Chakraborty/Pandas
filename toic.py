"""
1-how big is your dataset
2-what are the names of coluns

shape-no of rows&columns and columns- name of columns
"""
import pandas as pd

data = {
    "Name":['Ram','Shyam','Raju','Bheem','Kalia','Jaggu','Chuttki','Ben'],
    "Age": [10,20,30,40,50,60,70,80],
    "Salary": [50000, 60000 ,45000, 52000 , 66000, 78000, 10000 , 99000],
    "Performance score": [85 , 90 , 75 , 43 , 100 , 34 , 58 , 99]
}

df = pd.DataFrame(data)
print(df)
print(f'Shape:{df.shape}')
print(f"Columns Names: {df.columns}")