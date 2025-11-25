import pandas as pd

# Tạo Series từ list 1→5
series = pd.Series([1, 2, 3, 4, 5])
print("Series:")
print(series)
print()

# Tạo DataFrame
name = ['An', 'Bình', 'Châu', 'Dũng']
score = [8.5, 7.0, 6.5, 9.0]

df = pd.DataFrame({
    'name': name,
    'score': score
})

# info()
print("DataFrame info:")
df.info()
print()

# describe()
print("DataFrame describe:")
print(df.describe())
