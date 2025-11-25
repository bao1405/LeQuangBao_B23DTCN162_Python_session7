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

# 1. apply(): tạo age_group
df_apply = df.copy()
df_apply['age_group'] = df_apply['age'].apply(lambda x: "Young" if x <= 20 else "Adult")
print("DataFrame sau khi apply():")
print(df_apply)
print()

# 2. map(): score thành nhãn
df_map = df.copy()
mapping = {8.5: "Excellent", 7.0: "Good", 6.5: "Average"}
df_map['score_level'] = df_map['score'].map(mapping)
print("DataFrame sau khi map():")
print(df_map)
print()

# 3. astype(): chuyển score sang int
df_astype = df.copy()
df_astype['score'] = df_astype['score'].astype(int)
print("DataFrame sau khi astype():")
print(df_astype)
print()

# 4. replace(): đổi Bình → Bình (Updated)
df_replace = df.copy()
df_replace['name'] = df_replace['name'].replace("Bình", "Bình (Updated)")
print("DataFrame sau khi replace():")
print(df_replace)
