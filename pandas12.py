import pandas as pd

data = {
    'Name': ['Amit', 'Ravi', 'Priya'],
    'Age': [21, 22, 20],
    'Marks': [85, 90, 95]
}

df = pd.DataFrame(data)

df = df.drop('Age', axis=1)

print(df)