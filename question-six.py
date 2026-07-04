#Use Pandas string functions to: Convert all names to lowercase, Extract domain names from email addresses.

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "name": ["Daniel Adams", "Sophia Green", "Michael Johnson", "Olivia Brown",
            "Samuel Peters", "Ella Williams", "David Thomas", "Ava Scott",
            "Joshua White", "Chloe Harris"],
    "email": ["daniel.adams@gmail.com", "sophia.green@yahoo.com", "m.johnson@college.edu", "olivia.brown@outlook.com", 
        "samuel.peters@gmail.com", "ella.williams@yahoo.com","david.thomas@college.edu", 
        "ava.scott@gmail.com","joshua.white@outlook.com", "chloe.harris@gmail.com" ],
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct"],
    "marks": [87, 96, 49, 87, 90, 77, 91, 72, 84, 78],
    "math_score": [71, 67, 78, 93, 69, 78, 75, 72, 86, 70],
    "science_score": [68, 62, 75, 62, 69, 65, 75, 75, 74, 96],
}
df = pd.DataFrame(data)
df.to_csv("students.csv", index=False)
print(df)

# Convert all names to lowercase
df["name_lower"] = df["name"].str.lower()
print(df[["name", "name_lower"]])

# Identify domains from email addresses
df["email_domain"] = df["email"].str.split("@").str[1]
print(df[["email", "email_domain"]])

# Plot: Trend of student scores over time.
plt.figure(figsize=(8, 5))
plt.plot(df["month"], df["marks"], marker="o", color="tab:blue")
plt.title("Student marks progression")
plt.xlabel("Month")
plt.ylabel("Marks")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("line_plot_marks_over_time.png", dpi=150)
plt.close()
print("\nSaved: line_plot_marks_over_time.png")

# Plot: Histogram of marks distribution
plt.figure(figsize=(8, 5))
plt.hist(df["marks"], bins=6, color="tab:orange", edgecolor="black")
plt.title("Distribution of Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("histogram_marks_distribution.png", dpi=150)
plt.close()
print("Saved: histogram_marks_distribution.png")

# Plot: Scatter plot: math vs science scores
plt.figure(figsize=(8, 5))
plt.scatter(df["math_score"], df["science_score"], color="tab:green")
plt.title("Math Score vs Science Score")
plt.xlabel("Math Score")
plt.ylabel("Science Score")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("scatter_math_vs_science.png", dpi=150)
plt.close()
print("Saved: scatter_math_vs_science.png")