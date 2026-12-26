# Day 1: How a project works, your tools, and Python for data

Today's goal: understand the shape of every data science project, set up everything you need (including SQL), and be able to load a dataset and ask it simple questions with Python and pandas.

## 1.1 What a data science project actually is

::: terms
**Key terms for §1.1**

| Term | Meaning |
|---|---|
| **Data science** | Using data, statistics and code to answer questions and make predictions. |
| **Stakeholder** | The person who will *use* your answer (a manager, a client, a doctor). |
| **Dataset** | A table of data: each **row** is one thing (one visa application), each **column** is one fact about it (its wage). |
| **Target** | The column you want to predict (here `case_status`). Also called the *label* or *y*. |
| **Feature** | A column used to make the prediction (education, wage...). Also called a *variable* or *X*. |
| **Model** | A formula or set of rules learnt from data that turns features into a prediction. |
| **CRISP-DM** | The standard six-step process for data projects (1999), still the most widely used. |
| **Deployment** | Putting the result to use: a report, a dashboard, or a model running inside an app. |
:::

::: idea
**In plain English.** A project is a loop: understand the question → understand the data → clean it → model it → check the model is genuinely good → hand it over. You will often loop back (for example, the model shows you a data problem you missed).
:::

**The six CRISP-DM steps, with the visa example.**

| Step | What you do | Visa example |
|---|---|---|
| **1. Business understanding** | Pin down the question, who will use the answer, and what "success" means. | "An immigration consultancy wants to know which applications are at risk of denial, so they can advise clients early. Success: catch most at-risk cases." |
| **2. Data understanding** | Load the data, look at every column, find problems. | 25,480 rows, 12 columns; 67% Certified; 33 employee counts are negative; the wage column mixes units (hour, week, month, year). |
| **3. Data preparation** | Clean, fix, create new features, split into training and test data. | Fix the negative employee counts; turn year founded into company age; encode text columns as numbers. (Converting every wage to a yearly figure looks sensible, but §3.1 shows why it would be a mistake here.) |
| **4. Modelling** | Try a simple baseline, then better models. | Always-say-Certified baseline (66.8% accurate), then logistic regression, then a random forest. |
| **5. Evaluation** | Judge the model fairly on data it has never seen, using a metric that matches the business goal. | Random forest: 74% accuracy, but it catches only about half of the denials, so we tune it (Day 6) to catch more. |
| **6. Deployment** | Report, dashboard or app; monitor it over time. | A one-page report for the consultancy, and a small Streamlit app that scores a new application. |

**The three jobs you'll hear about.**

- **Data analyst:** mostly steps 1–3 plus reporting. Tools: SQL, Excel, Power BI/Tableau, some Python.
- **Data scientist:** all six steps, with the emphasis on steps 3–5 (statistics and machine learning).
- **ML engineer:** step 6. Makes models run reliably in real software (APIs, Docker, monitoring).

**Four kinds of question, and the tool each needs.** Recognising which kind you've been given is half of any project:

| Question type | Example | What you'll use |
|---|---|---|
| **Describe** what happened | "What was revenue per month?" | SQL, pandas, charts, dashboards (Days 1–3) |
| **Explain** why | "Does job experience change the approval rate?" | Statistics: comparisons, tests, correlation (Day 2) |
| **Predict** a number or a category | "Will this application be certified?" | Machine learning (Day 4) |
| **Generate or understand text** | "Answer questions about this 200-page policy document." | LLMs and RAG (Day 5) |

::: practice
**✎ Practice 1.1** (answers: A1.1)

1. A hospital wants to predict how many days each patient will stay. What is the target? Name three sensible features. Which of the four question types is it?
2. Put these in CRISP-DM order: "train a random forest", "ask the manager what decision the model will support", "remove duplicate rows", "check accuracy on the test set", "build a dashboard".
3. Why is "always predict Certified" a useful thing to compute before building any visa model?
:::

## 1.2 Your toolkit, and how to set up SQL

::: terms
**Key terms for §1.2**

| Term | Meaning |
|---|---|
| **Python** | The main programming language for data science. |
| **Library** | A package of ready-made code you import, such as pandas. |
| **Notebook** | A document mixing code cells, their output and notes (Jupyter, Google Colab). |
| **SQL** | Structured Query Language: the language for asking questions of databases. |
| **DBMS** | Database management system: the software that stores data and runs SQL (SQLite, MySQL, PostgreSQL, SQL Server). |
| **GUI** | A program with windows and buttons, as opposed to typing commands. |
| **BI tool** | Business-intelligence software for dashboards (Power BI, Tableau). |
:::

::: idea
**In plain English.** You need four things: somewhere to write Python (Colab, nothing to install), somewhere to practise SQL, a dashboard tool, and (later) Git. That's it.
:::

**The libraries you'll use, and what each is for.**

| Library | Job | Day |
|---|---|---|
| `numpy` | Fast maths on arrays of numbers | 1 |
| `pandas` | Tables (DataFrames): load, clean, filter, group | 1, 3 |
| `matplotlib`, `seaborn` | Charts | 3 |
| `scipy.stats` | Statistical tests | 2 |
| `scikit-learn` (`sklearn`) | Machine learning: preprocessing, models, metrics | 4 |
| `tensorflow.keras` | Neural networks | 5 |
| `langchain`, `chromadb` | LLM apps and RAG | 5 |
| `streamlit`, `fastapi`, `joblib` | Deployment | 5 |

### What to download for SQL

You have three options. **Start with Option A today**: it's the quickest and it's what the course's `Sqlite_Session` notebook uses. Add Option C only if your course or a job asks for SQL Server specifically.

**Option A: nothing to install (SQLite in Colab).** Python comes with SQLite built in. In Colab:

```python
import sqlite3
con = sqlite3.connect("shop.db")      # creates the database file if it doesn't exist
con.execute("CREATE TABLE IF NOT EXISTS t (x INTEGER)")
print(con.execute("SELECT sqlite_version()").fetchone())
```

Or use the `%%sql` magic: run `%load_ext sql` then `%sql sqlite:///shop.db`, and any cell starting with `%%sql` is pure SQL. (If `%load_ext sql` fails, run `!pip install ipython-sql` first.)

**Option B: DB Browser for SQLite (recommended desktop app, free, about 20 MB).**

1. Go to **sqlitebrowser.org/dl/** (the official site; avoid third-party download sites).
2. Windows: download the **64-bit "Standard installer"** (`DB.Browser.for.SQLite-…-win64.msi`) and run it. Mac: the `.dmg`, or `brew install --cask db-browser-for-sqlite`.
3. Open it → **New Database** → save as `shop.db` → cancel the "create table" pop-up → click the **Execute SQL** tab, paste the script from §2.6, press ▶ (or Ctrl+Return).
4. The **Browse Data** tab shows the tables like a spreadsheet.

**Option C: Microsoft SQL Server (what the course's installation sheet uses; Windows only).**

1. **SQL Server 2022 Developer** or **Express** edition, both free, from Microsoft's official *SQL Server downloads* page. Choose the **Basic** installation type. (Express is limited to 10 GB per database, which is plenty for learning.)
2. **SSMS** (SQL Server Management Studio), the program you type queries into, also free, from Microsoft's *Download SSMS* page on learn.microsoft.com. Its installer opens the Visual Studio Installer, which finishes the set-up.
3. Open SSMS → **Connect** → server name `localhost\SQLEXPRESS` (Express) or `localhost` (Developer) → Windows Authentication → **Connect** → **New Query**.

SQL Server's dialect (T-SQL) differs a little from SQLite: `SELECT TOP 5 …` instead of `… LIMIT 5`, and `FORMAT(order_date,'yyyy-MM')` instead of `substr(order_date,1,7)`. Everything else in this guide works unchanged.

**Free online practice (nothing to install):** **sqlbolt.com** has 18 short interactive lessons with exercises in the browser. Do lessons 1–12 after §2.7.

**Other downloads (later in the week).** **Power BI Desktop** (free, Windows, from the Microsoft Store) for §3.6; Tableau Public (free) if you're on a Mac. **Git** from git-scm.com and a free **GitHub** account for §5.7. **VS Code** if you want to write `.py` files for Streamlit/FastAPI on your own laptop.

::: practice
**✎ Practice 1.2** (answers: A1.2)

1. Install DB Browser for SQLite (or use Option A in Colab). Create `shop.db` and run `SELECT 1 + 1;`. What do you get?
2. Which library would you import to (a) draw a histogram, (b) run a t-test, (c) train a decision tree, (d) read an Excel file?
3. In SQL Server, how would you write `SELECT * FROM orders LIMIT 3;`?
:::

::: watch
**▶ Watch / read:** SQLBolt (sqlbolt.com), lessons 1–4, about 30 minutes. The course's own `Installation Materials/SQL_Server_Installation.docx` links a video walk-through of Option C.
:::

## 1.3 Python basics you need for data

::: terms
**Key terms for §1.3**

| Term | Meaning |
|---|---|
| **Variable** | A name that points to a value: `wage = 85000`. |
| **Data type** | The kind of value: `int` (whole number), `float` (decimal), `str` (text), `bool` (True/False). |
| **List** | An ordered collection: `[3, 5, 7]`. Positions start at **0**. |
| **Dictionary (dict)** | Pairs of key → value: `{"Hour": 2080, "Year": 1}`. Look things up by key. |
| **Loop** | Repeats code for each item: `for x in items:`. |
| **Condition** | Runs code only if something is true: `if x > 0:`. |
| **Function** | A named, reusable block of code with inputs (arguments) and an output (`return`). |
| **Indentation** | The 4 spaces at the start of a line. In Python they decide which lines belong to a loop, `if` or function. |
:::

::: idea
**In plain English.** For data work you need only a small part of Python: store values, keep them in lists and dictionaries, repeat things with loops, make decisions with `if`, and package steps into functions. pandas does the heavy lifting.
:::

```python
# 1. Variables and types
wage = 25.5                 # a float
unit = "Hour"               # a str
full_time = True            # a bool
print(type(wage), wage * 2080)    # <class 'float'> 53040.0

# 2. Lists: ordered, positions start at 0
wages = [25.5, 80000, 1500]
print(wages[0], wages[-1], len(wages))   # 25.5  1500  3

# 3. Dictionaries: look up by key
per_year = {"Hour": 2080, "Week": 52, "Month": 12, "Year": 1}
print(per_year["Week"])                  # 52

# 4. A loop with a condition
for w in wages:
    if w < 100:
        print(w, "looks like an hourly wage")

# 5. A function
def annual(wage, unit):
    """Convert a wage to a yearly figure."""
    return wage * per_year[unit]

print(annual(25.5, "Hour"))              # 53040.0

# 6. List comprehension: build a list in one line
annual_list = [annual(w, u) for w, u in zip([25.5, 1500], ["Hour", "Month"])]
print(annual_list)                       # [53040.0, 18000]
```

**Line by line.**

- `type(wage)` tells you a value's type. `wage * 2080` uses 2,080 working hours a year (40 hours × 52 weeks), the standard US convention. (This is a Python exercise. §3.1 shows that the visa file's "hourly" wages are not really hourly, so the real project does *not* convert them.)
- `wages[-1]` counts from the end: the last item. `len()` gives the length.
- `per_year["Week"]` looks up the key `"Week"`. A missing key raises a `KeyError`.
- `for w in wages:` runs the indented lines once per item. `if w < 100:` filters.
- `def annual(wage, unit):` defines a function; `return` sends the answer back. The text in triple quotes is a *docstring* describing it.
- `zip(a, b)` pairs up two lists item by item. `[f(x) for x in …]` is a **list comprehension**, a compact loop that builds a list.

**Common errors and what they mean.** `NameError: name 'pd' is not defined` means you forgot `import pandas as pd` (or restarted Colab and need to rerun the import cell). `IndentationError` means the spaces at the start of lines don't line up. `TypeError: can only concatenate str (not "int") to str` means you tried `"a" + 5`; use `f"a{5}"` instead.

::: practice
**✎ Practice 1.3** (answers: A1.3)

1. **Predict, then run:** what does `x = [10, 20, 30, 40]; print(x[1], x[-2], x[1:3])` print?
2. Write a function `grade(score)` that returns `"Pass"` if the score is at least 40 and `"Fail"` otherwise. Test it on 39 and 40.
3. Using `per_year` from above and a loop, print the annual value of a 20.00 wage in each of the four units.
4. What is wrong with `if wage > 100 print("yearly")`? Fix it.
:::

## 1.4 NumPy: fast maths on whole arrays

::: terms
**Key terms for §1.4**

| Term | Meaning |
|---|---|
| **Array** | NumPy's list of numbers, all of the same type, that supports maths on every item at once. |
| **Vectorisation** | Doing an operation on a whole array without writing a loop: `a * 2`. Much faster than a loop. |
| **Shape** | The size of an array: `(5,)` is 5 numbers; `(3, 2)` is 3 rows by 2 columns. |
| **Axis** | The direction of an operation: `axis=0` goes down the rows (one result per column); `axis=1` goes across (one result per row). |
| **Boolean mask** | An array of True/False used to pick items: `a[a > 3]`. |
:::

::: idea
**In plain English.** A NumPy array is a list that understands maths. `prices * 1.2` adds 20% to every price at once. pandas columns are NumPy arrays underneath, so everything here works on pandas too.
:::

```python
import numpy as np

a = np.array([2, 4, 4, 4, 5, 5, 7, 9])
print(a.mean(), np.median(a), a.std())   # 5.0  4.5  2.0
print(a * 10)                            # [20 40 40 40 50 50 70 90]
print(a[a > 4])                          # [5 5 7 9]
print((a > 4).mean())                    # 0.5  -> half the values are above 4

m = np.array([[1, 2], [3, 4], [5, 6]])   # 3 rows, 2 columns
print(m.shape)                           # (3, 2)
print(m.sum(axis=0), m.sum(axis=1))      # [ 9 12]  [ 3  7 11]
```

**Line by line.**

- `a.mean()` is the average; `np.median(a)` the middle value; `a.std()` the standard deviation (§2.1 explains it; we'll check 2.0 by hand there).
- `a * 10` multiplies every element: that's vectorisation.
- `a > 4` gives `[False, False, False, False, True, True, True, True]`. Using it inside `a[...]` keeps only the True positions.
- `(a > 4).mean()` is a trick worth remembering: True counts as 1 and False as 0, so the mean of a mask is **the proportion that is True**.
- `axis=0` collapses the rows (column totals 1+3+5=9 and 2+4+6=12); `axis=1` collapses the columns (row totals 3, 7, 11).

::: practice
**✎ Practice 1.4** (answers: A1.4)

1. For `b = np.array([3, 8, 1, 6, 2])`, predict `b.max()`, `b.argmax()` (the *position* of the max), `b[b % 2 == 0]` and `(b > 2).sum()`.
2. Wages `w = np.array([20, 30, 50000])` with units `u = np.array(["Hour","Hour","Year"])`. Use `np.where(u == "Hour", w * 2080, w)` and say what it returns.
3. For `m` above, what is `m.mean(axis=0)`?
:::

## 1.5 pandas: tables you can question

::: terms
**Key terms for §1.5**

| Term | Meaning |
|---|---|
| **DataFrame** | pandas' table: rows and named columns. Usually called `df`. |
| **Series** | One column of a DataFrame. |
| **Index** | The row labels (0, 1, 2, … by default). |
| **dtype** | A column's data type: `int64`, `float64`, `object`/`str` (text), `bool`, `datetime64`. |
| **Filter** | Keep only rows meeting a condition: `df[df["wage"] > 50000]`. |
| **groupby** | Split rows into groups, compute something for each, combine: "approval rate per education level". |
| **value_counts** | Count how often each value appears in a column. |
| **NaN** | "Not a Number": pandas' marker for a missing value. |
:::

::: idea
**In plain English.** pandas is Excel inside Python. You load a table, look at it, pick rows and columns, add new columns, and summarise by group. Almost every question about a dataset is a filter, a group-by, or both.
:::

```python
import pandas as pd

df = pd.read_csv("Visadataset.csv")     # upload the file to Colab first

df.shape                 # (25480, 12): rows, columns
df.head()                # first 5 rows
df.info()                # each column's dtype and number of non-missing values
df.describe()            # count, mean, std, min, quartiles, max of numeric columns
df["case_status"].value_counts(normalize=True)   # Certified 0.668, Denied 0.332
```

**Asking questions.** Each line answers one question:

```python
# Select columns
df[["education_of_employee", "case_status"]].head()

# Filter rows: applications with a doctorate
phd = df[df["education_of_employee"] == "Doctorate"]
len(phd)                                                    # 2192

# Two conditions: & means AND, | means OR; brackets are required
df[(df["has_job_experience"] == "Y") & (df["unit_of_wage"] == "Hour")]

# New column: 1 if certified, 0 if not
df["certified"] = (df["case_status"] == "Certified").astype(int)

# Group by: approval rate for each education level
df.groupby("education_of_employee")["certified"].mean().sort_values()
```

Output of the last line:

| education_of_employee | certified |
|---|---|
| High School | 0.340 |
| Bachelor's | 0.622 |
| Master's | 0.786 |
| Doctorate | 0.872 |

**Line by line.**

- `pd.read_csv` reads a comma-separated file into a DataFrame. `pd.read_excel` reads `.xlsx` files.
- `df.info()` is the first thing to run on any dataset: it shows text columns stored as numbers (or vice versa) and which columns have missing values.
- `df[["a", "b"]]` (double brackets) selects several columns. `df["a"]` (single) gives one column as a Series.
- `df[condition]` keeps rows where the condition is True. With two conditions, wrap each in brackets and use `&`/`|`, not `and`/`or`.
- `.astype(int)` turns True/False into 1/0, so `.mean()` gives a proportion (the same trick as §1.4).
- `groupby("education_of_employee")["certified"].mean()` means: split the rows by education, take the `certified` column in each group, average it. **This one line is already a finding**: approval rises steadily with education, from 34% to 87%.

**`loc` and `iloc`.** `df.loc[rows, columns]` selects by *label* or condition: `df.loc[df["no_of_employees"] < 0, "no_of_employees"]`. `df.iloc[0:5, 0:3]` selects by *position*: the first five rows and first three columns.

::: practice
**✎ Practice 1.5** (answers: A1.5)

1. Load `Visadataset.csv`. How many applications have `unit_of_wage == "Hour"`? What percentage of those were certified?
2. Using `groupby`, find the approval rate for `has_job_experience` Y and N. What does it suggest?
3. How many rows have a negative `no_of_employees`? (Hint: `(df["no_of_employees"] < 0).sum()`.) Why is that a problem?
4. Which continent has the most applications? Use `value_counts()`.
:::

::: watch
**▶ Watch / read:** Kaggle Learn's free **Pandas** micro-course (about 4 hours, runs in the browser). Corey Schafer's "Pandas Tutorials" playlist on YouTube, videos 1–6.
:::
