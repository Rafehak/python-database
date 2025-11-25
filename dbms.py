import pandas as pd

# Simulate database table with Pandas
students_data = [
    {"name":"Ali","class":"A","math":78,"physics":82,"computer":90},
    {"name":"Hassan","class":"B","math":65,"physics":0,"computer":88},
    {"name":"Sara","class":"A","math":92,"physics":95,"computer":96},
    {"name":"Umer","class":"B","math":55,"physics":60,"computer":70},
    {"name":"Waleed","class":"A","math":80,"physics":85,"computer":0}
]

df = pd.DataFrame(students_data)

# Calculate total
df['Total'] = df['math'] + df['physics'] + df['computer']

# Top 3 students
top3 = df.nlargest(3, 'Total')
print("Top 3 students:\n", top3)

# Top student per class
top_per_class = df.loc[df.groupby('class')['Total'].idxmax()]
print("\nTop student per class:\n", top_per_class)
