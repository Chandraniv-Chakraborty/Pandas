import pandas as pd

data = {
    "Name":['Ram','None','Raju','Bheem','Kalia','Jaggu','Chuttki','Ben'],
    "Age": [10,None,30,40,50,60,70,80],
    "Salary": [50000, None ,45000, 52000 , 66000, 78000, 10000 , 99000],
    "Performance score": [85 , None , 75 , 43 , 100 , 34 , 58 , 99]
}

df = pd.DataFrame(data)

#fillna(value , inplace = True)
#df.fillna(0,inplace=True)
#print(df)

df["Age"].fillna(df["Age"].mean(),inplace = True)
print(df)