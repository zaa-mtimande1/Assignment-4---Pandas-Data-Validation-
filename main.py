import pandas as pd
from functools import partial

print("==== STEP 1: Load Data ====")
# Load CSV
csv_df = pd.read_csv("example.csv")
print("CSV Data:")
print(csv_df)

# Load JSON
json_df = pd.read_json("weather.json")
print("\nJSON Data:")
print(json_df)

print("\n==== STEP 2: Pandas Series with Custom Index ====")
series = pd.Series([10, 20, 30, 40], index=['a', 'b', 'c', 'd'])
print(series)

print("\n==== STEP 3: Pandas DataFrame with Specified Columns ====")
df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Age": [25, 30, 35, 40],
    "Email": ["alice@example.com", "bob@example.com", "charlie@example.com", "david@example.com"]
})
print(df)

print("\n==== STEP 4: Inspect DataFrame ====")
print("Data types:\n", df.dtypes)
print("\nHead:\n", df.head())
print("\nTail:\n", df.tail())
print("\nDescribe:\n", df.describe())

print("\n==== STEP 5: Data Slicing ====")
print("Rows 1-2:\n", df.iloc[1:3])
print("Name column:\n", df['Name'])
print("Age > 30:\n", df[df['Age'] > 30])

print("\n==== STEP 6: Data Cleaning ====")
# Add duplicate row using pd.concat
df_dup = pd.concat([df, pd.DataFrame([{"Name":"Alice","Age":25,"Email":"alice@example.com"}])], ignore_index=True)
print("With duplicate added:\n", df_dup)

print("Duplicated rows:\n", df_dup.duplicated())
print("Unique count:\n", df_dup.nunique())
df_no_dup = df_dup.drop_duplicates()
print("After dropping duplicates:\n", df_no_dup)

print("\n==== STEP 7: Type Conversion ====")
df_no_dup['Age'] = pd.to_numeric(df_no_dup['Age'], errors='coerce')
df_no_dup['signup_date'] = pd.to_datetime(csv_df.get('signup_date', pd.Series()), errors='coerce')
print(df_no_dup)

print("\n==== STEP 8: Default Values for Missing Data ====")
def default_age(x):
    return x if pd.notnull(x) else 18
df_no_dup['Age'] = df_no_dup['Age'].apply(default_age)
print(df_no_dup)

print("\n==== STEP 9: Using .pipe() ====")
def convert_types(df):
    df['Age'] = pd.to_numeric(df['Age'], errors='coerce')
    return df

def filter_age(df, min_age):
    return df[df['Age'] >= min_age]

# Pipeline
result = (df_no_dup
          .pipe(convert_types)
          .pipe(partial(filter_age, min_age=30)))

print("After pipeline:\n", result)
print("Data types after pipeline:\n", result.dtypes)
print("Null counts:\n", result.isnull().sum())