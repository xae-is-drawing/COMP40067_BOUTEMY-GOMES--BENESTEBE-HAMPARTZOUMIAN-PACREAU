














import pandas as pd


df = pd.read_csv("cleaned-world-data.csv", encoding='utf-8')
print(df.shape)
print(df.dtypes)

df=df.drop(labels="Country", axis=1) 

print(df.describe().T[['mean', '50%', 'std']])
print(df.describe().T[['min', 'max']])
