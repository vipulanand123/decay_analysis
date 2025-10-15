import pandas as pd

df = pd.read_csv('test_total_decay.csv', index_col=False)
df['total_decay'] = df['straddle'] - df['straddle'].shift(1)
df['total_decay'] = df['total_decay'].fillna(0)
print(abs(sum(df['total_decay'])))
# print(df)


