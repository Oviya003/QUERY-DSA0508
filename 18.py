import pandas as pd

# Data based on table in 
data = {
    'school': ['s001', 's002', 's003', 's001', 's002', 's004'],
    'class': ['V', 'V', 'VI', 'VI', 'V', 'VI'],
    'age': [12, 12, 13, 13, 14, 12]
}
df = pd.DataFrame(data)

# Split into groups by school and class 
grouped = df.groupby(['school', 'class'])

# Example: Display groups
for name, group in grouped:
    print(name)
    print(group)
