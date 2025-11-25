import psycopg2  # PostgreSQL connector for Python

# Step 1: Connect to the database
conn = psycopg2.connect(
    host="localhost",
    database="students_db",   # Your database name
    user="postgres",          # Default PostgreSQL username
    password="rafeh123"       # Your password
)

# Step 2: Create a cursor (to execute SQL commands)
cur = conn.cursor()

# Step 3: Fetch data from the students table
cur.execute("SELECT * FROM students where name='Rafeh';")

# Step 4: Get all rows
rows = cur.fetchall()

# Step 5: Display the data
print("\nStudent Records from Database:\n")
for row in rows:
    print(row)

# Step 6: Close the connection
cur.close()
conn.close()
