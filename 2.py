import pandas as pd

# Data based on job history table [cite: 43-54]
history_data = {
    'EMPLOYEE_ID': [102, 101, 101, 201, 114, 122, 200, 176, 176, 200]
}
df = pd.DataFrame(history_data)

# Count occurrences per employee and filter for those with 2 or more [cite: 41]
job_counts = df['EMPLOYEE_ID'].value_counts()
result = job_counts[job_counts >= 2].index.tolist()

print("Employee IDs with two or more past jobs:")
print(result)
