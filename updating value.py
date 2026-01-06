import pandas as pd

data = {
    "Name":['Ram','Shyam','Raju','Bheem','Kalia','Jaggu','Chuttki','Ben'],
    "Age": [10,20,30,40,50,60,70,80],
    "Salary": [50000, 60000 ,45000, 52000 , 66000, 78000, 10000 , 99000],
    "Performance score": [85 , 90 , 75 , 43 , 100 , 34 , 58 , 99]
}

df = pd.DataFrame(data)
print(df)

#.loc[]
# df.loc[row index , "Column name", ] = new value
#df.loc[0, "Salary"] = 55000
#print(df)


# increasing value by 5%
df["Salary"] = df["Salary"]*0.05
print(df)