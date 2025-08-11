import pandas as pd
df=pd.read_csv('diabetes.csv')
print(df.info())
print(df.shape)
df.isnull().sum()
print(df)