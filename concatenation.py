"""
vertically (row wise)
horizontally(column wise)

pd.concate([df1,df2],axis=0,ignore_index=True)

"""
#vertically
import pandas as pd

df_region1 = pd.DataFrame({
    'CustomerID':[1,2],
    'Name': ['Gopal','Raju']
})
df_region2 = pd.DataFrame({
    'CustomerID':[3,4],
    'Name': ['Shyam','Baburao']
})

df_concat = pd.concat([df_region1,df_region2] , ignore_index = True)
print(df_concat)

#Horizontally
df_concat = pd.concat([df_region1,df_region2] ,axis=1, ignore_index = True)
print(df_concat)