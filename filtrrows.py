import pandas as pd
df=pd.read_csv("students.csv")
print("Oringal data \n",df)
#clean rafeh
df_clean= df.fillna(0)
print("Clean data",df_clean )
df_clean['Total']=df_clean['math'] + df_clean['physics'] + df_clean['computer']
print("Cleaned Data: \n",df_clean)
# Sort by Total marks, highest first
sorted_df = df_clean.sort_values(by='Total', ascending=False)
print("\nStudents sorted by Total Marks:\n", sorted_df)