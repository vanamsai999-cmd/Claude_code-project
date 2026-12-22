# Part 3: SQL: collecting and managing data from databases

*Your course files contain only SQL Server installation notes, a SQLite session and the LLM text-to-SQL app, so this part is a complete SQL course.* Every query below was run, and its real output is shown.


## 3.1 Concepts

::: terms
**Key terms for §3.1**

| Term | Meaning |
|---|---|
| **DBMS / RDBMS** | (Relational) Database Management System: the software, e.g. SQL Server, PostgreSQL, MySQL, SQLite. |
| **Column (field, attribute)** | One property, with a fixed data type (salary REAL). |
| **ACID** | The guarantees of a transaction: Atomicity, Consistency, Isolation, Durability. |
| **Normalisation** | Designing tables to avoid storing the same fact twice (1NF, 2NF, 3NF). |
| **DDL / DML / DQL / DCL / TCL** | The SQL command families: Definition / Manipulation / Query / Control / Transaction Control. |
:::


| Family | Purpose | Commands |
|---|---|---|
| DDL (definition) | create or change the structure | `CREATE`, `ALTER`, `DROP`, `TRUNCATE` |
| DML (manipulation) | change rows | `INSERT`, `UPDATE`, `DELETE` |
| DQL (query) | read rows | `SELECT` |
| DCL (control) | permissions | `GRANT`, `REVOKE` |
| TCL (transactions) | all-or-nothing groups | `COMMIT`, `ROLLBACK`, `SAVEPOINT` |

**ACID with a bank-transfer example:** moving £100 from A to B is *two* updates.

- **Atomic:** both happen, or neither does.
- **Consistent:** the total money is unchanged and the constraints still hold.
- **Isolated:** someone reading balances mid-transfer doesn't see a half-done state.
- **Durable:** once committed, the change survives a crash.

**Normalisation in one example.** Suppose one table stores `(order_id, customer_name, customer_city, product, price)`. Then a customer's city is repeated on every order, and if they move you must update many rows (an *update anomaly*). Split it into `customers(customer_id, name, city)` and `orders(order_id, customer_id, product, price)`.

- **1NF:** one value per cell (no "laptop, mouse" lists).
- **2NF:** no column depends on only *part* of a composite key.
- **3NF:** no column depends on another non-key column (city depends on customer, not on the order).

Analytics warehouses deliberately *de*-normalise into **star schemas** (Part 5) for speed.

## 3.2 The example database

::: terms
**Key terms for §3.2**

| Term | Meaning |
|---|---|
| **Database** | An organised, persistent store of data, managed by software. |
| **Schema** | The structure: the tables, their columns, types and relationships. |
| **Primary key (PK)** | A column whose value uniquely identifies each row (`emp_id`). Never NULL, never repeated. |
| **Foreign key (FK)** | A column that refers to a primary key in another table (`employees.dept_id → departments.dept_id`). It links the tables. |
:::


```sql
CREATE TABLE departments (
    dept_id   INTEGER PRIMARY KEY,
    dept_name TEXT NOT NULL
);
CREATE TABLE employees (
    emp_id    INTEGER PRIMARY KEY,
    name      TEXT,
    dept_id   INTEGER REFERENCES departments(dept_id),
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

**Line by line**

- `CREATE TABLE departments ( … );` creates a new table. Each line inside defines a column: *name, type, constraints*. SQL statements end with a semicolon.
- `dept_id INTEGER PRIMARY KEY`: a whole-number column that uniquely identifies each department (in SQLite it also auto-numbers if you leave it out).
- `dept_name TEXT NOT NULL`: text that **must** be supplied. `NOT NULL` is a **constraint** (a rule the database enforces).
- `REAL` is a floating-point number. Dates are stored as `TEXT` in ISO format `'YYYY-MM-DD'`, which sorts correctly as text. (SQL Server has proper `DATE` and `DECIMAL(10,2)` types; use those for money.)
- `dept_id INTEGER REFERENCES departments(dept_id)`: a **foreign key**. Every value must exist in `departments.dept_id`, or be NULL.
- `INSERT INTO departments VALUES (…), (…);` adds rows. The values are in column order. Text goes in **single** quotes.
- `NULL` for Arjun's `dept_id` means "no department / unknown".

The data deliberately includes two **edge cases**: HR has *no employees*, and Arjun has *no department*. They are what make the different JOIN types give different answers.

## 3.3 SELECT, WHERE, ORDER BY

**Logical order of execution.** SQL is written `SELECT … FROM … WHERE …`, but it is *evaluated* in this order:

`FROM → JOIN → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT`

That explains common errors. For example, you can't use a `SELECT` alias inside `WHERE`, because `WHERE` runs before `SELECT` creates the alias.

```sql
SELECT name, salary
FROM employees
WHERE salary > 70000
ORDER BY salary DESC;
```

| name | salary |
|---|---|
| Meera | 95000 |
| Kiran | 88000 |
| Asha | 85000 |
| Ravi | 72000 |

**Line by line**

- `SELECT name, salary` lists the columns to return. `SELECT *` returns all columns: fine for exploring, but avoid it in production code.
- `FROM employees` names the table to read.
- `WHERE salary > 70000` keeps only the rows where the condition is true. It is a **row filter**.
- `ORDER BY salary DESC` sorts descending (`ASC`, ascending, is the default). Without `ORDER BY`, row order is **not guaranteed**.

**Other filters:**

- `salary BETWEEN 50000 AND 80000` (inclusive at both ends).
- `dept_id IN (1, 2)` (a membership list).
- `name LIKE 'A%'` (`%` = any characters, `_` = exactly one character), which matches Asha and Arjun.
- `dept_id IS NULL` (never `= NULL`, which is never true).
- `AND`, `OR`, `NOT`, with brackets to control the order.
- `SELECT DISTINCT dept_id` removes duplicate rows.
- `LIMIT 5` returns only 5 rows. SQL Server writes this as `SELECT TOP 5 …`.

## 3.4 Aggregation: GROUP BY and HAVING

::: terms
**Key terms for §3.4**

| Term | Meaning |
|---|---|
| **Aggregate function** | A function that turns many rows into one value: `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`. |
:::


```sql
SELECT dept_id, COUNT(*) AS n, AVG(salary) AS avg_sal
FROM employees
GROUP BY dept_id
HAVING COUNT(*) >= 2
ORDER BY avg_sal DESC;
```

| dept_id | n | avg_sal |
|---|---|---|
| 2 | 2 | 91500.0 |
| 1 | 3 | 72333.3 |
| 3 | 2 | 52500.0 |

**Line by line**

- `GROUP BY dept_id` puts the rows into buckets, one per distinct `dept_id` (1, 2, 3 and NULL). Every column in `SELECT` must be either grouped or inside an aggregate.
- `COUNT(*) AS n` counts the rows in each bucket. `AS n` gives the result column a name (an **alias**).
- `AVG(salary)` is the mean salary in each bucket.
- `HAVING COUNT(*) >= 2` filters **groups** after aggregation. `WHERE` filters rows *before* grouping, so `WHERE COUNT(*) >= 2` would be an error. Arjun's NULL group has 1 row, so it is removed.
- `ORDER BY avg_sal DESC`: the alias can be used here, because `ORDER BY` runs after `SELECT`.

*Check department 1 by hand:* $(85000 + 72000 + 60000)/3 = 217000/3 = 72333.3$ ✓.

**Aggregates and NULLs:** `COUNT(*)` counts rows; `COUNT(column)` counts non-NULL values; `SUM`, `AVG`, `MIN` and `MAX` ignore NULLs.

## 3.5 JOINs

::: terms
**Key terms for §3.5**

| Term | Meaning |
|---|---|
| **Table (relation)** | A grid of rows and columns describing one kind of thing (employees). |
| **Clause** | One part of a statement: `SELECT`, `FROM`, `WHERE`, `GROUP BY`, `HAVING`, `ORDER BY`. |
| **JOIN** | Combining rows from two tables using a matching condition. |
:::


| JOIN | Keeps | With our data |
|---|---|---|
| `INNER JOIN` | only rows with a match in *both* tables | 7 rows (Arjun and HR are dropped) |
| `LEFT JOIN` | **all** rows of the left table, with NULLs where there's no match | 8 employees; Arjun gets a NULL dept_name |
| `RIGHT JOIN` | all rows of the right table | all 4 departments; HR gets a NULL employee |
| `FULL OUTER JOIN` | all rows of both tables | 9 rows |
| `CROSS JOIN` | every combination | $8 \times 4 = 32$ rows |
| Self join | a table joined to itself | e.g. employee → manager, both in `employees` |

```sql
SELECT e.name, d.dept_name
FROM employees e INNER JOIN departments d ON e.dept_id = d.dept_id;

SELECT e.name FROM employees e
LEFT JOIN departments d ON e.dept_id = d.dept_id
WHERE d.dept_id IS NULL;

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

**Line by line**

- `FROM employees e`: `e` is a **table alias** (a short nickname). `e.name` means "the `name` column of `employees`". Aliases are essential when both tables share column names (`dept_id`).
- `INNER JOIN departments d ON e.dept_id = d.dept_id`: for each employee, find the department rows whose `dept_id` matches. The `ON` clause is the **join condition**. Rows without a match on either side are dropped.
- Query 2 is the **anti-join** pattern. `LEFT JOIN` keeps every employee; those with no matching department get NULLs in the `d.` columns; `WHERE d.dept_id IS NULL` keeps only those. Result: **Arjun**. This is how you find orphans and missing links ("customers with no orders").
- Query 3 starts from `departments` (the left table), so **every department** appears, including HR. `COUNT(e.emp_id)` counts only non-NULL employee ids, so HR gets 0.

> **Interview trap:** `COUNT(*)` here would give HR **1**, because the LEFT JOIN creates one all-NULL employee row for HR, and `COUNT(*)` counts rows.

## 3.6 Subqueries and CTEs

::: terms
**Key terms for §3.6**

| Term | Meaning |
|---|---|
| **Subquery** | A query nested inside another query. |
:::


```sql
SELECT name, salary FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);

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

**Line by line**

- `(SELECT AVG(salary) FROM employees)` is a **scalar subquery**: it returns a single value, 545000/8 = 68125, and the outer query compares every salary with it. Result: Asha, Ravi, Meera, Kiran.
- `WITH dept_avg AS ( … )` defines a **CTE**: a named, temporary result (here, one row per department with its average) that exists only for this statement. Think of it as a variable that holds a table.
- `JOIN dept_avg d ON e.dept_id = d.dept_id` attaches each employee's *own department average* to their row.
- `WHERE e.salary > d.a` keeps the employees who earn more than their own department's average.
- `ROUND(d.a, 0)` rounds to 0 decimal places for display.
- CTEs make multi-step logic readable from top to bottom, and you can chain several: `WITH a AS (…), b AS (… FROM a …) SELECT …`. A **correlated subquery** (one that references the outer row) could do the same job, but it is usually slower and harder to read.

## 3.7 Window functions

::: terms
**Key terms for §3.7**

| Term | Meaning |
|---|---|
| **Row (record, tuple)** | One item (one employee). |
| **CTE (Common Table Expression)** | A named temporary result defined with `WITH name AS (…)`, to make complex queries readable. |
| **Window function** | A calculation across a set of related rows that keeps every row (rank, running total). |
:::


A window function computes over a set of rows **without collapsing them**, unlike GROUP BY. Each row keeps its identity *and* gets the group-level result.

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

**Line by line**

- `RANK()` is the window function: the rank of the row within its window.
- `OVER ( … )` defines the **window** (which rows the function looks at).
- `PARTITION BY dept_id` gives each department its own separate window, so the ranks restart at 1 for each department. It is like GROUP BY, but without merging the rows.
- `ORDER BY salary DESC` (inside `OVER`) ranks the highest salary as 1.

**Other window functions:**

- `ROW_NUMBER()` gives 1, 2, 3, 4 (always unique). `RANK()` gives 1, 2, 2, 4 (ties share a rank, then it skips). `DENSE_RANK()` gives 1, 2, 2, 3 (no gap).
- `LAG(salary) OVER (ORDER BY hire_date)` reads the *previous* row's value; `LEAD` reads the next. They are used for month-on-month change: `sales - LAG(sales) OVER (ORDER BY month)`.
- `SUM(salary) OVER (ORDER BY hire_date)` is a **running total**. In hiring order: John 50000, +Meera = 145000, +Kiran = 233000, +Asha = 318000, +Ravi = 390000, +Priya = 445000, +Sai = 505000.
- `AVG(sales) OVER (ORDER BY day ROWS BETWEEN 6 PRECEDING AND CURRENT ROW)` is a 7-day moving average.

**Top-N per group** (a very common interview question):

```sql
WITH ranked AS (
  SELECT name, dept_id, salary,
         ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rn
  FROM employees)
SELECT * FROM ranked WHERE rn <= 2;     -- top 2 earners in each department
```

**Line by line:** the CTE numbers the employees within each department from the highest salary down. The outer query keeps the numbers 1 and 2. You can't put `WHERE rn <= 2` in the same query that creates `rn`, because window functions are computed *after* `WHERE`. Hence the CTE.

## 3.8 CASE, NULL handling, modifying data, indexes

::: terms
**Key terms for §3.8**

| Term | Meaning |
|---|---|
| **NULL** | "Unknown / missing". Not zero, not an empty string. Comparisons with NULL give *unknown*, so use `IS NULL`. |
| **Index** | An extra data structure (a B-tree) that speeds up searching a column, like the index at the back of a book. |
| **View** | A saved query you can select from like a table. |
| **Transaction** | A group of statements that succeed or fail together. |
:::


```sql
SELECT name,
       CASE WHEN salary >= 80000 THEN 'High'
            WHEN salary >= 55000 THEN 'Mid'
            ELSE 'Low' END AS band,
       COALESCE(dept_id, 0) AS dept
FROM employees;

UPDATE employees SET salary = salary * 1.10 WHERE dept_id = 1;
DELETE FROM employees WHERE emp_id = 8;
ALTER TABLE employees ADD COLUMN email TEXT;
CREATE INDEX idx_emp_dept ON employees(dept_id);
```

**Line by line**

- `CASE WHEN … THEN … ELSE … END` is SQL's if/elif/else. The conditions are checked in order, and the first true one wins. Here Asha, Meera and Kiran are High; Ravi, Sai and Priya are Mid; John and Arjun are Low. It is great for **binning** and for building flags such as `CASE WHEN churned = 'Yes' THEN 1 ELSE 0 END`.
- `COALESCE(dept_id, 0)` returns the first non-NULL argument. It is SQL's `fillna`.
- `UPDATE … SET salary = salary * 1.10 WHERE dept_id = 1` gives Data Science a 10% raise. **Always write the WHERE first.** Without it, *every* row is updated.
- `DELETE FROM … WHERE emp_id = 8` deletes Arjun. `DELETE` without WHERE empties the table, and `TRUNCATE TABLE` does that faster.
- `ALTER TABLE … ADD COLUMN` changes the structure (DDL).
- `CREATE INDEX idx_emp_dept ON employees(dept_id)` builds a B-tree on `dept_id`. Lookups and joins on that column go from scanning every row ($O(n)$) to about $O(\log n)$. The cost is slower inserts and updates, plus extra storage. Index the columns you filter and join on.
- A **view** (`CREATE VIEW high_earners AS SELECT …`) saves a query under a name.

## 3.9 SQL from Python (as in the course's `Sqlite_Session` notebook)

::: terms
**Key terms for §3.9**

| Term | Meaning |
|---|---|
| **SQL** | Structured Query Language: the standard language for asking a relational database questions and changing its data. |
| **Query** | A request for data (a `SELECT` statement). |
| **SQL injection** | An attack where user input is pasted into SQL and executed. Prevented by parameterised queries. |
:::


```python
import sqlite3, pandas as pd
conn = sqlite3.connect("company.db")
cur = conn.cursor()
cur.execute("SELECT name, salary FROM employees WHERE salary > ?", (70000,))
rows = cur.fetchall()

df = pd.read_sql("SELECT * FROM employees", conn)
df.to_sql("employees_copy", conn, if_exists="replace", index=False)
conn.commit(); conn.close()
```

**Line by line**

- `import sqlite3`: SQLite is built into Python, so there is nothing to install. The database is a single file.
- `sqlite3.connect("company.db")` opens the file, creating it if it doesn't exist, and returns a **connection** object. `":memory:"` would create a temporary in-RAM database.
- `conn.cursor()`: a **cursor** sends statements to the database and holds the results.
- `cur.execute("… WHERE salary > ?", (70000,))`: the `?` is a **placeholder**, and the value is passed separately as a tuple. `(70000,)` needs the trailing comma to be a one-element tuple. The database driver inserts the value safely, which **prevents SQL injection**.
- `cur.fetchall()` returns all result rows as a list of tuples: `[('Asha', 85000.0), …]`.
- `pd.read_sql(query, conn)` runs the query and returns a **DataFrame** directly. This is the usual way to pull data for analysis.
- `df.to_sql("employees_copy", conn, if_exists="replace", index=False)` writes a DataFrame back as a table. `if_exists` can be `"fail"`, `"replace"` or `"append"`. `index=False` stops pandas writing its row numbers as an extra column.
- `conn.commit()` saves the changes (needed after INSERT, UPDATE or DELETE). `conn.close()` releases the file.
- For **SQL Server** (the course database), use SQLAlchemy: `create_engine("mssql+pyodbc://user:pwd@server/db?driver=ODBC+Driver+17+for+SQL+Server")`, then `pd.read_sql(query, engine)`.

> **Never build SQL with f-strings from user input.** `f"… WHERE name = '{user_input}'"` with the input `x'; DROP TABLE employees; --` would delete your table. Always use placeholders.

**pandas ↔ SQL dictionary:**

| SQL | pandas |
|---|---|
| `WHERE salary > 70000` | `df[df.salary > 70000]` |
| `GROUP BY dept_id` + `AVG` | `df.groupby("dept_id").salary.mean()` |
| `HAVING COUNT(*) >= 2` | `.filter(lambda g: len(g) >= 2)` after a groupby |
| `LEFT JOIN … ON` | `pd.merge(a, b, on="dept_id", how="left")` |
| `ORDER BY salary DESC` | `df.sort_values("salary", ascending=False)` |
| `RANK() OVER (PARTITION BY …)` | `df.groupby("dept_id").salary.rank(ascending=False)` |
| `CASE WHEN` | `np.where(cond, a, b)` or `pd.cut` |
| `COALESCE` | `.fillna()` |

::: watch
**▶ Watch for Part 3 (SQL)**

1. **Alex The Analyst: "SQL Tutorial for Beginners"** series (basic → intermediate → advanced: SELECT, WHERE, GROUP BY, JOINs, CASE, HAVING, CTEs, window functions). Short and practical.
2. **freeCodeCamp: "SQL Tutorial – Full Database Course for Beginners"** (Mike Dane, about 4 hours). Covers schema design, keys and joins in depth.
3. **Harvard: "CS50's Introduction to Databases with SQL"** (CS50 SQL, free). The most rigorous: normalisation, indexes, transactions, ACID.
4. **techTFQ: "SQL Window Function | How to write SQL Query using RANK, DENSE RANK, LEAD/LAG"** and his SQL interview-question videos. The best for window functions.
5. Practice (not a video): **SQLBolt**, **Mode SQL Tutorial**, **LeetCode SQL 50**, **StrataScratch**.
:::
