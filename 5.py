import pandas as pd
url = 'titanic.csv'
df = pd.read_csv(url)
pd.set_option('display.max_columns', None)
med = df['Age'].median()
df['Age'] = df['Age'].fillna(med)
print(df.isna().sum())