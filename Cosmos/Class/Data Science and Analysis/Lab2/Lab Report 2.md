| | |
|---|---|
| **Name** | Oshan Bajracharya|
| **Roll No.** | 230328|
| **Date** | Dec 2 2026 |

# 📘 Lab 2: Matplotlib and Pandas Charts

## 📖 About This Lab

In this lab we learned how to draw graphs with **Matplotlib**, how to work with student marks in **Pandas**, and how to use both together to make charts from a table.

| Part | What we did |
|---|---|
| **1. Matplotlib** | Line, bar, histogram, scatter and pie charts |
| **2. Pandas** | Made a table of marks and calculated total, average and result |
| **3. Pandas + Matplotlib** | Found the best and worst student and drew charts from the table |




## 1. Matplotlib

🟠 *Drawing graphs in Python*

### A. Code Written in the Lab (with Output)

#### 1. Line chart

**What this program does:** It draws a **line chart** of monthly sales. It makes a list of months and a list of sales numbers, then plots sales against months with a dot on each point. It adds a title, names for both axes, grid lines and a legend. `plt.tight_layout()` keeps everything neatly inside the picture.

**Why we use it:** A line chart shows how a value changes over time. Here we can see sales going up to 180 in March, falling to 140 in April, and reaching the highest value, 230, in June.

```python
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [120, 150, 180, 140, 200, 230]

# Line Chart
plt.plot(months, sales, marker="o", label="Sales")
plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
```

Output (graph):

![Line chart of monthly sales](public/line_chart.png)

#### 2. Bar chart

**What this program does:** It draws a **bar chart** of the same monthly sales. Each month gets one bar, and the height of the bar is the sales value. It also adds a title, axis names and a legend.

**Why we use it:** A bar chart makes it easy to compare values between categories, like comparing one month with another.

```python
# Bar Chart
plt.bar(months, sales, label="Sales")
plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.legend()
plt.show()
```

Output (graph):

![Bar chart of monthly sales](public/bar_chart.png)

#### 3. Histogram and scatter plot

**What this program does:** This cell has two programs.

1. **Histogram:** It takes a list of 12 marks and groups them into 5 ranges (bins). Each bar shows how many marks fall in that range. The `edgecolor` draws a black border around each bar.
2. **Scatter plot:** It takes a list of ages and a list of scores and draws one dot for each pair. It is used to see if the two things are related.

**Why we use it:** A histogram shows how data is spread. A scatter plot shows the relationship between two variables. In this data, the scores go up as the age goes up.

```python
import matplotlib.pyplot as plt

marks = [45, 55, 60, 65, 70, 72, 75, 78, 80, 85, 90, 95]

plt.hist(marks, bins=5, edgecolor="black")
plt.title("Distribution of Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

age = [18, 19, 20, 21, 22, 23]
scores = [55, 65, 70, 72,85, 90]

plt.scatter(age, scores)
plt.title("Age vs Scores")
plt.xlabel("Age")
plt.ylabel("Scores")
plt.show()
```

Output (graph):

![Histogram of marks](public/histogram_marks.png)

Output (graph):

![Scatter plot of age vs scores](public/scatter_age_scores.png)

#### 4. Pie chart

**What this program does:** It draws a **pie chart** of marks for four subjects (Math, Science, Chemistry and Computer). Each slice is one subject, and `autopct` writes the percentage on each slice. The last two lines are commented out (they have `#`), so they do not run. They show how to save the graph as an image for a report.

**Note:** The line `from enum import auto` is not used anywhere in this program, so it is not needed.

**Why we use it:** A pie chart shows how a whole is divided into parts.

```python
from enum import auto
subject = ["Math", "Science", "Chemistry" , "Computer"]
marks = [85, 75,80,90]

plt.pie(marks, labels=subject,autopct="%1.1f%%")
plt.title("subject-wise Mark")
plt.show()
# to save report for report
#plt.savefig("figure.png", dpi=300,bbox_inches="tight")
```

Output (graph):

![Pie chart of subject-wise marks](public/pie_chart.png)

### B. Functions Used: Use and Syntax

| Function | Use (what it does) | Syntax |
|---|---|---|
| `plt.plot()` | Draws a line graph. `marker` puts a dot on each point and `label` names the line for the legend. | `plt.plot(x, y, marker="o", label="Sales")` |
| `plt.title()` | Adds a title to the graph. | `plt.title("Monthly Sales")` |
| `plt.xlabel() / plt.ylabel()` | Names the x axis and the y axis. | `plt.xlabel("Months")`<br>`plt.ylabel("Sales")` |
| `plt.grid()` | Shows grid lines on the graph. | `plt.grid(True)` |
| `plt.legend()` | Shows a small box that explains each line or bar (uses the `label`). | `plt.legend()` |
| `plt.tight_layout()` | Adjusts spacing so nothing is cut off or overlapping. | `plt.tight_layout()` |
| `plt.show()` | Displays the graph. | `plt.show()` |
| `plt.bar()` | Draws a bar chart. | `plt.bar(x, height, label="Sales")` |
| `plt.hist()` | Draws a histogram. It counts how many values fall in each range (bin). `edgecolor` draws borders on the bars. | `plt.hist(data, bins=5, edgecolor="black")` |
| `plt.scatter()` | Draws dots to compare two variables. | `plt.scatter(x, y)` |
| `plt.pie()` | Draws a pie chart. `labels` names each slice and `autopct` shows the percentage. | `plt.pie(values, labels=names, autopct="%1.1f%%")` |
| `plt.savefig()` | Saves the graph as an image. (This line is commented out in the lab.) | `plt.savefig("figure.png", dpi=300, bbox_inches="tight")` |

---

## 2. Pandas

🟣 *Tables of data in Python*

### A. Code Written in the Lab (with Output)

#### 1. Creating the marks table

**What this program does:** It creates a **table (DataFrame)** with the marks of 8 students in 3 subjects: Mathematics, Statistics and Computer. It also makes a list called `subject` that holds the three subject column names, so we can use them again later. Finally it prints the table.

**Why we use it:** This table is the data for the rest of the lab. Pandas keeps data in rows and columns, like a spreadsheet.

```python
import pandas as pd

data = {
    "student": ["Ram", "Shyam", "Hari", "Sita", "Gita", "Rita", "Karan", "Mohan"],
    "Mathematics": [75, 65, 85, 90, 55, 70, 80, 60],
    "Statistics": [70, 55, 80, 85, 60, 65, 90, 55],
    "Computer": [80, 70, 75, 95, 65, 80, 85, 60]
}

df = pd.DataFrame(data)

subject = ["Mathematics", "Statistics", "Computer"]

print(df)
```

Output:

```text
  student  Mathematics  Statistics  Computer
0     Ram           75          70        80
1   Shyam           65          55        70
2    Hari           85          80        75
3    Sita           90          85        95
4    Gita           55          60        65
5    Rita           70          65        80
6   Karan           80          90        85
7   Mohan           60          55        60
```

#### 2. Total, average, result and class average

**What this program does:** It adds three new columns to the table and then prints some results.

- `Total`: the sum of the three subject marks for each student.
- `Average`: the average of the three subject marks for each student.
- `Result`: "Pass" if the average is 75 or more, otherwise "Fail" (using `np.where`).

It then prints the **mean of each subject** and the **class average**.

**Result:** Four students passed (Ram, Hari, Sita and Karan) and four failed. Sita has the best average, 90. The subject averages are Mathematics 72.5, Statistics 70 and Computer 76.25, so Computer is the best subject. The class average is about 72.92.

```python
import numpy as np
df["Total"] = df[subject].sum(axis =1)
df["Average"] =df[subject].mean(axis=1)
df["Result"] = np.where(df["Average"] >= 75, "Pass", "Fail")
print(df)
print("subject mean :")
print(df[subject].mean())
print("Class Average :",df["Average"].mean())
```

Output:

```text
  student  Mathematics  Statistics  Computer  Total    Average Result
0     Ram           75          70        80    225  75.000000   Pass
1   Shyam           65          55        70    190  63.333333   Fail
2    Hari           85          80        75    240  80.000000   Pass
3    Sita           90          85        95    270  90.000000   Pass
4    Gita           55          60        65    180  60.000000   Fail
5    Rita           70          65        80    215  71.666667   Fail
6   Karan           80          90        85    255  85.000000   Pass
7   Mohan           60          55        60    175  58.333333   Fail
subject mean :
Mathematics    72.50
Statistics     70.00
Computer       76.25
dtype: float64
Class Average : 72.91666666666667
```

### B. Functions Used: Use and Syntax

| Function | Use (what it does) | Syntax |
|---|---|---|
| `pd.DataFrame()` | Makes a table from a dictionary. | `pd.DataFrame(data)` |
| `df[list]` | Selects several columns at once. | `df[["Mathematics", "Statistics"]]` |
| `sum(axis=1)` | Adds the values across each row. | `df[columns].sum(axis=1)` |
| `mean(axis=1)` | Finds the average across each row. | `df[columns].mean(axis=1)` |
| `mean()` | Finds the average of each column. | `df[columns].mean()` |
| `np.where()` | Fills a new column using an if-else rule. | `np.where(condition, value_if_true, value_if_false)` |
| `df["new"] = ...` | Creates a new column in the table. | `df["Total"] = values` |

---

## 3. Pandas and Matplotlib Together

🟢 *Making charts from a table*

### A. Code Written in the Lab (with Output)

#### 1. Best student, worst student and student average chart

**What this program does:** It makes the same table again and finds the **best and worst student**. It calculates each student's average. Then `idxmax()` finds the row with the highest average and `idxmin()` finds the row with the lowest average. The names and averages of both are printed. At the end it draws a **bar chart** of every student's average, with grid lines on the y axis.

**Result:** The highest student is Sita (90.0) and the lowest is Mohan (about 58.33).

**Why we use it:** It shows how Pandas and Matplotlib work together: Pandas does the calculation and Matplotlib draws the chart.

```python
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "student": ["Ram", "Shyam", "Hari", "Sita", "Gita", "Rita", "Karan", "Mohan"],
    "Mathematics": [75, 65, 85, 90, 55, 70, 80, 60],
    "Statistics": [70, 55, 80, 85, 60, 65, 90, 55],
    "Computer": [80, 70, 75, 95, 65, 80, 85, 60]
}

df = pd.DataFrame(data)

subject = ["Mathematics", "Statistics", "Computer"]

# Calculate student average
df["Average"] = df[subject].mean(axis=1)

# Highest and lowest average
best = df.loc[df["Average"].idxmax()]
worse = df.loc[df["Average"].idxmin()]

print("Highest :", best["student"], best["Average"])
print("Lowest :", worse["student"], worse["Average"])

# Student Average Bar Chart
plt.bar(df["student"], df["Average"])
plt.title("Student Average")
plt.xlabel("Student")
plt.ylabel("Average Mark")
plt.grid(axis="y")
plt.tight_layout()
plt.show()
```

Output:

```text
Highest : Sita 90.0
Lowest : Mohan 58.333333333333336
```

Output (graph):

![Bar chart of student average](public/student_average_bar.png)

#### 2. Subject-wise class average

**What this program does:** It calculates the average mark of each subject and draws a **bar chart** of them directly with Pandas, using `.plot(kind="bar")`. It does not need `plt.bar()` because Pandas can draw the chart itself.

**Why we use it:** It is a quick way to compare how the whole class did in each subject.

```python
# Subject-wise Class Average
df[subject].mean().plot(kind="bar", title="Subject-wise Class Average")
plt.xlabel("Subject")
plt.ylabel("Average Mark")
plt.tight_layout()
plt.show()
```

Output (graph):

![Bar chart of subject-wise class average](public/subject_average_bar.png)

#### 3. Histogram of student average

**What this program does:** It draws a **histogram** of the students' average marks using `.plot(kind="hist")`. The averages are put into 5 groups (bins), and each bar shows how many students fall in that group.

**Why we use it:** It shows how the students' averages are spread, for example whether most students are low, middle or high.

```python
# Sorted Average Marks Histogram
df["Average"].plot(
    kind="hist",
    bins=5,
    edgecolor="black",
    title="Distribution of Student Average"
)

plt.xlabel("Average Mark")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()
```

Output (graph):

![Histogram of student average](public/average_histogram.png)

### B. Functions Used: Use and Syntax

Functions already explained in Parts 1 and 2 are not repeated here.

| Function | Use (what it does) | Syntax |
|---|---|---|
| `idxmax()` | Gives the row label where the column has its biggest value. | `df["Average"].idxmax()` |
| `idxmin()` | Gives the row label where the column has its smallest value. | `df["Average"].idxmin()` |
| `df.loc[]` | Selects a row by its label. | `df.loc[label]` |
| `plt.bar() with a DataFrame` | Draws a bar chart using DataFrame columns. | `plt.bar(df["student"], df["Average"])` |
| `plt.grid(axis=)` | Shows grid lines only on one axis. | `plt.grid(axis="y")` |
| `.plot()` | Draws a graph straight from a DataFrame or column. `kind` chooses the type ("bar", "hist") and `title` sets the title. | `df[columns].mean().plot(kind="bar", title="...")`<br>`df["Average"].plot(kind="hist", bins=5)` |

---

## Conclusion

In this lab I learned how to draw line, bar, histogram, scatter and pie charts with Matplotlib. I also used Pandas to calculate total, average and pass/fail result for students, and then used both libraries together to find the best and lowest student and to draw charts from the table.
