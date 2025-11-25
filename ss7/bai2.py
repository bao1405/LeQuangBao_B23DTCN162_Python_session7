import pandas as pd

# Dữ liệu ban đầu
name = ['An', 'Bình', 'Châu', 'Dũng']
age = [20, 21, 22, 20]
score = [8.5, 7.0, 6.5, 9.0]

# Tạo DataFrame
df = pd.DataFrame({
    'name': name,
    'age': age,
    'score': score
})

# 1. Lọc bằng loc[]: score ≥ 8
df_loc = df.loc[df['score'] >= 8]
print("DataFrame filtered by loc[]:")
print(df_loc)
print()

# 2. Lấy cột age bằng iloc[]
df_iloc = df.iloc[:, [1]]
print("DataFrame filtered by iloc[]:")
print(df_iloc)
print()

# 3. Lọc bằng query(): score > 7 và age < 23
df_query = df.query("score > 7 and age < 23")
print("DataFrame filtered by query():")
print(df_query)
