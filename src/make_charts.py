import matplotlib.pyplot as plt
from collections import defaultdict
from datetime import datetime
from load_data import load_data


data = load_data()

sleep_hours = [
    float(row["Total Sleep Hours"]) for row in data]


months = defaultdict(list)

for row in data:
    date = datetime.strptime(row["Date"], "%Y-%m-%d")
    month = date.strftime("%Y-%m")
    hours = float(row["Total Sleep Hours"])
    months[month].append(hours)


month_names = sorted(months.keys())
average_hours = []

for month in month_names:
    average = sum(months[month]) / len(months[month])
    average_hours.append(average)


plt.figure(figsize=(10, 5))
plt.plot(month_names, average_hours, marker="o")

plt.title("Average Sleep Duration by Month")
plt.xlabel("Month")
plt.ylabel("Average Sleep Hours")
plt.xticks(rotation=45)
plt.grid(True)


plt.tight_layout()
plt.savefig("charts/sleep_by_month.png")
plt.show()






#2

gender_productivity = defaultdict(list)

for row in data:
    gender = row["Gender"]
    score = float(row["Productivity Score"])
    gender_productivity[gender].append(score)

gender_names = sorted(gender_productivity.keys())
average_productivity = []

for gender in gender_names:
    average = sum(gender_productivity[gender]) / len(gender_productivity[gender])
    average_productivity.append(average)

plt.figure(figsize=(8, 5))
plt.bar(gender_names, average_productivity)

plt.title("Average Productivity by Gender")
plt.xlabel("Gender")
plt.ylabel("Average Productivity Score")

plt.savefig("charts/productivity_by_gender.png")
plt.show()




#3


plt.figure(figsize=(8, 5))

plt.hist(sleep_hours, bins=10, edgecolor="black")

plt.title("Distribution of Sleep Duration")
plt.xlabel("Sleep Hours")
plt.ylabel("Number of Records")

plt.savefig("charts/sleep_distribution.png")
plt.show()



#4
import numpy as np

productivity = [
    float(row["Productivity Score"]) for row in data
]


np.random.seed(42)
productivity_jitter = productivity + np.random.uniform(
    -0.15, 0.15, len(productivity)
)

plt.figure(figsize=(8, 5))

plt.scatter(
    sleep_hours,
    productivity_jitter,
    alpha=0.25,
    s=15
)

plt.title("Sleep Duration and Productivity")
plt.xlabel("Sleep Hours")
plt.ylabel("Productivity Score")
plt.yticks(range(1, 11))
plt.grid(alpha=0.3)

plt.savefig("charts/sleep_vs_productivity.png")
plt.show()