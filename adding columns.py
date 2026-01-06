import pandas as pd

data = {
    "Name":['Ram','Shyam','Raju','Bheem','Kalia','Jaggu','Chuttki','Ben'],
    "Age": [10,20,30,40,50,60,70,80],
    "Salary": [50000, 60000 ,45000, 52000 , 66000, 78000, 10000 , 99000],
    "Performance score": [85 , 90 , 75 , 43 , 100 , 34 , 58 , 99]
}

df = pd.DataFrame(data)

# using square brackets
# df["Column Name"] = some data
print(df)

df["Bonus"] = df["Salary"] * 0.1

print (df)

#using insert() method
# df.insert(loc , "column name" , some data)
df.insert(0,"Employee ID", [10,20,30,40,50,60,70,80])