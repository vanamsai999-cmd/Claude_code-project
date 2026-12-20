# Part 3: SQL: collecting and managing data from databases

*Your course files contain only SQL Server installation notes, a SQLite session and the LLM text-to-SQL app, so this part is a complete SQL course.* Every query below was run, and its real output is shown.

## 3.1 Concepts

- A **relational database** stores data in **tables** (relations) of rows (records) and columns (fields).
- A **primary key (PK)** uniquely identifies a row. A **foreign key (FK)** points to a PK in another table, and that link is what makes JOINs possible.
- **DBMS** examples: SQL Server (used in the course), PostgreSQL, MySQL, SQLite (file-based, built into Python), and cloud warehouses such as BigQuery, Snowflake and Redshift.
- SQL sub-languages:

| Group | Purpose | Commands |
|---|---|---|
| DDL (definition) | structure | `CREATE`, `ALTER`, `DROP`, `TRUNCATE` |
| DML (manipulation) | rows | `INSERT`, `UPDATE`, `DELETE` |
| DQL (query) | read | `SELECT` |
| DCL (control) | permissions | `GRANT`, `REVOKE` |
| TCL (transactions) | atomicity | `COMMIT`, `ROLLBACK`, `SAVEPOINT` |

- **ACID** transactions: Atomic (all or nothing), Consistent (constraints hold), Isolated (concurrent transactions don't interfere), Durable (committed data survives crashes).
- **Normalisation** removes redundancy. *1NF*: atomic values and no repeating groups. *2NF*: no partial dependence on part of a composite key. *3NF*: no transitive dependence, i.e. non-key columns depend only on the key.

## 3.2 The example database

```sql
CREATE TABLE departments (
    dept_id   INTEGER PRIMARY KEY,
    dept_name TEXT NOT NULL
);
CREATE TABLE employees (
    emp_id    INTEGER PRIMARY KEY,
    name      TEXT,
    dept_id   INTEGER REFERENCES departments(dept_id),   -- foreign key
    salary    REAL,
    hire_date TEXT
);
INSERT INTO departments VALUES (1,'Data Science'),(2,'Engineering'),(3,'Sales'),(4,'HR');
INSERT INTO employees VALUES
 (1,'Asha',1,85000,'2021-03-15'), (2,'Ravi',1,72000,'2022-07-01'),
 (3,'Meera',2,95000,'2019-11-20'),(4,'Kiran',2,88000,'2020-01-10'),
 (5,'Sai',1,60000,'2024-09-01'),  (6,'John',3,50000,'2018-05-05'),
 (7,'Priya',3,55000,'2023-02-14'),(8,'Arjun',NULL,40000,'2025-01-06');
```

Note that HR (dept 4) has no employees, and Arjun has no department. These two edge cases are what make the JOIN types differ.

## 3.3 SELECT, WHERE, ORDER BY

**Logical order of execution** (memorise this; it explains most SQL errors):
`FROM → JOIN → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT`.

```sql
SELECT name, salary
FROM employees
WHERE salary > 70000          -- filter rows
ORDER BY salary DESC;         -- sort
```

| name | salary |
|---|---|
| Meera | 95000 |
| Kiran | 88000 |
| Asha | 85000 |
| Ravi | 72000 |

Other filters: `BETWEEN 50000 AND 80000`, `IN (1, 2)`, `LIKE 'A%'` (starts with A), `IS NULL` (never `= NULL`), `AND / OR / NOT`, `DISTINCT`, and `LIMIT 5` (SQL Server: `SELECT TOP 5`).

## 3.4 Aggregation: GROUP BY and HAVING

```sql
SELECT dept_id, COUNT(*) AS n, AVG(salary) AS avg_sal
FROM employees
GROUP BY dept_id
HAVING COUNT(*) >= 2          -- filter GROUPS (WHERE filters rows)
ORDER BY avg_sal DESC;
```

| dept_id | n | avg_sal |
|---|---|---|
| 2 | 2 | 91500.0 |
| 1 | 3 | 72333.3 |
| 3 | 2 | 52500.0 |

*Check dept 1 by hand:* $(85000 + 72000 + 60000)/3 = 217000/3 = 72333.3$ ✓. The NULL-department group (Arjun) has only 1 row, so HAVING removes it.

Aggregates: `COUNT(*)` (counts rows), `COUNT(col)` (skips NULLs), `SUM`, `AVG`, `MIN`, `MAX`.

## 3.5 JOINs

| JOIN | Keeps |
|---|---|
| `INNER JOIN` | only matching rows in both tables |
| `LEFT JOIN` | all rows of the left table, with NULLs where there's no match |
| `RIGHT JOIN` | all rows of the right table |
| `FULL OUTER JOIN` | all rows of both |
| `CROSS JOIN` | every combination (Cartesian product) |
| Self join | a table joined to itself (e.g. employee → manager) |

```sql
-- INNER: Arjun (no dept) and HR (no staff) both disappear -> 7 rows
SELECT e.name, d.dept_name
FROM employees e INNER JOIN departments d ON e.dept_id = d.dept_id;

-- LEFT + IS NULL: the "anti-join" pattern: employees with no department
SELECT e.name FROM employees e
LEFT JOIN departments d ON e.dept_id = d.dept_id
WHERE d.dept_id IS NULL;                -- -> Arjun

-- Headcount per department INCLUDING empty ones
SELECT d.dept_name, COUNT(e.emp_id) AS n
FROM departments d LEFT JOIN employees e ON e.dept_id = d.dept_id
GROUP BY d.dept_name ORDER BY n DESC;
```

| dept_name | n |
|---|---|
| Data Science | 3 |
| Sales | 2 |
| Engineering | 2 |
| HR | **0** |

> `COUNT(e.emp_id)` gives HR **0**, but `COUNT(*)` would give **1**, because the LEFT JOIN creates one all-NULL row for HR. This is a classic interview trap.

## 3.6 Subqueries and CTEs

```sql
-- Who earns more than the company average? (avg = 545000/8 = 68125)
SELECT name, salary FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);
-- Asha 85000, Ravi 72000, Meera 95000, Kiran 88000

-- CTE (WITH ...): who earns more than THEIR department's average?
WITH dept_avg AS (
    SELECT dept_id, AVG(salary) AS a FROM employees GROUP BY dept_id
)
SELECT e.name, e.salary, ROUND(d.a, 0) AS dept_avg
FROM employees e JOIN dept_avg d ON e.dept_id = d.dept_id
WHERE e.salary > d.a;
```

| name | salary | dept_avg |
|---|---|---|
| Asha | 85000 | 72333 |
| Meera | 95000 | 91500 |
| Priya | 55000 | 52500 |

## 3.7 Window functions

A window function computes over a set of rows **without collapsing them** (unlike GROUP BY).

```sql
SELECT name, dept_id, salary,
       RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rk
FROM employees WHERE dept_id IS NOT NULL;
```

| name | dept | salary | rk |
|---|---|---|---|
| Asha | 1 | 85000 | 1 |
| Ravi | 1 | 72000 | 2 |
| Sai | 1 | 60000 | 3 |
| Meera | 2 | 95000 | 1 |
| Kiran | 2 | 88000 | 2 |
| Priya | 3 | 55000 | 1 |
| John | 3 | 50000 | 2 |

- `ROW_NUMBER()` numbers rows 1, 2, 3, 4 with no ties.
- `RANK()` gives 1, 2, 2, 4 (it skips after a tie).
- `DENSE_RANK()` gives 1, 2, 2, 3.
- `LAG(col)` and `LEAD(col)` read the previous or next row (month-on-month change).
- `SUM(col) OVER (ORDER BY date)` gives a running total. Ordered by hire date this is 50000 (John), 145000 (+Meera), 233000, 318000, 390000, 445000, 505000.
- **Top-N per group** pattern: compute `ROW_NUMBER() OVER (PARTITION BY g ORDER BY x DESC)` in a CTE, then filter `WHERE rn <= N`.

## 3.8 CASE, NULL handling, modifying data, indexes

```sql
SELECT name,
       CASE WHEN salary >= 80000 THEN 'High'
            WHEN salary >= 55000 THEN 'Mid'
            ELSE 'Low' END AS band,
       COALESCE(dept_id, 0) AS dept      -- replace NULL
FROM employees;

UPDATE employees SET salary = salary * 1.10 WHERE dept_id = 1;
DELETE FROM employees WHERE emp_id = 8;
ALTER TABLE employees ADD COLUMN email TEXT;
CREATE INDEX idx_emp_dept ON employees(dept_id);   -- speeds up joins and filters on dept_id
```

An **index** is like a book's index (a B-tree). Lookups go from $O(n)$ to $O(\log n)$, at the cost of slower writes and extra storage. **Views** (`CREATE VIEW v AS SELECT …`) are saved queries.

## 3.9 SQL from Python (as in the course's `Sqlite_Session` notebook)

```python
import sqlite3, pandas as pd
conn = sqlite3.connect("company.db")
cur = conn.cursor()
cur.execute("SELECT name, salary FROM employees WHERE salary > ?", (70000,))  # parameterised
rows = cur.fetchall()

df = pd.read_sql("SELECT * FROM employees", conn)     # straight into pandas
df.to_sql("employees_copy", conn, if_exists="replace", index=False)
conn.commit(); conn.close()

# SQL Server (the course database) via SQLAlchemy:
# from sqlalchemy import create_engine
# engine = create_engine("mssql+pyodbc://user:pwd@server/db?driver=ODBC+Driver+17+for+SQL+Server")
# df = pd.read_sql("SELECT ...", engine)
```

> **Always use `?` placeholders** for values, never f-strings. String-building lets an attacker inject SQL (`'; DROP TABLE employees; --`).

**pandas ↔ SQL dictionary:** `df[df.salary > 70000]` = `WHERE`; `df.groupby('dept_id').salary.mean()` = `GROUP BY`; `pd.merge(a, b, on='dept_id', how='left')` = `LEFT JOIN`; `df.sort_values('salary')` = `ORDER BY`; `df.groupby('dept_id').salary.rank(ascending=False)` = `RANK() OVER (PARTITION BY …)`.



# Part 4: Data analysis: cleaning, analysing and understanding data (EDA)

This part follows the course's EDA sessions 1–8: *loading → numerical analysis → categorical analysis → bivariate/multivariate → encoding → scaling → missing values → transformations.*

## 4.1 The five-minute audit (EDA Session 1)

```python
import pandas as pd, numpy as np
df = pd.read_csv("Visadataset.csv")
df.shape            # rows, columns
df.head()           # first rows
df.info()           # dtypes + non-null counts -> spots missing values and wrong types
df.describe()       # numeric summary: count, mean, std, min, quartiles, max
df.describe(include="object")      # categorical: count, unique, top, freq
df.isnull().sum()   # missing values per column
df.duplicated().sum()
df.nunique()        # cardinality (IDs have nunique == len(df))
cat_cols = df.select_dtypes(include="object").columns
num_cols = df.select_dtypes(exclude="object").columns
```

## 4.2 Univariate analysis

**Numerical columns (Session 3).** Look at the centre (mean, median), the spread (SD, IQR), the shape (skew, kurtosis), outliers (box plot / IQR rule) and the distribution (histogram + KDE).

```python
import matplotlib.pyplot as plt, seaborn as sns
for c in num_cols:
    print(c, "skew=%.2f" % df[c].skew(), "kurt=%.2f" % df[c].kurt())
    fig, ax = plt.subplots(1, 2, figsize=(10, 3))
    sns.histplot(df[c], kde=True, ax=ax[0]); sns.boxplot(x=df[c], ax=ax[1])
```

Skew interpretation: $\lvert\text{skew}\rvert < 0.5$ is roughly symmetric, 0.5–1 is moderate, and $> 1$ is highly skewed (consider a transformation).

**Categorical columns (Session 2).** Look at the frequency and relative frequency (`value_counts(normalize=True)`), bar or pie charts, rare categories (group them into "Other"), and class imbalance in the target.

## 4.3 Bivariate and multivariate analysis (Session 4)

| Pair | Numeric summary | Plot |
|---|---|---|
| Numeric–numeric | Pearson / Spearman correlation | scatter, heatmap, pairplot |
| Categorical–numeric | group means; t-test / ANOVA | box/violin plot per category |
| Categorical–categorical | crosstab; $\chi^2$ test | stacked or grouped bar |

```python
df.corr(numeric_only=True)
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
pd.crosstab(df["education_of_employee"], df["case_status"], normalize="index")
df.groupby("continent")["prevailing_wage"].agg(["mean", "median", "count"])
sns.pairplot(df[num_cols.tolist() + ["case_status"]], hue="case_status")
```

## 4.4 Missing values (Session 7)

**Types:** MCAR (missing completely at random), MAR (missingness depends on other observed columns), MNAR (depends on the missing value itself, e.g. high earners hiding their income).

| Strategy | When |
|---|---|
| Drop rows | few missing (< 5%) and MCAR |
| Drop the column | most values missing (> 60–70%) and not important |
| Mean imputation | numeric and roughly symmetric |
| **Median** imputation | numeric and skewed or with outliers |
| Mode / "Missing" category | categorical |
| KNN / iterative (model-based) imputation | relationships between columns matter |
| Add a missing-indicator column | when missingness itself is informative (MNAR) |

```python
from sklearn.impute import SimpleImputer, KNNImputer
df["age"] = df["age"].fillna(df["age"].median())
df["city"] = df["city"].fillna(df["city"].mode()[0])
num_imp = SimpleImputer(strategy="median")        # use inside a Pipeline (fit on train only)
```

## 4.5 Encoding categorical variables (Session 5)

| Encoder | Output | Use for |
|---|---|---|
| **One-hot** (`OneHotEncoder`, `pd.get_dummies`) | one 0/1 column per category | **nominal** data, low cardinality |
| **Ordinal** (`OrdinalEncoder` with an order) | 0, 1, 2… respecting the order | **ordinal** data: High School < Bachelor's < Master's < Doctorate |
| Label (`LabelEncoder`) | 0, 1, 2… arbitrary | the **target** $y$ only |
| Frequency / target encoding | count or mean of the target | high cardinality (target encoding needs CV to avoid leakage) |

*Why not label-encode a nominal input?* Africa = 0, Asia = 1, Europe = 2 tells a linear model that Europe = 2 × Asia, which is meaningless. **Dummy-variable trap:** with $k$ one-hot columns plus an intercept, the columns sum to 1, giving perfect multicollinearity. Use `drop="first"` for linear models.

## 4.6 Scaling (Session 6) and transformations (Session 8)

These are covered in §2.8. In short: models that depend on distances or gradients need scaling (KNN, SVM, K-means, PCA, linear/logistic regression with regularisation, neural nets). Tree models don't.

## 4.7 Putting it together: a leak-free preprocessing pipeline

```python
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

df = pd.read_csv("Visadataset.csv")
X = df.drop(columns=["case_id", "case_status"])
y = (df["case_status"] == "Certified").astype(int)

num = ["no_of_employees", "yr_of_estab", "prevailing_wage"]
nominal = ["continent", "region_of_employment", "unit_of_wage",
           "has_job_experience", "requires_job_training", "full_time_position"]
ordinal = ["education_of_employee"]
edu_order = [["High School", "Bachelor's", "Master's", "Doctorate"]]

pre = ColumnTransformer([
    ("num", Pipeline([("imp", SimpleImputer(strategy="median")),
                      ("sc", StandardScaler())]), num),
    ("nom", OneHotEncoder(handle_unknown="ignore", drop="first"), nominal),
    ("ord", OrdinalEncoder(categories=edu_order), ordinal),
])
model = Pipeline([("pre", pre), ("clf", LogisticRegression(max_iter=1000))])

X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
model.fit(X_tr, y_tr)                 # every step is fitted on TRAIN only
print(model.score(X_te, y_te))        # about 0.73 accuracy on the visa data
```



# Part 5: Data visualisation: Python, Power BI and Tableau

*Your course covers matplotlib/seaborn inside the EDA notebooks. Power BI and Tableau are not in the files, so they are covered in full here.*

## 5.1 Choosing the right chart

| Question | Chart |
|---|---|
| Compare categories | bar (horizontal if the labels are long) |
| Change over time | line; area for cumulative totals |
| Distribution | histogram, KDE, box or violin plot |
| Relationship between two numbers | scatter (+ trend line); bubble for a third variable |
| Part of a whole | stacked bar, or a pie/donut only for ≤ 5 slices |
| Correlation matrix | heatmap |
| Geography | filled map (choropleth), point map |
| A single KPI | card / big number, with a comparison to target |

**Design rules** (Cole Nussbaumer Knaflic's *Storytelling with Data*): one message per chart; a title that *states the insight* ("Sales fell 12% in Q3"), not just the topic; remove chart junk (3D effects, heavy gridlines); use colour only to highlight; start bar axes at zero; label directly instead of using legends where possible.

## 5.2 matplotlib and seaborn

```python
import matplotlib.pyplot as plt, seaborn as sns
df = sns.load_dataset("tips")

fig, axes = plt.subplots(2, 2, figsize=(11, 8))
sns.histplot(df["total_bill"], kde=True, ax=axes[0, 0]).set_title("Distribution of bill")
sns.boxplot(data=df, x="day", y="total_bill", ax=axes[0, 1]).set_title("Bill by day")
sns.scatterplot(data=df, x="total_bill", y="tip", hue="time", ax=axes[1, 0])
sns.barplot(data=df, x="day", y="tip", estimator="mean", errorbar=None, ax=axes[1, 1])
plt.tight_layout(); plt.savefig("eda.png", dpi=150)

# Matplotlib object API essentials
fig, ax = plt.subplots()
ax.plot([1, 2, 3], [2, 4, 3], marker="o", label="sales")
ax.set(xlabel="Quarter", ylabel="£m", title="Sales peaked in Q2"); ax.legend()
```

Interactive charts: `plotly.express` (`px.scatter(df, x=..., y=..., color=...)`) gives hover and zoom for free, and fits straight into Streamlit dashboards (Part 7).

## 5.3 Power BI

Power BI Desktop (free, Windows) has three views: **Report** (canvas), **Data** (tables) and **Model** (relationships). The workflow is: **Get data → Transform (Power Query) → Model → DAX measures → Visuals → Publish to the Power BI Service → Share and schedule refresh.**

**Step 1: Get data.** Excel/CSV, SQL Server (*Import* copies the data; *DirectQuery* queries it live), web, SharePoint and so on.

**Step 2: Power Query (the "M" language) for cleaning.** Remove columns, change types, split columns, fill down, replace values, unpivot (wide → long), merge queries (= SQL JOIN), append queries (= UNION), group by. Every step is recorded under *Applied Steps*, so the cleaning is repeatable on refresh.

**Step 3: Data modelling (the star schema).** Put one central **fact table** (transactions: `Sales[OrderID, DateKey, ProductKey, Qty, Amount]`) at the centre. Surround it with **dimension tables** (`Date`, `Product`, `Customer`), linked one-to-many (1 → \*) from dimension to fact. Use a dedicated **Date table**, marked as a date table, for time intelligence. Keep filter direction single unless you truly need both.

**Step 4: DAX (Data Analysis Expressions).**

| | Calculated column | Measure |
|---|---|---|
| Computed | row by row at refresh, stored | at query time, in the filter context of the visual |
| Example | `Profit = Sales[Amount] - Sales[Cost]` | `Total Sales = SUM(Sales[Amount])` |
| Use | slicing and grouping | aggregations in visuals (prefer measures) |

```dax
Total Sales   = SUM ( Sales[Amount] )
Total Orders  = DISTINCTCOUNT ( Sales[OrderID] )
Avg Order Val = DIVIDE ( [Total Sales], [Total Orders] )          -- DIVIDE avoids /0 errors
Sales UK      = CALCULATE ( [Total Sales], Customer[Country] = "UK" )
Sales YTD     = TOTALYTD ( [Total Sales], 'Date'[Date] )
Sales LY      = CALCULATE ( [Total Sales], SAMEPERIODLASTYEAR ( 'Date'[Date] ) )
YoY %         = DIVIDE ( [Total Sales] - [Sales LY], [Sales LY] )
% of All      = DIVIDE ( [Total Sales], CALCULATE ( [Total Sales], ALL ( Product ) ) )
Big Orders    = SUMX ( FILTER ( Sales, Sales[Amount] > 1000 ), Sales[Amount] )
```

**Worked example: filter context.** Suppose Sales holds 2025 orders totalling £400k (UK £150k, India £250k) and 2026 orders totalling £500k (UK £200k, India £300k). In a table visual with Year on rows and a slicer set to Country = UK:

| Year | Total Sales | Sales LY | YoY % |
|---|---|---|---|
| 2025 | 150k | – | – |
| 2026 | 200k | 150k | $\frac{200-150}{150} = 33.3\%$ |

`% of All` for a product: **CALCULATE** *changes* the filter context, and `ALL(Product)` removes the product filter from the denominator. So if UK Laptops are £80k of UK 2026 sales, the measure shows $80/200 = 40\%$.

**Key ideas:** **row context** (iterators such as `SUMX` and calculated columns go row by row) vs **filter context** (the slicers, rows and columns of the visual). `CALCULATE` is the only function that modifies filter context, and it turns row context into filter context (*context transition*).

**Step 5: Visuals and interactivity.** Cards (KPIs), line charts (trends), clustered bars, matrix (a pivot table), maps, slicers (filters), drill-down hierarchies (Year → Quarter → Month), tooltips, bookmarks, and **row-level security** (users see only their region's rows).

**Step 6: Publish.** Publish to the Power BI Service. Build a dashboard by pinning visuals, schedule refresh (through a gateway for on-premises SQL), and share through workspaces or apps.

## 5.4 Tableau

**Core concepts.**

- **Dimensions** (blue, discrete) categorise; **measures** (green, continuous) are aggregated (SUM, AVG).
- **Marks card**: Colour, Size, Label, Detail, Tooltip. **Shelves**: Columns, Rows, Filters, Pages.
- Data sources can be *Live* or an *Extract* (.hyper, faster). Tables are combined with **Relationships** (the default, flexible), Joins, Unions or Blending.
- Objects: Worksheet (one chart) → **Dashboard** (several sheets plus filters and actions) → **Story** (a sequence of dashboards).

**Calculated fields.**

```text
Profit Ratio      = SUM([Profit]) / SUM([Sales])
Order Size        = IF [Sales] > 1000 THEN "Large" ELSE "Small" END
Days to Ship      = DATEDIFF('day', [Order Date], [Ship Date])
Running Total     = RUNNING_SUM(SUM([Sales]))              // table calculation
YoY Growth        = (ZN(SUM([Sales])) - LOOKUP(ZN(SUM([Sales])), -1))
                    / ABS(LOOKUP(ZN(SUM([Sales])), -1))
```

**Level of Detail (LOD) expressions** compute at a granularity different from the view:

```text
{ FIXED [Customer ID] : MIN([Order Date]) }      // each customer's first order date (cohorts)
{ FIXED [Region] : SUM([Sales]) }                // region total, whatever is in the view
{ INCLUDE [Customer ID] : SUM([Sales]) }         // finer than the view, then re-aggregated
{ EXCLUDE [Sub-Category] : SUM([Sales]) }        // coarser than the view
```

*Worked example.* The view shows Sub-Category sales in the West region: Phones £100k, Chairs £60k, Tables £40k. Then `SUM([Sales]) / SUM({FIXED [Region] : SUM([Sales])})` gives Phones $100/200 = 50\%$, Chairs 30%, Tables 20%: each sub-category's share of its region.

**Building a dashboard (step by step):**

1. Connect to the data and check the types (dates, geography).
2. Sheet 1 is a KPI: drag Sales onto Text and format it.
3. Sheet 2 is a trend: Order Date (continuous month) on Columns, SUM(Sales) on Rows, as a line.
4. Sheet 3 is a map: State (geo role), with Profit Ratio on Colour.
5. Sheet 4 is a bar chart: Sub-Category by Sales, sorted, with Profit on Colour (a diverging palette shows the loss-makers in red).
6. Combine them in a Dashboard, add a Region filter applied to all sheets, add a *filter action* (clicking a state filters the other sheets), and add a title stating the insight.
7. Publish to Tableau Public or Tableau Server/Cloud.

**Power BI vs Tableau:** Power BI is cheaper, integrates with Microsoft/Excel, and has DAX for powerful modelling. Tableau is more flexible for visual exploration and design, with strong LOD expressions. The concepts (star schema, measures vs dimensions, filter context vs LOD) transfer directly between them.


