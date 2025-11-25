import pandas as pd

# Step 1: Load the CSV file
df = pd.read_csv("students.csv")
print("Original Data:\n", df)

# Step 2: Clean missing data (replace NaN with 0)
df_clean = df.fillna(0)
print("\nCleaned Data:\n", df_clean)

# Step 3: Calculate Total Marks
df_clean['Total'] = df_clean['Math'] + df_clean['Physics'] + df_clean['Computer']
print("\nWith Total Marks:\n", df_clean)

# Step 4: Find Top 3 Students
top3 = df_clean.nlargest(3, 'Total')
print("\nTop 3 Students:\n", top3)

# Step 5: Export cleaned data
df_clean.to_csv("cleaned_students.csv", index=False)
print("\nCleaned data saved to cleaned_students.csv")
