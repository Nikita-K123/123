import pandas as pd
data = pd.read_csv('winemag-data-130k-v2.csv')
mask=((data['price'] > 10000) & (data['country']=='US'))
print(data.mask)