import pandas as pd

# Tạo DataFrame
df = pd.DataFrame({
    'date': ['2023-01-01', '2023-02-01', '2023-03-01'],
    'name': ['An', 'Bình', 'Châu']
})

# Chuyển cột date sang datetime
df['date'] = pd.to_datetime(df['date'])

print("Date converted to datetime:")
print(df)

# Trích xuất Year
print("\nExtracted Year:")
print(df['date'].dt.year)

# Chuyển name sang category
df['name'] = df['name'].astype('category')

print("\nCategory Type for name:")
print(df['name'])
print("\nCategories:", df['name'].cat.categories)
