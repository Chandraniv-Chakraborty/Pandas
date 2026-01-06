#head() and tail()
#head(n)-first n rows / default first 5 row
#tail(n)- last n rows / default last 5 rows

import pandas as pd
df = pd.read_json("sample_Data.json")
print(df.head(10))

print("Display 10 rows of first")

print(df.tail(10))

print("Display 10 rows of last")