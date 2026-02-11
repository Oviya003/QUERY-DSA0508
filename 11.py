import pandas as pd
import numpy as np

# 1. Create a dataframe of ten rows, four columns with random values [cite: 108]
df = pd.DataFrame(np.random.randn(10, 4), columns=list('ABCD'))

# 2. Convert some values to nan values (using valid indices 0-3 for 4 columns) [cite: 108]
df.iloc[0, 2] = np.nan
df.iloc[3, 3] = np.nan
df.iloc[4, 1] = np.nan
df.iloc[9, 0] = np.nan

# 3. Highlight the nan values using 'color' instead of 'null_color' 
# Note: null_color was deprecated and replaced by color in newer Pandas versions
styled_df = df.style.highlight_null(color='red')

# 4. Save to HTML to view the colors 
output_file = "q11_nan_highlight.html"
with open(output_file, "w") as f:
    f.write(styled_df.to_html())

print(f"Success! Open '{output_file}' in your browser to see the red NaN highlights.")
print("\nData values for verification:")
print(df)
