

import pandas as pd


df = pd.read_csv("cleaned-world-data.csv", encoding='utf-8')
print(df.shape)
print(df.dtypes)

# Convert text columns like '$1,234' or '48.9%' into numbers
def to_number(col):
    return pd.to_numeric(
        col.astype(str)
           .str.replace('$', '', regex=False)
           .str.replace('%', '', regex=False)
           .str.replace(',', '', regex=False)
           .str.strip(),
        errors='coerce')

identity_cols = ['Country', 'Abbreviation', 'Capital/Major City', 'Largest city',
                 'Calling Code', 'Currency-Code', 'Official language']
num_cols = [c for c in df.columns if c not in identity_cols]
for c in num_cols:
    df[c] = to_number(df[c])

# Summary statistics + missing values
print(df[num_cols].describe().T[['mean', '50%', 'std', 'min', 'max']])
missing = df[num_cols].isna().mean().sort_values(ascending=False) * 100
print(missing[missing > 0])