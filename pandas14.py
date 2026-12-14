import pandas as pd

data = {
    'Name': ['Amit', 'Ravi', 'Amit', 'Priya'],
    'Age': [21, 22, 21, 20]
}

df = pd.DataFrame(data)

print(df.drop_duplicates())