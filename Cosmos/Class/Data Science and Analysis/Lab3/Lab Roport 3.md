# 📘 Lab 3: EDA and Preprocessing (Titanic Dataset)

| | |
|---|---|
| **Name** | Oshan Bajracharya |
| **Roll No.** | 230328 |
| **Date** | Dec 9 2026|

## 📖 About This Lab

In this lab we did **EDA (Exploratory Data Analysis)** and **data preprocessing** on the famous **Titanic dataset**. EDA means looking at the data to understand it. Preprocessing means cleaning and changing the data so it is ready for analysis or machine learning.

The dataset has 891 passengers and 15 columns, such as `survived`, `pclass`, `sex`, `age` and `fare`. It is loaded from a web link, so the computer needs internet to run it.

| Part | What we did |
|---|---|
| **1. Load and Explore** | Loaded the data and checked its size, types, missing values and statistics |
| **2. Preprocessing** | Filled missing values, encoded, scaled, removed outliers and made age groups |
| **3. Visualization** | Drew charts to see who survived |
| **4. Save the Data** | Saved the final clean data to a CSV file |

Each part has a **title for each program**, an **explanation**, the **code**, the real **output**, and a **table of functions** with their use and syntax. The graphs are saved in the `public` folder.

## 📑 Contents

- [1. Load and Explore the Data](#1-load-and-explore-the-data)
- [2. Data Preprocessing](#2-data-preprocessing)
- [3. Visualization](#3-visualization)
- [4. Save the Data](#4-save-the-data)
- [Conclusion](#conclusion)

---

## 1. Load and Explore the Data

🔵 *Understanding what is inside the dataset*

### A. Code Written in the Lab (with Output)

#### 1. Importing the libraries

**What happens:** This program loads the four libraries we need. **Pandas** is for tables, **NumPy** is for numbers, **Matplotlib** is for drawing graphs and **Seaborn** is for nicer statistical graphs. Nothing is shown on the screen, because it only prepares the tools.

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
```

#### 2. Loading the Titanic dataset

**What happens:** The `url` variable holds the web link of the Titanic CSV file. `pd.read_csv(url)` reads that file into a table called `df`. Then `df.head()` shows the first 5 rows so we can see what the data looks like.

**Why:** We must load the data before we can work on it. The first rows show the column names and the kind of values in each column. A `NaN` means the value is missing.

```python
url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv"
df = pd.read_csv(url)
df.head()
```

Output:

```text
   survived  pclass     sex   age  sibsp  parch     fare embarked  class  
0         0       3    male  22.0      1      0   7.2500        S  Third   
1         1       1  female  38.0      1      0  71.2833        C  First   
2         1       3  female  26.0      0      0   7.9250        S  Third   
3         1       1  female  35.0      1      0  53.1000        S  First   
4         0       3    male  35.0      0      0   8.0500        S  Third   

     who  adult_male deck  embark_town alive  alone  
0    man        True  NaN  Southampton    no  False  
1  woman       False    C    Cherbourg   yes  False  
2  woman       False  NaN  Southampton   yes   True  
3  woman       False    C  Southampton   yes  False  
4    man        True  NaN  Southampton    no   True
```

#### 3. Viewing the first 5 rows again

**What happens:** `df.head()` shows the first 5 rows of the table again.

**Why:** It is a quick way to check the data. It gives the same result as the program before, because the data has not changed.

```python
df.head()
```

Output:

```text
   survived  pclass     sex   age  sibsp  parch     fare embarked  class  
0         0       3    male  22.0      1      0   7.2500        S  Third   
1         1       1  female  38.0      1      0  71.2833        C  First   
2         1       3  female  26.0      0      0   7.9250        S  Third   
3         1       1  female  35.0      1      0  53.1000        S  First   
4         0       3    male  35.0      0      0   8.0500        S  Third   

     who  adult_male deck  embark_town alive  alone  
0    man        True  NaN  Southampton    no  False  
1  woman       False    C    Cherbourg   yes  False  
2  woman       False  NaN  Southampton   yes   True  
3  woman       False    C  Southampton   yes  False  
4    man        True  NaN  Southampton    no   True
```

#### 4. Checking the size of the data

**What happens:** `df.shape` gives the number of rows and columns.

**Result:** The table has **891 rows** (passengers) and **15 columns**.

```python
df.shape
```

Output:

```text
(891, 15)
```

#### 5. Checking the data type of each column

**What happens:** `df.dtypes` shows what kind of data each column holds.

**Result:** `survived`, `pclass`, `sibsp` and `parch` are whole numbers (int64). `age` and `fare` are decimals (float64). `sex`, `embarked`, `class`, `who`, `deck`, `embark_town` and `alive` are text (object). `adult_male` and `alone` are True/False (bool).

```python
df.dtypes
```

Output:

```text
survived         int64
pclass           int64
sex             object
age            float64
sibsp            int64
parch            int64
fare           float64
embarked        object
class           object
who             object
adult_male        bool
deck            object
embark_town     object
alive           object
alone             bool
dtype: object
```

#### 6. Getting a short summary of the dataset

**What happens:** `df.info()` prints a summary of the table: the number of rows, the name of each column, how many values are not empty (non-null) and the data type.

**Result:** Most columns have 891 values. But `age` has only 714, `embarked` has 889, and `deck` has only 203. This means these columns have missing values.

```python
df.info()
```

Output:

```text
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 891 entries, 0 to 890
Data columns (total 15 columns):
 #   Column       Non-Null Count  Dtype  
---  ------       --------------  -----  
 0   survived     891 non-null    int64  
 1   pclass       891 non-null    int64  
 2   sex          891 non-null    object 
 3   age          714 non-null    float64
 4   sibsp        891 non-null    int64  
 5   parch        891 non-null    int64  
 6   fare         891 non-null    float64
 7   embarked     889 non-null    object 
 8   class        891 non-null    object 
 9   who          891 non-null    object 
 10  adult_male   891 non-null    bool   
 11  deck         203 non-null    object 
 12  embark_town  889 non-null    object 
 13  alive        891 non-null    object 
 14  alone        891 non-null    bool   
dtypes: bool(2), float64(2), int64(4), object(7)
memory usage: 92.4+ KB
```

#### 7. Statistical summary of all columns

**What happens:** `df.describe(include='all')` makes a summary of every column, both numbers and text. For number columns it gives the count, mean, std, min, quartiles and max. For text columns it gives the number of unique values, the most common value (`top`) and how often it appears (`freq`).

**Result:** The average age is about 29.7 years and the average fare is about 32.20. The most common sex is male (577 passengers). `NaN` appears where a statistic does not make sense for that column type.

```python
df.describe(include='all')
```

Output:

```text
          survived      pclass   sex         age       sibsp       parch  
count   891.000000  891.000000   891  714.000000  891.000000  891.000000   
unique         NaN         NaN     2         NaN         NaN         NaN   
top            NaN         NaN  male         NaN         NaN         NaN   
freq           NaN         NaN   577         NaN         NaN         NaN   
mean      0.383838    2.308642   NaN   29.699118    0.523008    0.381594   
std       0.486592    0.836071   NaN   14.526497    1.102743    0.806057   
min       0.000000    1.000000   NaN    0.420000    0.000000    0.000000   
25%       0.000000    2.000000   NaN   20.125000    0.000000    0.000000   
50%       0.000000    3.000000   NaN   28.000000    0.000000    0.000000   
75%       1.000000    3.000000   NaN   38.000000    1.000000    0.000000   
max       1.000000    3.000000   NaN   80.000000    8.000000    6.000000   

              fare embarked  class  who adult_male deck  embark_town alive  
count   891.000000      889    891  891        891  203          889   891   
unique         NaN        3      3    3          2    7            3     2   
top            NaN        S  Third  man       True    C  Southampton    no   
freq           NaN      644    491  537        537   59          644   549   
mean     32.204208      NaN    NaN  NaN        NaN  NaN          NaN   NaN   
std      49.693429      NaN    NaN  NaN        NaN  NaN          NaN   NaN   
min       0.000000      NaN    NaN  NaN        NaN  NaN          NaN   NaN   
25%       7.910400      NaN    NaN  NaN        NaN  NaN          NaN   NaN   
50%      14.454200      NaN    NaN  NaN        NaN  NaN          NaN   NaN   
75%      31.000000      NaN    NaN  NaN        NaN  NaN          NaN   NaN   
max     512.329200      NaN    NaN  NaN        NaN  NaN          NaN   NaN   

       alone  
count    891  
unique     2  
top     True  
freq     537  
mean     NaN  
std      NaN  
min      NaN  
25%      NaN  
50%      NaN  
75%      NaN  
max      NaN
```

#### 8. Counting the missing values

**What happens:** `df.isnull()` marks each empty value as True, and `.sum()` adds them up for each column.

**Result:** `age` has **177** missing values, `embarked` has **2**, `embark_town` has **2** and `deck` has **688**. All other columns have none. We must handle these before using the data.

```python
df.isnull().sum()
```

Output:

```text
survived         0
pclass           0
sex              0
age            177
sibsp            0
parch            0
fare             0
embarked         2
class            0
who              0
adult_male       0
deck           688
embark_town      2
alive            0
alone            0
dtype: int64
```

#### 9. Statistics, duplicates and unique values

**What happens:** This program has five lines:

1. `agg(['mean', 'median', 'var', 'std'])` calculates the mean, median, variance and standard deviation of `age`.
2. `mode()[0]` finds the most common age.
3. `quantile([.25, .5, .75])` finds Q1, the median and Q3 of `age`.
4. `duplicated().sum()` counts the repeated rows.
5. `nunique()` counts the unique values in each column.

**Note:** A notebook shows only the result of the **last line**, so only the result of `df.nunique()` appears. The results of the first four lines were calculated but not shown.

**Result:** For example, `sex` has 2 unique values, `pclass` has 3, `age` has 88 and `fare` has 248.

```python
df['age'].agg(['mean', 'median', 'var', 'std'])
df['age'].mode()[0]
df['age'].quantile([.25,.5,.75])
df.duplicated().sum()
df.nunique()
```

Output:

```text
survived         2
pclass           3
sex              2
age             88
sibsp            7
parch            7
fare           248
embarked         3
class            3
who              3
adult_male       2
deck             7
embark_town      3
alive            2
alone            2
dtype: int64
```

### B. Functions Used: Use and Syntax

| Function | Use (what it does) | Syntax |
|---|---|---|
| `import ... as` | Loads a library and gives it a short name. | `import pandas as pd` |
| `pd.read_csv()` | Reads a CSV file or a web link into a table (DataFrame). | `pd.read_csv(path_or_url)` |
| `df.head()` | Shows the first rows of the table (5 by default). | `df.head(n)` |
| `df.shape` | Gives (number of rows, number of columns). | `df.shape` |
| `df.dtypes` | Shows the data type of every column. | `df.dtypes` |
| `df.info()` | Prints a summary: columns, non-null counts, data types and memory. | `df.info()` |
| `df.describe()` | Gives count, mean, std, min, quartiles and max. `include='all'` also covers text columns. | `df.describe(include='all')` |
| `df.isnull().sum()` | Counts the missing values in each column. | `df.isnull().sum()` |
| `agg()` | Calculates several statistics at once. | `df['age'].agg(['mean', 'median', 'var', 'std'])` |
| `mode()` | Finds the most common value. `[0]` takes the first one. | `df['age'].mode()[0]` |
| `quantile()` | Finds the values at given percentages (0.25 = Q1, 0.5 = median, 0.75 = Q3). | `df['age'].quantile([.25, .5, .75])` |
| `duplicated().sum()` | Counts the repeated rows. | `df.duplicated().sum()` |
| `nunique()` | Counts the different (unique) values in each column. | `df.nunique()` |

---

## 2. Data Preprocessing

🟣 *Cleaning and changing the data*

### A. Code Written in the Lab (with Output)

#### 10. Cleaning and encoding the data

**What happens:** This program prepares a cleaned copy of the data called `p`. It does these steps in order:

1. `df.copy()` makes a copy, so the original `df` is not changed.
2. Missing `age` values are filled with the **median age**.
3. Missing `embarked` values are filled with the **most common port** (the mode).
4. The `deck` column is **dropped**, because most of its values (688 of 891) are missing.
5. `Sex_Encode` is a new column: **1 for male and 0 for female**. Computers work better with numbers than with words.
6. `get_dummies` turns `embarked` into 0/1 columns (`embarked_Q` and `embarked_S`). `drop_first=True` removes `embarked_C` because it can be guessed from the other two.

**Result:** The table now has no missing `age` or `embarked` values, and the new columns are visible at the right.

```python
p = df.copy()
p['age'] = p['age'].fillna(p['age'].median())
p['embarked'] = p['embarked'].fillna(p['embarked'].mode()[0])
p = p.drop(columns='deck')
p['Sex_Encode'] = (p['sex'] == 'male').astype(int)
p = pd.get_dummies(p, columns=['embarked'], drop_first=True)

p.head()
```

Output:

```text
   survived  pclass     sex   age  sibsp  parch     fare  class    who  
0         0       3    male  22.0      1      0   7.2500  Third    man   
1         1       1  female  38.0      1      0  71.2833  First  woman   
2         1       3  female  26.0      0      0   7.9250  Third  woman   
3         1       1  female  35.0      1      0  53.1000  First  woman   
4         0       3    male  35.0      0      0   8.0500  Third    man   

   adult_male  embark_town alive  alone  Sex_Encode  embarked_Q  embarked_S  
0        True  Southampton    no  False           1       False        True  
1       False    Cherbourg   yes  False           0       False       False  
2       False  Southampton   yes   True           0       False        True  
3       False  Southampton   yes  False           0       False        True  
4        True  Southampton    no   True           1       False        True
```

#### 11. Scaling the age and fare columns

**What happens:** `age` and `fare` have very different ranges, so we scale them in two ways.

- **Standardization** (`StandardScaler`): changes the values so that the mean is 0 and the standard deviation is 1. This gives `age_Standardized` and `fare_Standardized`.
- **Normalization** (`MinMaxScaler`): changes the values so they fit between 0 and 1. This gives `age_Normalized` and `fare_Normalized`.

**Why:** Many machine learning methods work better when the columns are on a similar scale.

```python
from sklearn.preprocessing import StandardScaler, MinMaxScaler

cols = ['age','fare']
p[['age_Standardized','fare_Standardized']] = StandardScaler().fit_transform(p[cols])
p[['age_Normalized','fare_Normalized']] = MinMaxScaler().fit_transform(p[cols])
p.head()
```

Output:

```text
   survived  pclass     sex   age  sibsp  parch     fare  class    who  
0         0       3    male  22.0      1      0   7.2500  Third    man   
1         1       1  female  38.0      1      0  71.2833  First  woman   
2         1       3  female  26.0      0      0   7.9250  Third  woman   
3         1       1  female  35.0      1      0  53.1000  First  woman   
4         0       3    male  35.0      0      0   8.0500  Third    man   

   adult_male  embark_town alive  alone  Sex_Encode  embarked_Q  embarked_S  
0        True  Southampton    no  False           1       False        True   
1       False    Cherbourg   yes  False           0       False       False   
2       False  Southampton   yes   True           0       False        True   
3       False  Southampton   yes  False           0       False        True   
4        True  Southampton    no   True           1       False        True   

   age_Standardized  fare_Standardized  age_Normalized  fare_Normalized  
0         -0.565736          -0.502445        0.271174         0.014151  
1          0.663861           0.786845        0.472229         0.139136  
2         -0.258337          -0.488854        0.321438         0.015469  
3          0.433312           0.420730        0.434531         0.103644  
4          0.433312          -0.486337        0.434531         0.015713
```

#### 12. Removing outliers from age (IQR method)

**What happens:** An outlier is a value that is very far from the others. This program removes the outliers in `age` using the **IQR rule**:

1. `q1` and `q3` are the 25% and 75% values of age.
2. `iqr = q3 - q1` is the distance between them.
3. `low = q1 - 1.5 * iqr` and `high = q3 + 1.5 * iqr` are the lower and upper limits.
4. `p[c].between(low, high)` keeps only the rows with an age inside these limits. The result is saved in `clean`.

**Why:** Very extreme values can give wrong results in analysis. The first 5 rows look the same because those passengers are not outliers.

```python
c = 'age'
q1, q3 = p[c].quantile([.25, .75])
iqr = q3 - q1
low = q1 - 1.5 * iqr
high = q3 + 1.5 * iqr
clean = p[p[c].between(low, high)]
clean.head()
```

Output:

```text
   survived  pclass     sex   age  sibsp  parch     fare  class    who  
0         0       3    male  22.0      1      0   7.2500  Third    man   
1         1       1  female  38.0      1      0  71.2833  First  woman   
2         1       3  female  26.0      0      0   7.9250  Third  woman   
3         1       1  female  35.0      1      0  53.1000  First  woman   
4         0       3    male  35.0      0      0   8.0500  Third    man   

   adult_male  embark_town alive  alone  Sex_Encode  embarked_Q  embarked_S  
0        True  Southampton    no  False           1       False        True   
1       False    Cherbourg   yes  False           0       False       False   
2       False  Southampton   yes   True           0       False        True   
3       False  Southampton   yes  False           0       False        True   
4        True  Southampton    no   True           1       False        True   

   age_Standardized  fare_Standardized  age_Normalized  fare_Normalized  
0         -0.565736          -0.502445        0.271174         0.014151  
1          0.663861           0.786845        0.472229         0.139136  
2         -0.258337          -0.488854        0.321438         0.015469  
3          0.433312           0.420730        0.434531         0.103644  
4          0.433312          -0.486337        0.434531         0.015713
```

#### 13. Grouping ages into age groups

**What happens:** `pd.cut()` puts each age into a group. The limits are in `bins = [0, 18, 35, 60, 100]` and the names are in `labels`:

| Age range | Group |
|---|---|
| 0 to 18 | Child |
| 18 to 35 | Young Adult |
| 35 to 60 | Adult |
| 60 to 100 | Senior |

The groups are saved in a new column called `age_Group`. For example, the 22-year-old passenger is a Young Adult, and the 38-year-old passenger is an Adult.

**Note:** This program works on the original `df`, so passengers with a missing age have no group.

```python
bins = [0, 18, 35, 60, 100]
labels = ['Child', 'Young Adult', 'Adult', 'Senior']
df['age_Group'] = pd.cut(df['age'], bins=bins, labels=labels)
df.head()
```

Output:

```text
   survived  pclass     sex   age  sibsp  parch     fare embarked  class  
0         0       3    male  22.0      1      0   7.2500        S  Third   
1         1       1  female  38.0      1      0  71.2833        C  First   
2         1       3  female  26.0      0      0   7.9250        S  Third   
3         1       1  female  35.0      1      0  53.1000        S  First   
4         0       3    male  35.0      0      0   8.0500        S  Third   

     who  adult_male deck  embark_town alive  alone    age_Group  
0    man        True  NaN  Southampton    no  False  Young Adult  
1  woman       False    C    Cherbourg   yes  False        Adult  
2  woman       False  NaN  Southampton   yes   True  Young Adult  
3  woman       False    C  Southampton   yes  False  Young Adult  
4    man        True  NaN  Southampton    no   True  Young Adult
```

### B. Functions Used: Use and Syntax

Functions already explained in Part 1 (such as `quantile()` and `mode()`) are not repeated here.

| Function | Use (what it does) | Syntax |
|---|---|---|
| `df.copy()` | Makes a separate copy so the original data stays safe. | `p = df.copy()` |
| `fillna()` | Fills the missing values with a chosen value. | `p['age'].fillna(value)` |
| `median()` | Finds the middle value of a column. | `p['age'].median()` |
| `drop()` | Removes a column (or row) from the table. | `p.drop(columns='deck')` |
| `astype()` | Changes the data type. Here True/False becomes 1/0. | `(p['sex'] == 'male').astype(int)` |
| `pd.get_dummies()` | Turns a text column into 0/1 columns (one-hot encoding). `drop_first=True` removes the first one so there is no repeated information. | `pd.get_dummies(p, columns=['embarked'], drop_first=True)` |
| `StandardScaler()` | Standardizes values so the mean is 0 and the standard deviation is 1. | `StandardScaler().fit_transform(p[cols])` |
| `MinMaxScaler()` | Normalizes values so they fit between 0 and 1. | `MinMaxScaler().fit_transform(p[cols])` |
| `between()` | Checks if each value is inside a range. It gives True or False. | `p[c].between(low, high)` |
| `Boolean filtering` | Keeps only the rows where the condition is True. | `p[p[c].between(low, high)]` |
| `pd.cut()` | Puts numbers into groups (bins) and gives each group a name. | `pd.cut(df['age'], bins=bins, labels=labels)` |

---

## 3. Visualization

🟠 *Drawing charts to understand the data*

### A. Code Written in the Lab (with Output)

#### 14. Bar chart of the age groups

**What happens:** `value_counts()` counts how many passengers are in each age group. `plt.bar()` draws one bar for each group, using a different colour from the `colors` list. The title, axis names and grid lines are added. The `barh` line is a comment, so it does not run. It shows how to draw horizontal bars.

**Result:** **Young Adult** is the biggest group and **Senior** is the smallest.

```python
counts = df['age_Group'].value_counts()
colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728']
plt.bar(counts.index, counts.values, color=colors)
# plt.barh(counts.index, counts.values, color=colors) for horizontal bar plot
plt.xlabel('Age Group')
plt.ylabel('Count')
plt.title('Distribution of Age Groups (Colored)')
plt.grid(True)
plt.show()
```

Output (graph):

![Bar chart of age groups](public/age_group_bar.png)

#### 15. Survival analysis charts (5 graphs)

**What happens:** This program draws five graphs using Seaborn. `plt.figure()` starts a new graph each time.

1. **Survival count by sex:** `countplot` with bars for each sex, split by survived (0 = no, 1 = yes). Most males did not survive, but most females survived.
2. **Survival count by passenger class:** In 1st class, more people survived than died. In 3rd class, many more died than survived.
3. **Fare distribution by survival:** a box plot of fare for survivors and non-survivors. Survivors usually paid higher fares.
4. **Age distribution by survival:** a box plot of age for both groups. The ages look quite similar, with a median of about 28 in both.
5. **Correlation matrix heatmap:** shows how strongly each pair of numeric columns is related, from -1 to 1. `survived` has a strong negative relationship with `adult_male` (-0.56), a negative one with `pclass` (-0.34) and a positive one with `fare` (0.26).

**Why:** These graphs help us see which things were linked with survival.

```python
import matplotlib.pyplot as plt

# 1. Survival by Sex
plt.figure()
sns.countplot(x="sex", hue="survived", data=df)
plt.title("Survival Count by Sex")
plt.show()

# 2. Survival by Passenger Class
plt.figure()
sns.countplot(x="pclass", hue="survived", data=df)
plt.title("Survival Count by Passenger Class")
plt.show()

# 3. Fare Distribution by Survival Status
plt.figure()
sns.boxplot(x="survived", y="fare", data=df)
plt.title("Fare Distribution by Survival")
plt.show()

# 4. Age Distribution by Survival Status
plt.figure()
sns.boxplot(x="survived", y="age", data=df)
plt.title("Age Distribution by Survival")
plt.show()

# 5. Correlation Matrix Heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Matrix")
plt.show()
```

Output (graph):

![Survival count by sex](public/survival_by_sex.png)

Output (graph):

![Survival count by passenger class](public/survival_by_class.png)

Output (graph):

![Fare distribution by survival](public/fare_boxplot.png)

Output (graph):

![Age distribution by survival](public/age_boxplot.png)

Output (graph):

![Correlation matrix heatmap](public/correlation_heatmap.png)

### B. Functions Used: Use and Syntax

Functions already explained in Parts 1 and 2 are not repeated here.

| Function | Use (what it does) | Syntax |
|---|---|---|
| `value_counts()` | Counts how many times each value appears. | `df['age_Group'].value_counts()` |
| `plt.bar()` | Draws a bar chart. `color` sets the colour of each bar. | `plt.bar(x, height, color=colors)` |
| `plt.barh()` | Draws a horizontal bar chart (it is in a comment in the lab). | `plt.barh(y, width, color=colors)` |
| `plt.xlabel() / plt.ylabel()` | Names the x axis and the y axis. | `plt.xlabel('Age Group')`<br>`plt.ylabel('Count')` |
| `plt.title()` | Adds a title to the graph. | `plt.title('Title')` |
| `plt.grid()` | Shows grid lines. | `plt.grid(True)` |
| `plt.show()` | Displays the graph. | `plt.show()` |
| `plt.figure()` | Starts a new graph. `figsize` sets the width and height. | `plt.figure(figsize=(8, 6))` |
| `sns.countplot()` | Counts the rows in each category and draws bars. `hue` splits each bar by another column. | `sns.countplot(x='sex', hue='survived', data=df)` |
| `sns.boxplot()` | Draws a box plot showing the median, the spread and the outliers. | `sns.boxplot(x='survived', y='fare', data=df)` |
| `df.corr()` | Calculates the correlation between numeric columns. `numeric_only=True` ignores text columns. | `df.corr(numeric_only=True)` |
| `sns.heatmap()` | Draws a coloured grid. `annot` writes the numbers, `cmap` sets the colours and `fmt` sets the number format. | `sns.heatmap(data, annot=True, cmap='coolwarm', fmt='.2f')` |

---

## 4. Save the Data

🟢 *Saving and checking the final data*

### A. Code Written in the Lab (with Output)

#### 16. Saving the cleaned data to a CSV file

**What happens:** `clean.to_csv('titanic_final.csv', index=False)` saves the final table `clean` (the preprocessed data with the age outliers removed) as a file named `titanic_final.csv`. `index=False` means the row numbers are not saved. A message is printed when it is done.

**Why:** We can use this file later for analysis or for training a machine learning model.

```python
# Export the entire preprocessed and outlier-cleaned DataFrame
clean.to_csv('titanic_final.csv', index=False)
print("Final dataset exported successfully to 'titanic_final.csv'!")
```

Output:

```text
Final dataset exported successfully to 'titanic_final.csv'!
```

#### 17. Checking the shape of the preprocessed data

**What happens:** `p.shape` gives the size of the preprocessed table `p`.

**Result:** It has **891 rows and 20 columns**. The columns changed from 15 to 20 because we dropped `deck`, then added `Sex_Encode`, replaced `embarked` with 2 new columns, and added 4 scaled columns.

```python
p.shape
```

Output:

```text
(891, 20)
```

### B. Functions Used: Use and Syntax

Functions already explained in earlier parts are not repeated here.

| Function | Use (what it does) | Syntax |
|---|---|---|
| `to_csv()` | Saves the table as a CSV file. `index=False` does not save the row numbers. | `clean.to_csv('titanic_final.csv', index=False)` |
| `print()` | Shows a message on the screen. | `print('message')` |
| `shape` | Gives (rows, columns). Here it is used to check the preprocessed table. | `p.shape` |

---

## Conclusion

In this lab I did EDA and preprocessing on the Titanic dataset. I loaded the data, checked its size, types, missing values and statistics, then cleaned it by filling missing values, dropping a column, encoding text, scaling numbers, removing outliers and making age groups. I also drew graphs to see how sex, class, fare and age were related to survival, and finally saved the cleaned data to a CSV file.
