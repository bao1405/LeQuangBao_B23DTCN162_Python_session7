import pandas as pd

# Dữ liệu ban đầu
name = ['An', 'Bình', 'Châu', 'Dũng']
age = [20, 21, 22, 20]
score = [8.5, 7.0, 6.5, 9.0]

df = pd.DataFrame({
    'name': name,
    'age': age,
    'score': score
})

# Groupby theo age và tính mean, min, max
df_group = df.groupby('age').agg(
    mean_score=('score', 'mean'),
    min_score=('score', 'min'),
    max_score=('score', 'max')
).reset_index()

print("Groupby age:")
print(df_group)
