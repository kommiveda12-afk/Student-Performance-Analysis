
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# load data
df=pd.read_csv(r"C:\Users\Veda kommi\PycharmProjects\StudentPerformanceAnalysis\data\students.csv")
print("Student Dataset\n")
print(df)

# marks into numpyarray
marks=df[["Math","Science","English"]].to_numpy()
# cal avg
df["Average"]=np.mean(marks,axis=1)
# grade func
def assign_grade(avg):
    if avg>=90:
        return "A"
    elif avg>=75:
        return "B"
    elif avg>=60:
        return "C"
    else:
        return "D"

df["Grade"]=df["Average"].apply(assign_grade)
# statiscs
print("\n class statistics reading")
print("Mean:",np.mean(marks))
print("Max:",np.max(marks))
print("Min:",np.min(marks))
top_student=df.loc[df["Average"].idxmax()]
print("\n top student ")
print(top_student)
# grade analysis
grade_summary=df.groupby("Grade").mean(numeric_only=True)
print("\n Grade summary ")
print(grade_summary)
print("\n student grades ")
print(df[["Name","Grade"]])
# pivot table creation
pivot=pd.pivot_table(
    df,
    values="Average",index="Grade",aggfunc="mean")
print("\n Pivot Table")
print(pivot)
# save results
df.to_csv(r"C:\Users\Veda kommi\PycharmProjects\StudentPerformanceAnalysis\outputs\student_analysis.csv",index=False)
print("\n Results saved to outputs folder ")
# ranking and displaying largest std
print("\n top 3 students based on the average are :")
tops_students=df.nlargest(3,"Average")
print(tops_students[["Name","Average","Grade"]])
# ranking
df["Rank"]=df["Average"].rank(ascending=False).astype(int)
print(df[["Rank","Name","Average"]].sort_values("Rank").reset_index(drop=True))
# matplotlib
# Line plot
plt.figure(figsize=(8,8))
plt.plot(df["Name"],df["Average"],marker="o")
plt.title("students average marks")
plt.xlabel=("Students ")
plt.ylabel=("Avg marks")
plt.grid()
plt.show()
# plot bar

df.set_index("Name")[["Math","Science"]].plot(kind="bar")
plt.title("Math vs science performance ")
plt.xlabel=("Math marks")
plt.ylabel=("Marks")
plt.show()
# pie which tells that english avg marks is high
subjects = ["Math","Science","English"]
avg_marks = [df["Math"].mean(), df["Science"].mean(), df["English"].mean()]
plt.pie(avg_marks, labels=subjects, autopct='%1.1f%%')
plt.title("Average Marks by Subject")
plt.show()

# seaborn
sns.scatterplot(data=df,x="Math",y="Science")
plt.show()
# bix plot
sns.boxplot(data=df, y="Average")
plt.show()