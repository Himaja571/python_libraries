import pandas as pd

data = {
    'Name': ['Amit', 'Ravi', 'Priya', 'Sneha', 'Rahul'],
    'Age': [21, 22, 20, 23, 24],
    'Marks': [85, 90, 95, 80, 88]
}

df = pd.DataFrame(data)

print("First two rows:")
print(df.head(2))

print("Last two rows:")
print(df.tail(2))