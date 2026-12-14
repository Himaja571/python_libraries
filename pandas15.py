import pandas as pd

data = {
    'Name': ['Amit', 'Ravi', 'Priya'],
    'Marks': [85, 60, 95]
}

df = pd.DataFrame(data)

print(df.sort_values(by='Marks'))
print(df.sort_values(by='Marks', ascending=False))