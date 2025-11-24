import pandas as pd
url = 'titanic.csv'
df = pd.read_csv(url)
pd.set_option('display.max_columns', None)
print(len(df[(df['Sex']=='female')&(df['Survived']==1)&(df['Pclass']==1)]))
print(len(df[(df['Age']<18)&(df['Parch']==0)]))