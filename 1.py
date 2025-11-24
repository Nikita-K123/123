import pandas as pd
url = 'titanic.csv'
df = pd.read_csv(url)
pd.set_option('display.max_columns', None)
print(len(df))
print(df['Age'].isnull().sum())