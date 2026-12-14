import pandas as pd

data = {
    'Name': ['Amit', 'Ravi', 'Priya'],
    'Marks': [85, 60, 95]
}

df = pd.DataFrame(data)

df['Result'] = ['Pass', 'Pass', 'Pass']

print(df)