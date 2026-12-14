import pandas as pd

data = {
    'Name': ['Amit', 'Ravi', 'Priya', 'Sneha'],
    'Age': [21, None, 20, 23],
    'Marks': [85, 90, None, 80]
}

df = pd.DataFrame(data)

print(df.isnull())

df['Age'] = df['Age'].fillna(df['Age'].mean())

print(df)