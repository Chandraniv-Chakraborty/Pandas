import pandas as pd

data = {
    "Name":['Ram','Shyam','Raju','Bheem','Kalia','Jaggu','Chuttki','Ben'],
    "Age": [10,20,30,40,50,60,70,80],
    "Salary": [50000, 60000 ,45000, 52000 , 66000, 78000, 10000 , 99000],
    "Performance score": [85 , 90 , 75 , 43 , 100 , 34 , 58 , 99]
}

df = pd.DataFrame(data)

#high_salary = df[df['Salary']>50000]
#print(high_salary)

#filtering rows sal>50k and age>30
filtered = df[(df['Salary']>50000) & (df["Age"]>30)]
print(filtered)

# using or condition 
filtered_or = df[(df['Salary']>50000) | (df["Age"]>30)]
print(filtered_or)