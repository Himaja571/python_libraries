import pandas as pd

data = {
    'Name': ['Amit', 'Ravi', 'Priya'],
    'Age': [21, 22, 20],
    'Marks': [85, 90, 95]
}

df = pd.DataFrame(data)

print(df.info())
print(df.describe())
print(df.shape)
print(df.columns)