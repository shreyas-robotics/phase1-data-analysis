import pandas as pd
import matplotlib.pyplot as plt

data = {
     "Name": ["A","B","C","D","E"],
     "Marks": [80,90,85,70,95]
}

df = pd.DataFrame(data)

print("FULL DATA:")
print(df)

print("\nHIGH SCORERS (>=85):")
print(df[df["Marks"] >= 85])

print("\nAVERAGE MARKS:",
df["Marks"].mean())
print("HIGHEST MARKS:",df["Marks"].max())
print("LOWEST MARKS:",df["Marks"].min())

print("\nSORTED BY MARKS:")
print(df.sort_values("Marks",ascending=False))

plt.bar(df["Name"],df["Marks"])
plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Students Marks Analysis")
plt.show()


