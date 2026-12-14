import pandas as pd

data = {
    'Name': ['Amit', 'Ravi', 'Priya', 'Sneha'],
    'Age': [21, 22, 20, 23],
    'Marks': [85, 65, 95, 75]
}

df = pd.DataFrame(data)

result = df[df['Marks'] > 80]

print(result)