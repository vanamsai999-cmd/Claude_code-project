# Day 2: The statistics you actually use, and SQL

Today's goal: summarise any column with the right numbers, know when a difference is real rather than luck, and pull answers out of a database with SQL.

## 2.1 Describing data: centre and spread

::: terms
**Key terms for §2.1**

| Term | Meaning |
|---|---|
| **Mean** | The average: add up, divide by how many. $\bar x = \frac{1}{n}\sum x_i$. |
| **Median** | The middle value once sorted (the average of the two middle values if $n$ is even). |
| **Mode** | The most common value. The only "average" that works for categories. |
| **Range** | Largest minus smallest. |
| **Variance** | The average squared distance from the mean. |
| **Standard deviation (SD)** | The square root of the variance: a "typical distance from the mean", in the data's own units. |
| **Population vs sample** | The population is everyone; a sample is the part you measured. Sample variance divides by $n-1$, not $n$. |
| **Outlier** | A value far from the rest. |
| **Robust** | Not dragged around by outliers (the median is robust; the mean is not). |
:::

::: idea
**In plain English.** Two numbers summarise a column: where its middle is (mean or median) and how spread out it is (standard deviation or IQR). If there are big outliers, like salaries or house prices, report the median, because one billionaire moves the mean but not the median.
:::

**Worked example.** Data: 2, 4, 4, 4, 5, 5, 7, 9 ($n = 8$).

- **Mean:** $(2+4+4+4+5+5+7+9)/8 = 40/8 = 5$.
- **Median:** sorted already; the middle two are the 4th and 5th values, 4 and 5, so the median is $4.5$.
- **Mode:** 4 (it appears three times).
- **Range:** $9 - 2 = 7$.
- **Variance:** distances from the mean are $-3, -1, -1, -1, 0, 0, 2, 4$. Squared: $9, 1, 1, 1, 0, 0, 4, 16$, which sum to $32$.
  - Population variance $\sigma^2 = 32/8 = 4$, so $\sigma = 2$.
  - Sample variance $s^2 = 32/(8-1) = 4.571$, so $s = 2.138$.
- **Why square?** If you just averaged the distances, the negatives and positives would cancel to 0. Squaring makes them all positive. The square root at the end brings the units back.
- **Why $n - 1$ for a sample?** The sample's own mean is always closer to the sample's values than the true mean is, so dividing by $n$ would underestimate the spread. Dividing by $n-1$ corrects this.

**In code.** Watch out: NumPy's `.std()` uses $n$ by default but pandas' `.std()` uses $n-1$:

```python
import numpy as np, pandas as pd
x = [2, 4, 4, 4, 5, 5, 7, 9]
np.std(x), np.std(x, ddof=1)        # 2.0, 2.138
pd.Series(x).std()                  # 2.138  (pandas uses n-1)
pd.Series(x).describe()             # count, mean, std, min, 25%, 50%, 75%, max
```

**Mean or median? The visa wages.** `prevailing_wage` has mean 74,456 but median 70,308, because a few very high values pull the mean up. When mean > median the data is **right-skewed** (a long tail to the right).

::: practice
**✎ Practice 2.1** (answers: A2.1)

1. For 3, 7, 7, 10, 13: find the mean, median, mode, range, and the sample standard deviation by hand.
2. Add a sixth value, 100. Which of mean and median changes more? Compute both.
3. Five people earn 20k, 22k, 25k, 27k and 1,000k. Which average should a news report use, and why?
:::

## 2.2 Distributions, the normal curve and z-scores

::: terms
**Key terms for §2.2**

| Term | Meaning |
|---|---|
| **Distribution** | The pattern of how often each value occurs. Seen with a histogram. |
| **Normal distribution** | The symmetric bell curve. Many measurements (heights, errors) are roughly normal. |
| **Skew** | Lopsidedness. Right (positive) skew: long tail of big values (incomes). Left skew: long tail of small values. |
| **z-score** | How many SDs a value is from the mean: $z = (x - \bar x)/s$. |
| **Empirical rule** | For a normal distribution: about 68% of values lie within 1 SD of the mean, 95% within 2, 99.7% within 3. |
| **Standard normal** | The normal distribution with mean 0 and SD 1. z-scores follow it if the data are normal. |
:::

::: idea
**In plain English.** A z-score turns any value into "how unusual is this?" A z of 0 is perfectly average; 2 is unusually high (only about 2.5% of a normal population is higher); −3 is extremely low. Because it removes units, you can compare an exam mark with a height.
:::

**Worked example.** Exam marks are roughly normal with mean 60 and SD 8.

- A mark of 76: $z = (76 - 60)/8 = 2$. By the empirical rule, 95% of marks are within $60 \pm 16$, i.e. between 44 and 76, so 2.5% are above 76. **76 is in the top 2.5%.**
- A mark of 52: $z = (52-60)/8 = -1$. 68% are between 52 and 68, so 16% are below 52.
- **Comparing:** Sai scores 76 in maths (mean 60, SD 8: $z = 2$) and 85 in history (mean 75, SD 10: $z = 1$). The maths mark is more impressive, even though the number is lower.

**Skew and what to do about it.** Right-skewed columns (wages, company size, prices) are common. For charts and some models, taking logs ($\log(1 + x)$) pulls in the long tail and makes the distribution more symmetric. Tree models (Day 4) don't care about skew.

```python
from scipy import stats
stats.norm.cdf(2)        # 0.977: proportion of a normal population below z = 2
1 - stats.norm.cdf(2)    # 0.023: above z = 2 (the rule of thumb says 2.5%)
df["prevailing_wage"].skew()   # > 0 means right-skewed
```

::: practice
**✎ Practice 2.2** (answers: A2.2)

1. Heights: mean 170 cm, SD 10 cm, roughly normal. What percentage are taller than 190 cm? Between 160 and 180?
2. Compute the z-score of 9 in the data of §2.1, using the population SD.
3. Which of these are likely right-skewed: house prices, shoe sizes, number of Instagram followers, exam marks on an easy test?
:::

## 2.3 Samples, the Central Limit Theorem and confidence intervals

::: terms
**Key terms for §2.3**

| Term | Meaning |
|---|---|
| **Parameter** | A true value for the whole population (e.g. the true average wage $\mu$). Usually unknown. |
| **Statistic** | The value computed from your sample (e.g. $\bar x$). Your estimate of the parameter. |
| **Sampling distribution** | How a statistic would vary if you took many different samples. |
| **Central Limit Theorem (CLT)** | For large samples (roughly $n \ge 30$), the sample mean is approximately normal, whatever the shape of the original data. |
| **Standard error (SE)** | The SD of the sample mean: $SE = s/\sqrt n$. How far $\bar x$ typically is from $\mu$. |
| **Confidence interval (CI)** | A range likely to contain the true value: $\bar x \pm 1.96 \times SE$ for 95%. |
:::

::: idea
**In plain English.** Your sample mean is an estimate, so it comes with an error bar. Bigger samples give smaller error bars, but only by the square root: four times the data halves the error. A 95% confidence interval is the estimate plus or minus about two standard errors.
:::

**Worked example.** You survey 36 graduates: mean starting salary £50k, sample SD £12k.

1. $SE = s/\sqrt n = 12/\sqrt{36} = 12/6 = 2$ (thousand).
2. 95% CI $= 50 \pm 1.96 \times 2 = 50 \pm 3.92 = (46.08,\ 53.92)$.
3. **Meaning:** if we repeated this survey many times, 95% of the intervals built this way would contain the true average salary. Informally: we're fairly confident the true mean is between £46k and £54k.
4. To halve the width you'd need $4 \times 36 = 144$ people, because the SE has $\sqrt n$ underneath.

**Why the CLT matters.** Wages are skewed, but the *average* of 36 wages is close to normal. That's what lets us use 1.96 and the normal curve for means, and it's why the tests in §2.4 work on skewed data when the sample is big.

**A CI for a proportion.** If 120 of 200 customers prefer design A, $\hat p = 0.6$, $SE = \sqrt{\hat p(1-\hat p)/n} = \sqrt{0.6 \times 0.4/200} = 0.0346$, and the 95% CI is $0.6 \pm 1.96 \times 0.0346 = (0.532,\ 0.668)$.

```python
import numpy as np
from scipy import stats
x = np.random.default_rng(0).normal(50, 12, size=36)      # a fake sample
se = x.std(ddof=1) / np.sqrt(len(x))
stats.t.interval(0.95, df=len(x)-1, loc=x.mean(), scale=se)   # uses t instead of 1.96: slightly wider for small n
```

::: practice
**✎ Practice 2.3** (answers: A2.3)

1. A sample of 100 delivery times has mean 30 minutes and SD 5. Compute the SE and a 95% CI.
2. How many deliveries would you need to make the CI half as wide?
3. In a poll of 400 people, 52% support a policy. Give a 95% CI. Can you say a majority supports it?
:::

## 2.4 Hypothesis testing: is the difference real?

::: terms
**Key terms for §2.4**

| Term | Meaning |
|---|---|
| **Null hypothesis ($H_0$)** | The "nothing is going on" claim: no difference, no effect. |
| **Alternative ($H_1$)** | What you suspect: there is a difference. |
| **Test statistic** | A number measuring how far the data are from what $H_0$ predicts (t, z, χ²). |
| **p-value** | If $H_0$ were true, the probability of seeing data at least this extreme. Small p = surprising under $H_0$. |
| **Significance level (α)** | The cut-off, usually 0.05. If $p < α$, reject $H_0$. |
| **Type I error** | A false alarm: rejecting a true $H_0$. Happens with probability α. |
| **Type II error** | A miss: failing to reject a false $H_0$. |
| **A/B test** | An experiment comparing two versions (A and B) with a hypothesis test. |
:::

::: idea
**In plain English.** Assume nothing is going on. Ask: "if that were true, how surprising would my data be?" That probability is the p-value. If it's very small (under 5%), the "nothing is going on" story is hard to believe, so you reject it. A big p-value doesn't prove there's no effect; it just means you don't have enough evidence.
:::

**The steps, every time.** (1) State $H_0$ and $H_1$. (2) Choose α (0.05). (3) Pick the test (table below). (4) Compute the statistic and p-value. (5) Decide. (6) Say what it means in plain words, with the size of the effect.

| You're comparing… | Test | Python |
|---|---|---|
| One mean against a claimed value | one-sample t-test | `stats.ttest_1samp(x, 50)` |
| Means of two groups | two-sample t-test | `stats.ttest_ind(a, b, equal_var=False)` |
| The same people before and after | paired t-test | `stats.ttest_rel(before, after)` |
| Two categorical columns | chi-square test of independence | `stats.chi2_contingency(table)` |
| Means of 3+ groups | ANOVA | `stats.f_oneway(a, b, c)` |

**Worked example 1: a t-test.** A firm claims its mean delivery time is 50 minutes. You time 36 deliveries: mean 52, SD 6.

1. $H_0: \mu = 50$; $H_1: \mu \neq 50$; α = 0.05.
2. $SE = 6/\sqrt{36} = 1$. $t = (\bar x - \mu_0)/SE = (52 - 50)/1 = 2.0$.
3. With 35 degrees of freedom ($n-1$), the two-sided p-value is $0.053$.
4. $0.053 > 0.05$, so we **do not reject** $H_0$. The evidence is borderline: a slightly bigger sample might well show a real delay.

**Worked example 2: a chi-square test.** Does job experience relate to approval? A sample of 100:

| | Certified | Denied | Total |
|---|---|---|---|
| Experience | 30 | 20 | 50 |
| No experience | 15 | 35 | 50 |
| Total | 45 | 55 | 100 |

1. $H_0$: approval is independent of experience.
2. **Expected counts if independent** = row total × column total / grand total. Certified/experience: $50 \times 45/100 = 22.5$. Similarly the others are 27.5, 22.5 and 27.5.
3. $\chi^2 = \sum \frac{(O-E)^2}{E} = \frac{7.5^2}{22.5} + \frac{7.5^2}{27.5} + \frac{7.5^2}{22.5} + \frac{7.5^2}{27.5} = 2.5 + 2.045 + 2.5 + 2.045 = 9.09$.
4. Degrees of freedom $= (2-1)(2-1) = 1$. p-value $= 0.0026 < 0.05$: **reject** $H_0$. Approval is related to experience (60% vs 30% approved in this sample).

```python
from scipy import stats
table = [[30, 20], [15, 35]]
chi2, p, dof, expected = stats.chi2_contingency(table, correction=False)
print(round(chi2, 2), round(p, 4))      # 9.09 0.0026
```

(`correction=False` matches the hand formula. scipy's default applies Yates' correction for 2×2 tables, which gives a slightly smaller χ².)

**Three warnings.** *Significant isn't the same as important*: with 25,000 rows, tiny differences give tiny p-values, so always report the size of the difference too. *Test many things and some will be "significant" by luck* (1 in 20 at α = 0.05). *Correlation is not causation* (§2.5).

::: practice
**✎ Practice 2.4** (answers: A2.4)

1. A coffee shop's mean wait is claimed to be 4 minutes. A sample of 25 waits has mean 4.6 and SD 1.5. Compute $t$. Is it bigger than 2.064 (the 5% cut-off for 24 degrees of freedom)? Conclusion?
2. Which test would you use for: (a) do men and women spend different amounts? (b) is region related to churn (yes/no)? (c) did a training course change the same employees' scores?
3. Run `stats.chi2_contingency(pd.crosstab(df["has_job_experience"], df["case_status"]))` on the full visa data. What p-value do you get, and what does it mean?
:::

## 2.5 Correlation (and why it isn't causation)

::: terms
**Key terms for §2.5**

| Term | Meaning |
|---|---|
| **Covariance** | Whether two variables move together: positive (both up), negative (one up, one down). Its size depends on units. |
| **Pearson correlation (r)** | Covariance scaled to lie between −1 and +1. Measures *straight-line* relationships. |
| **Spearman correlation** | Correlation of the ranks. Works for any always-increasing (monotonic) relationship and resists outliers. |
| **Confounder** | A third variable that drives both, creating a correlation without causation. |
| **Scatter plot** | One dot per row, x against y: the chart for two numeric columns. |
:::

::: idea
**In plain English.** r tells you how close the points are to a straight line: +1 is a perfect upward line, −1 a perfect downward line, 0 no straight-line pattern. Ice-cream sales and drownings are correlated, but neither causes the other: hot weather drives both.
:::

**Worked example.** Hours studied $x$ = 1, 2, 3, 4, 5; marks $y$ = 2, 4, 5, 4, 5.

1. Means: $\bar x = 3$, $\bar y = 20/5 = 4$.
2. Deviations: $x - \bar x = -2, -1, 0, 1, 2$; $y - \bar y = -2, 0, 1, 0, 1$.
3. Products: $4, 0, 0, 0, 2$, sum $= 6$.
4. $\sum (x-\bar x)^2 = 4+1+0+1+4 = 10$; $\sum (y - \bar y)^2 = 4+0+1+0+1 = 6$.
5. $r = \dfrac{\sum (x-\bar x)(y-\bar y)}{\sqrt{\sum (x-\bar x)^2 \sum (y-\bar y)^2}} = \dfrac{6}{\sqrt{10 \times 6}} = \dfrac{6}{7.746} = 0.775$.

A strong positive relationship. (We'll fit the line through these same points in §4.2.)

**Rough guide:** |r| < 0.3 weak, 0.3–0.7 moderate, > 0.7 strong. Always look at the scatter plot too: r can be 0 for a perfect U-shape, and one outlier can create or destroy a correlation.

```python
import pandas as pd
d = pd.DataFrame({"hours": [1,2,3,4,5], "mark": [2,4,5,4,5]})
d.corr()                       # Pearson: 0.775
d.corr(method="spearman")      # ranks
# df.corr(numeric_only=True)   # every pair of numeric columns at once; plot it with sns.heatmap (§3.5)
```

::: practice
**✎ Practice 2.5** (answers: A2.5)

1. Compute r by hand for $x$ = 1, 2, 3 and $y$ = 6, 4, 2.
2. Countries that eat more chocolate win more Nobel prizes ($r \approx 0.8$). Give a likely confounder.
3. On the visa data, compute `df[["no_of_employees","yr_of_estab","prevailing_wage"]].corr()`. Are any strong?
:::

::: watch
**▶ Watch / read:** StatQuest (Josh Starmer) on YouTube: "Histograms, Clearly Explained", "Standard Deviation vs Standard Error", "p-values: what they are and how to interpret them", "Pearson's Correlation, Clearly Explained". Each is 5–15 minutes.
:::

## 2.6 SQL: what a database is, and setting one up

::: terms
**Key terms for §2.6**

| Term | Meaning |
|---|---|
| **Database** | An organised collection of tables. |
| **Table** | Rows and columns, like a DataFrame. |
| **Schema** | The design: which tables exist, their columns and types. |
| **Primary key** | A column whose value is unique for every row (`customer_id`). |
| **Foreign key** | A column pointing to another table's primary key (`orders.customer_id` → `customers.customer_id`). This is how tables link. |
| **Query** | A SQL statement that asks for data. |
| **NULL** | SQL's missing value (like pandas' NaN). |
:::

::: idea
**In plain English.** Companies keep data in databases split into linked tables, so each fact is stored once (a customer's city is in `customers`, not repeated on every order). SQL lets you ask questions across those tables. Most data jobs start with a SQL query.
:::

**The practice database.** Run this once (in DB Browser's **Execute SQL** tab, in SSMS, or in Colab with `con.executescript("""…""")`):

```sql
CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    name        TEXT,
    city        TEXT
);
CREATE TABLE orders (
    order_id    INTEGER PRIMARY KEY,
    customer_id INTEGER REFERENCES customers(customer_id),
    order_date  TEXT,
    amount      REAL
);
INSERT INTO customers VALUES
  (1,'Asha','London'), (2,'Ben','Leeds'), (3,'Chloe','London'), (4,'Dev','Manchester');
INSERT INTO orders VALUES
  (101,1,'2026-01-05',120), (102,2,'2026-01-09',80),  (103,1,'2026-02-11',200),
  (104,3,'2026-02-14',50),  (105,2,'2026-03-02',150), (106,1,'2026-03-20',90),
  (107,3,'2026-03-25',300);
```

(SQL Server: use `INT`, `VARCHAR(50)`, `DATE` and `DECIMAL(10,2)` instead of `INTEGER`, `TEXT` and `REAL`.)

**In Colab:**

```python
import sqlite3, pandas as pd
con = sqlite3.connect("shop.db")
con.executescript(open("shop.sql").read())     # or paste the script inside """ ... """
pd.read_sql("SELECT * FROM customers", con)     # the result comes back as a DataFrame
```

Notice that **Dev has no orders**. That will matter for joins.

::: practice
**✎ Practice 2.6** (answers: A2.6)

1. Create the database by one of the three options. Run `SELECT * FROM orders;`. How many rows?
2. What is the primary key of `orders`? What is the foreign key, and which table does it point to?
3. Why not just store the customer's name and city in every row of `orders`?
:::

## 2.7 SQL queries: from simple to powerful

::: terms
**Key terms for §2.7**

| Term | Meaning |
|---|---|
| **SELECT … FROM** | Which columns, from which table. |
| **WHERE** | Filter rows (before grouping). |
| **ORDER BY / LIMIT** | Sort; keep only the first few rows. |
| **Aggregate function** | Turns many rows into one number: `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`. |
| **GROUP BY** | One result row per group (pandas' `groupby`). |
| **HAVING** | Filter groups (after grouping). |
| **JOIN** | Combine tables on a matching column. INNER keeps matches only; LEFT keeps every row of the left table. |
| **CTE** | A named temporary result: `WITH name AS (…)`. Makes long queries readable. |
| **Window function** | A calculation across related rows that *keeps* every row: running totals, ranks. |
:::

::: idea
**In plain English.** A query reads like a sentence: *select* these columns *from* this table *where* this is true, *grouped by* this, *having* groups like this, *ordered by* that. SQL runs it in a different order from the way you write it: FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT. That's why you can't use a SELECT alias inside WHERE.
:::

**1. Select, filter, sort.**

```sql
SELECT order_id, amount
FROM orders
WHERE amount >= 100
ORDER BY amount DESC;
```

Result: 107 (300), 103 (200), 105 (150), 101 (120).

**2. Aggregates.** `SELECT COUNT(*), SUM(amount), AVG(amount), MIN(amount), MAX(amount) FROM orders;` gives 7 orders, total 990, average 141.43, smallest 50, largest 300.

**3. GROUP BY and HAVING.**

```sql
SELECT customer_id, COUNT(*) AS n_orders, SUM(amount) AS total
FROM orders
GROUP BY customer_id
HAVING SUM(amount) > 300
ORDER BY total DESC;
```

Without the HAVING line you get customer 1 (3 orders, 410), customer 3 (2, 350) and customer 2 (2, 230). HAVING drops customer 2. **WHERE filters rows before grouping; HAVING filters the groups afterwards.**

**4. JOINs.** To see names, join the tables on `customer_id`:

```sql
SELECT c.name, COUNT(o.order_id) AS n_orders, COALESCE(SUM(o.amount), 0) AS total
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.name
ORDER BY total DESC;
```

| name | n_orders | total |
|---|---|---|
| Asha | 3 | 410 |
| Chloe | 2 | 350 |
| Ben | 2 | 230 |
| Dev | 0 | 0 |

- `c` and `o` are short **aliases** for the tables.
- **LEFT JOIN** keeps every customer, even Dev, who has no orders (his order columns are NULL). An **INNER JOIN** would drop him.
- `COUNT(o.order_id)` counts non-NULL values, so Dev gets 0. (`COUNT(*)` would give him 1, which is wrong.)
- `COALESCE(x, 0)` replaces NULL with 0.

**Revenue by city** (join, then group): London 760, Leeds 230. Manchester doesn't appear with an inner join, because Dev has no orders.

**5. CASE: if-then inside a query.**

```sql
SELECT order_id, amount,
       CASE WHEN amount >= 150 THEN 'Large'
            WHEN amount >= 90  THEN 'Medium'
            ELSE 'Small' END AS size
FROM orders;
```

Orders 103, 105 and 107 are Large; 101 and 106 Medium; 102 and 104 Small. CASE checks the conditions in order and stops at the first true one.

**6. Dates: revenue per month.** `SELECT substr(order_date,1,7) AS month, SUM(amount) AS revenue FROM orders GROUP BY month ORDER BY month;` gives 2026-01: 200, 2026-02: 250, 2026-03: 540. (`substr(text, start, length)` takes the first 7 characters, "2026-01".)

**7. Subqueries and CTEs.**

```sql
-- orders bigger than the average order (141.43): 103, 105, 107
SELECT order_id, amount FROM orders
WHERE amount > (SELECT AVG(amount) FROM orders);

-- the same idea as a CTE: customers whose total is over 200
WITH totals AS (
    SELECT customer_id, SUM(amount) AS total FROM orders GROUP BY customer_id
)
SELECT c.name, t.total
FROM totals t JOIN customers c ON c.customer_id = t.customer_id
WHERE t.total > 200;          -- Asha 410, Ben 230, Chloe 350
```

**8. Window functions.** These add a column computed across related rows *without* collapsing them:

```sql
SELECT customer_id, order_id, amount,
       SUM(amount) OVER (PARTITION BY customer_id ORDER BY order_date) AS running_total,
       RANK()      OVER (ORDER BY amount DESC)                         AS amount_rank
FROM orders
ORDER BY customer_id, order_date;
```

| customer_id | order_id | amount | running_total | amount_rank |
|---|---|---|---|---|
| 1 | 101 | 120 | 120 | 4 |
| 1 | 103 | 200 | 320 | 2 |
| 1 | 106 | 90 | 410 | 5 |
| 2 | 102 | 80 | 80 | 6 |
| 2 | 105 | 150 | 230 | 3 |
| 3 | 104 | 50 | 50 | 7 |
| 3 | 107 | 300 | 350 | 1 |

- `PARTITION BY customer_id` restarts the calculation for each customer; `ORDER BY order_date` makes it cumulative, so it's a running total.
- `RANK() OVER (ORDER BY amount DESC)` ranks every order by size across the whole table.
- Other useful ones: `ROW_NUMBER()`, `LAG(amount)` (the previous row's value: great for "change since last order"), `AVG(amount) OVER (PARTITION BY customer_id)`.

**pandas equivalents** (so you can switch between the two): `WHERE` → `df[df.amount >= 100]`; `GROUP BY` → `df.groupby("customer_id")["amount"].sum()`; `JOIN` → `customers.merge(orders, on="customer_id", how="left")`; running total → `df.groupby("customer_id")["amount"].cumsum()`.

::: practice
**✎ Practice 2.7** (answers: A2.7)

Write each query and check the answer against A2.7.

1. Names of customers in London.
2. The number of orders placed in February 2026.
3. Each customer's name and their single biggest order, biggest first.
4. Customers who have never ordered (hint: LEFT JOIN, then `WHERE o.order_id IS NULL`).
5. For each order, show the customer's previous order amount using `LAG`.
6. Revenue per month and each month's percentage of total revenue (hint: `SUM(revenue) OVER ()` is the grand total).
:::

::: watch
**▶ Watch / read:** sqlbolt.com lessons 1–12 (in the browser, with exercises). Mode's free SQL tutorial for window functions.
:::
