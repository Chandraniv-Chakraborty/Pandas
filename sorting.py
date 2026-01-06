# sorting data in one columns sort_alues()
# df.sort_values(by="Column name" , True , inplace=True) #True->ascending

import pandas as pd

data = {
    "Name": ["Arun", " Varun" , "Tarun"],
    "Age": [28,34,22],
    "Salary": [10000 , 20000, 30000]
}

df = pd.DataFrame(data)

df.sort_values(by="Age",ascending=False,inplace = True )
print(df)