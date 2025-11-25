import os
import json
import pandas as pd

log_folder = "logs/"
results = []

# Duyệt tất cả file trong thư mục logs/
for filename in os.listdir(log_folder):
    if filename.endswith(".json"):
        filepath = os.path.join(log_folder, filename)

        # Lấy ngày từ tên file
        date_str = filename.replace("log_", "").replace(".json", "")
        date = pd.to_datetime(date_str)

        # Đọc nội dung JSON
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Lưu kết quả
        results.append({
            "date": date,
            "user": data.get("user"),
            "action": data.get("action"),
            "duration": data.get("duration")
        })

# Tạo DataFrame
df = pd.DataFrame(results)

# Tính tổng duration theo ngày
report = df.groupby("date")["duration"].sum()

# In ra màn hình
for d, total in report.items():
    print(f"Date: {d.date()}, Total Duration: {total}")

# Xuất ra CSV
report.to_csv("report.csv", header=["total_duration"])