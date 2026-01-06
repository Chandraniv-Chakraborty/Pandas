import pandas as pd

data = {
    "Name":['Ram','Shyam','Raju'],
    "Age":[10,20,30],
    "City":['Nagpur','Mumbai','Delhi']
}

df = pd.DataFrame(data)
print("Displaying the info of dataset")
print (df.info())
