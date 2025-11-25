import psycopg2
import pandas as pd

# Step 1: Connect to the database
conn = psycopg2.connect(
    host="localhost",
    database="students_db",
    user="postgres",
    password="rafeh123"  # <-- your password
)

# Step 2: Fetch data into pandas DataFrame
query = "SELECT * FROM students;"
df = pd.read_sql(query, conn)

# Step 3: Display original data
print("\nOriginal Data:\n")
print(df)

# Step 4: Calculate total marks
df["Total"] = df["math"] + df["physics"] + df["computer"]

# Step 5: Find Top 3 students
top3 = df.nlargest(3, "Total")

# Step 6: Display results
print("\nWith Total Marks:\n")
print(df)
print("\nTop 3 Students:\n")
print(top3)

# Step 7: Save results to CSV
df.to_csv("students_results.csv", index=False)
print("\nData saved to students_results.csv")

# Step 8: Close connection
conn.close()
