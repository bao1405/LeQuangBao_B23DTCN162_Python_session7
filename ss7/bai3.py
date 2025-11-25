import pandas as pd

# Dữ liệu ban đầu
name = ['An', 'Bình', 'Châu', 'Dũng']
age = [20, None, 22, 20]
score = [8.5, None, 6.5, 9.0]

df = pd.DataFrame({
    'name': name,
    'age': age,
    'score': score
})

# 1. Kiểm tra dữ liệu thiếu
print("Dữ liệu thiếu kiểm tra bằng isna():")
print(df.isna())
print()

# 2. Thay thế NaN trong cột age bằng giá trị trung bình
mean_age = df['age'].mean()
df_fill = df.copy()
df_fill['age'] = df_fill['age'].fillna(mean_age)

print("DataFrame sau khi thay thế NaN bằng fillna():")
print(df_fill)
print()

# 3. Loại bỏ các dòng chứa NaN
df_drop = df.dropna()

print("DataFrame sau khi loại bỏ NaN bằng dropna():")
print(df_drop)
