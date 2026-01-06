import pandas as pd

#read data from csv file into a dataframe
df=pd.read_csv("sales_data_sample.csv",encoding="latin1")

print(df)

df=pd.read_excel("SampleSuperstore.xlsx")
print(df)

df=pd.read_json("sample_data.json")
print(df)

#gcsfs -> if data is stored in cloud , directly read from cloud