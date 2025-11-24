import pandas as pd
url = 'titanic.csv'
df = pd.read_csv(url)
pd.set_option('display.max_columns', None)
print(sum(df['Survived']==1))
print(342/891*100)