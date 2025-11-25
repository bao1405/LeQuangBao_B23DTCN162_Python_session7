import pandas as pd

# Tạo DataFrame
df1 = pd.DataFrame({'id': [1, 2, 3], 'name': ['An', 'Bình', 'Châu']})
df2 = pd.DataFrame({'id': [1, 2, 3], 'score': [8.5, 7.0, 6.5]})

# 1. merge theo id
merged_df = pd.merge(df1, df2, on='id')
print("Merged DataFrame:")
print(merged_df)
print()

# 2. concat thêm bảng age
df_age = pd.DataFrame({'age': [20, 21, 22]})

concatenated_df = pd.concat([merged_df, df_age], axis=1)
print("Concatenated DataFrame:")
print(concatenated_df)
    