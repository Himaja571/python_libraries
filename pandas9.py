import pandas as pd

data = {
    'Name': ['Amit', 'Ravi', 'Priya'],
    'Age': [21, 22, 20],
    'Marks': [85, 90, 95]
}

df = pd.DataFrame(data)

print(df.loc[0])
print(df.iloc[1])
print(df.loc[0, 'Name'])
print(df.iloc[1, 2])