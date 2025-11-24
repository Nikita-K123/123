import pandas as pd
url = 'titanic.csv'
df = pd.read_csv(url)
pd.set_option('display.max_columns', None)
df['FamilySize']=df['SibSp']+df['Parch']+1
print(df.iloc[14]['FamilySize'])