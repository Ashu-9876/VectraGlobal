import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


inputfile = r"C:\Users\Ashutosh Dixit\Downloads\student.xlsx"
df = pd.read_excel(inputfile)

scores = df[["Math", "Physics", "Chemistry", "Biology"]]
df["Total"] = scores.sum(axis=1)
df["Average"] = scores.mean(axis=1)


conditions = [
    (df["Average"] >= 90),
    (df["Average"] >= 75) & (df["Average"] < 90),
    (df["Average"] >= 60) & (df["Average"] < 75),
    (df["Average"] < 60)
]
grades = ["A", "B", "C", "F"]
df["Grade"] = np.select(conditions, grades)

top_performers = {}
for subject in ["Math", "Physics", "Chemistry", "Biology"]:
    top_performers[subject] = df.nlargest(3, subject)[["StudentID", "Name", subject]]

avg_per_subject = scores.mean()
plt.figure(figsize=(8,5))
plt.bar(avg_per_subject.index, avg_per_subject.values)
plt.title("Average Marks per Subject")
plt.ylabel("Average Score")
plt.savefig("avg_subjects.png")
plt.close()


output_file = "results.xlsx"
with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    df[["StudentID", "Name", "Total", "Average", "Grade"]].to_excel(writer, sheet_name="Summary", index=False)
    
    with pd.ExcelWriter(output_file, engine="openpyxl", mode="a") as writer_append:
        top_df = pd.concat({k: v for k, v in top_performers.items()}, axis=0)
        top_df.reset_index(level=0, inplace=True)
        top_df.rename(columns={"level_0": "Subject"}, inplace=True)
        top_df.to_excel(writer_append, sheet_name="Top Performers", index=False)

print(f"Processing complete. Results saved to {output_file} and bar chart saved as avg_subjects.png")
