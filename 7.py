import pandas as pd
url = 'titanic.csv'
df = pd.read_csv(url)
pd.set_option('display.max_columns', None)
print(df[df['Survived']==1]['Age'].mean())
print(df[df['Survived']==0]['Age'].mean())