---
title: "Practice Answers: Parts 4 and 5"
subtitle: "Data analysis (EDA) and data visualisation. Every number below was checked by running the code."
---

# How to use these answers {.unnumbered}

Attempt each Practice box in the guide **before** opening this file. Mark yourself:

- ✔ fully right;
- ½ right idea but a slip;
- ✘ wrong or blank.

Redo every ✘ in the evening recap slot. Every coding answer assumes the cleaned `df` from A4.1, unless it says otherwise.

# Part 4 answers

## A4.1 Audit and clean

**1.**

- `shop.shape` is **(13, 8)**: 13 rows and 8 columns.
- Missing values: `city` 1, `qty` 1, `rating` 3; every other column 0.
- `duplicated().sum()` is **1**: the last row is an exact copy of order 110.
- `price` has dtype **object/str**, because values like `"1,250"` contain a comma, so pandas can't read the column as numbers. One bad value makes the whole column text.

**2.**

```python
df = shop.drop_duplicates().copy()
df["customer"] = df["customer"].str.strip().str.title()
df["price"] = pd.to_numeric(df["price"].str.replace(",", ""), errors="coerce")
df["date"] = pd.to_datetime(df["date"])
df["revenue"] = df["qty"] * df["price"]
```

- `.copy()` makes an independent DataFrame. Without it, pandas may warn `SettingWithCopyWarning`, because `df` could be a *view* of `shop`.
- The order matters: remove the comma **before** `to_numeric`, otherwise "1,250" becomes NaN (with `coerce`) or raises an error.

**3.** There are **7** customers: Asha, Ben, Chloe, Dev, Eve, Farah and Gita. Before cleaning, `" asha"`, `"Asha "`, `"Ben"`, `"ben"`, `"CHLOE"` and `"Chloe"` are all different strings, so `nunique()` would have counted 10. Inconsistent text silently creates fake categories.

**4.** The revenues are 25, 899, 1250, 60, 15, 90, 60, 1100, 35, 70, 999 and NaN, so the **total is £4,603**.

- Order 112 has `qty = NaN`, so its revenue is NaN, and `sum()` **skips NaN** by default (`skipna=True`).
- That under-reports revenue without warning. You should either impute `qty` (for example with its median, 1, giving £10) or report "11 of 12 orders have complete data".

**5.** `order_id` is an **identifier**: unique for every row, with no pattern that generalises to new orders. Drop it from the features. A model can memorise IDs, which leads to overfitting, and new orders will have IDs it has never seen.

## A4.2 Univariate analysis

**1.**

- Mean **£371.19**, median **£40.00**, skew **0.894**.
- The mean is about 9× the median: a few expensive Tech items (£899–£1,250) pull the mean up. The column is **right-skewed** (a long tail to the right; mean > median).
- Report the **median** as the "typical price".

**2.** $Q_1 = 14.375$ and $Q_3 = 924$, so $IQR = 909.625$. The upper fence is $924 + 1.5 \times 909.625 = 2288.44$.

- **No outliers**: the largest price, 1250, is below 2288. The IQR is huge because the data is **bimodal**: many cheap Books/Home items and a cluster of expensive Tech items.
- So the "outliers" are really a separate group. A box plot **by category** would show it much better.

**3.** Tech 0.417, Books 0.333, Home 0.25 (5, 4 and 3 orders out of 12). A bar chart sorted descending shows Tech as the most common category, with no rare categories to group.

**4.**

- **(a)** $\bar x = 16/4 = 4$, and the deviations are $-3, -2, -1, 6$.
  - $m_2 = (9 + 4 + 1 + 36)/4 = 12.5$.
  - $m_3 = (-27 - 8 - 1 + 216)/4 = 180/4 = 45$.
  - $g_1 = 45/12.5^{1.5} = 45/44.19 = \mathbf{1.018}$.
- **(b)** $G_1 = 1.018 \times \sqrt{4 \times 3}/2 = 1.018 \times 1.732 = \mathbf{1.764}$, which matches `pd.Series([1,2,3,10]).skew()` = 1.7636. The adjustment corrects the bias of $g_1$ in small samples. For large $n$ the two agree.

**5.**

```python
for c in df.select_dtypes(include="number").columns:
    s = df[c].skew()
    flag = "  <- consider log transform" if s > 1 else ""
    print(f"{c:12s} skew = {s:6.2f}{flag}")
```

`f"{c:12s}"` pads the name to 12 characters, and `{s:6.2f}` prints 2 decimals in a field 6 wide, so the output lines up in columns.

## A4.3 Bivariate analysis

**1.**

1. $\bar x = 3$ and $\bar y = 60$. The deviations are $x$: $-2, -1, 0, 1, 2$ and $y$: $-8, -5, 1, 4, 8$.
2. $S_{xy} = 16 + 5 + 0 + 4 + 16 = 41$.
3. $S_{xx} = 4 + 1 + 0 + 1 + 4 = 10$.
4. $S_{yy} = 64 + 25 + 1 + 16 + 64 = 170$.
5. $r = 41/\sqrt{10 \times 170} = 41/41.23 = \mathbf{0.994}$: a very strong positive linear relationship.

**2.** Pearson **0.795**, Spearman **1.000**. Spearman correlates the **ranks**, and $y$ always increases with $x$ (it is perfectly *monotonic*), so the ranks match exactly. Pearson measures *linear* fit, and the jump to 100 breaks linearity. Use Spearman for monotonic but curved relationships, or when there are outliers.

**3.**

| city | Books | Home | Tech |
|---|---|---|---|
| Leeds | 0.50 | 0.25 | 0.25 |
| London | 0.25 | 0.00 | 0.75 |
| Manchester | 0.00 | 0.667 | 0.333 |

*Reading:* "75% of London orders are Tech, and London bought no Home items." Order 105, with no city, is excluded.

**4.**

```python
df.groupby("category").agg(mean_rating=("rating", "mean"),
                           revenue=("revenue", "sum"), orders=("order_id", "count"))
```

| category | mean_rating | revenue | orders |
|---|---|---|---|
| Books | 4.5 | 75 | 4 |
| Home | 2.5 | 190 | 3 |
| Tech | 4.0 | 4338 | 5 |

**Tech** makes 94% of revenue ($4338/4603$). Home has the worst ratings (2.5), which is worth investigating.

**5.**

- **(a)** The row totals are 80 and 70, the column totals 100 and 50, and $n = 150$. Each expected count is $E = \frac{\text{row} \times \text{col}}{n}$:
  - yes/Certified: $80 \times 100/150 = 53.33$;
  - yes/Denied: $26.67$;
  - no/Certified: $46.67$;
  - no/Denied: $23.33$.
- **(b)** Every $\lvert O - E\rvert = 6.67$, so $6.67^2 = 44.44$ in each cell:
$$\chi^2 = \frac{44.44}{53.33} + \frac{44.44}{26.67} + \frac{44.44}{46.67} + \frac{44.44}{23.33} = 0.833 + 1.667 + 0.952 + 1.905 = \mathbf{5.357}.$$
- **(c)** $df = (2 - 1)(2 - 1) = 1$. Since $5.357 > 3.841$, **reject $H_0$**: certification is associated with job experience. The p-value is 0.021.
- **(d)** `chi2_contingency(..., correction=False)` returns $\chi^2 = 5.357$, $p = 0.0206$, and the same expected table. (With the default Yates correction for 2×2 tables, the statistic is slightly smaller.)

## A4.4 Missing values

**1.**

- `city` (categorical): use the mode, or a "Unknown" category. `df.city.mode()` returns **two values, Leeds and London** (4 orders each), so `mode()[0]` picks **Leeds** only because it comes first alphabetically. That is an arbitrary choice; "Unknown" is more honest here.
- `qty` (a skewed count): median = **1**.
- `rating` (an ordinal score from 1 to 5): median = **4**, possibly plus a missing flag, since unhappy customers may not rate (MNAR).

**2.**

- **(a)** **MCAR**: random, unrelated to anything.
- **(b)** **MNAR**: missingness depends on the missing value itself, so add an indicator.
- **(c)** **MAR**: it depends on the observed variable *age*, so impute using age.

**3.** The observed values $2, 4, 6$ have $\bar x = 4$ and $s = \sqrt{(4 + 0 + 4)/2} = \mathbf{2.0}$. After mean imputation the data is $2, 4, 6, 4, 4$, with $s = \sqrt{8/4} = \mathbf{1.414}$.

- Mean imputation adds points exactly at the mean, so it **shrinks the variance**. Correlations are weakened, and confidence intervals become falsely narrow (overconfident).

**4.** The output is **[2, 10]**. NaN becomes the *training* median, 2, and 10 is kept. If you fitted on the test data, the imputer would use test-set information, which is leakage. In production you only ever have the training statistics anyway.

**5.**

```python
df["rating_missing"] = df["rating"].isnull().astype(int)
df["rating"] = df["rating"].fillna(df["rating"].median())
```

Create the flag **first**: after `fillna` there are no NaNs left to detect. (`SimpleImputer(strategy="median", add_indicator=True)` does both inside a Pipeline.)

## A4.5 Encoding

**1.** `pd.get_dummies(df.category, drop_first=True, dtype=int)` gives the columns `Home` and `Tech`. **Books** is the baseline: it comes first alphabetically, so it is dropped.

- A Tech order is `Home=0, Tech=1`.
- A Books order is `Home=0, Tech=0`.

**2.**

```python
OrdinalEncoder(categories=[["S", "M", "L", "XL"]])
```

This gives S=0, M=1, L=2, XL=3. Without `categories=`, the order would be alphabetical (L=0, M=1, S=2, XL=3), which scrambles the real order.

**3.** Leeds 4, London 4, Manchester 3. **Leeds and London get the same code (4)**, so the model can't tell them apart. Frequency encoding loses information when counts tie. It suits high-cardinality columns where the counts mostly differ.

**4.** $\text{enc} = \frac{3(1.0) + 5(0.4)}{3 + 5} = \frac{5}{8} = \mathbf{0.625}$. Without smoothing, a category seen 3 times with all positives would get 1.0, an unreliable, overfitted estimate. Smoothing pulls rare categories towards the global mean; frequent categories keep values close to their own mean.

**5.** One-hot with `drop="first"` gives $(6 - 1) + (5 - 1) + (4 - 1) + 1 + 1 + 1 = 5 + 4 + 3 + 3 = \mathbf{15}$ columns. Adding 3 numeric and 1 ordinal gives **19 features** in total.

## A4.6 Scaling and transformations

**1.** $\mu = 120/5 = 24$. The deviations are $-22, -20, -18, -16, 76$, and their squares sum to $484 + 400 + 324 + 256 + 5776 = 7240$, so $\sigma = \sqrt{7240/5} = \sqrt{1448} = 38.05$.

- **(a)** $z = (-0.578, -0.526, -0.473, -0.420, 1.997)$.
- **(b)** Min–max (range 98): $(0, 0.0204, 0.0408, 0.0612, 1)$.
- **(c)** Median 6; $Q_1 = 4$, $Q_3 = 8$, $IQR = 4$: $(-1, -0.5, 0, 0.5, 23.5)$.

**Robust scaling** keeps the first four values well spread (−1 to 0.5). The other two methods squash them together because of the outlier.

**2.** The scaler learned min = 10 and range = 20, so 40 becomes $(40 - 10)/20 = \mathbf{1.5}$ and 5 becomes $\mathbf{-0.25}$. That is **not a bug**: new data can fall outside the training range. Be aware of it if a model or activation assumes [0, 1]. (`MinMaxScaler(clip=True)` clips these values.)

**3.** These need scaling: **KNN, logistic regression with an L2 penalty, K-means, PCA, SVM**. These don't: random forest, XGBoost, decision tree (threshold splits are unaffected).

**4.** The mean is **37.4**, the median **31.0**, and the skew **1.99** (strongly right-skewed). After taking logs the skew is **1.01**. The log roughly halved the skew. It is still moderately skewed because of the 90; a Box–Cox transform could go further.

**5.** `log1p` gives **0, 2.303, 4.605, 6.908**. Each ×10 in $(1 + x)$ adds about 2.303 ($\ln 10$). `log1p` is used because counts include **0**, and $\ln 0 = -\infty$ while $\ln(1 + 0) = 0$.

## A4.7 Pipelines and leakage

**1.** There are two leaks.

1. The mean used in `fillna` is computed on **all** rows, test rows included.
2. The scaler is fitted on all rows **before** the split, so the test set's mean and SD leak into training.

The test score is then slightly optimistic. Correct version: **split first**, and let a Pipeline fit the imputer and scaler on the training data only.

```python
X_tr, X_te, y_tr, y_te = train_test_split(df[num_cols], y, test_size=0.2, random_state=42)
pipe = Pipeline([("imp", SimpleImputer(strategy="mean")), ("sc", StandardScaler()),
                 ("clf", LogisticRegression(max_iter=1000))])
pipe.fit(X_tr, y_tr); pipe.score(X_te, y_te)
```

**2.**

```python
d = df.dropna(subset=["rating"]).copy()
y = (d["rating"] >= 4).astype(int)
X = d[["qty", "price", "city", "category"]]
pre = ColumnTransformer([
    ("num", Pipeline([("imp", SimpleImputer(strategy="median")), ("sc", StandardScaler())]), ["qty", "price"]),
    ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                      ("ohe", OneHotEncoder(handle_unknown="ignore"))]), ["city", "category"]),
])
model = Pipeline([("pre", pre), ("clf", LogisticRegression(max_iter=1000))]).fit(X, y)
```

This leaves 10 rows, 7 of them high-rated. The training accuracy is 1.0, which means nothing with 10 rows: there is no test set, and the model has just memorised them. The point here is the **structure**. With real data you would split, or cross-validate.

**3.** The names of the output columns after preprocessing: `num__qty`, `num__price`, `cat__city_Leeds`, `cat__city_London`, `cat__city_Manchester`, `cat__category_Books`, `cat__category_Home`, `cat__category_Tech`. Use them to label coefficients or feature importances (otherwise you just have column 0, 1, 2…).

**4.** With 5% positives, a random split could easily put, say, 2% positives in the test set and 6% in training. The metrics would then be noisy and the model trained on a different balance. `stratify=y` guarantees 5% in both parts. At 50/50, random splits are naturally close to balanced.

**5.** The deployed model must see **exactly the same preprocessing** (the same medians, the same scaling parameters, the same one-hot columns) as during training. Saving the whole Pipeline stores those fitted parameters alongside the classifier. Saving only the classifier means re-creating the preprocessing by hand, which is easy to get wrong, and wrong preprocessing gives silently wrong predictions.

## A4.8 pandas power tools

**1.**

```python
df.loc[(df.category == "Tech") & (df.city == "London") & (df.price > 500), "order_id"]
```

This gives **[102, 103]**. Order 106 is London Tech but only £45.

`df.query("category == 'Books' and qty >= 2")` gives orders **[101, 109]**.

**2.**

| city | revenue | orders | avg_price |
|---|---|---|---|
| Leeds | 1185 | 4 | 285.62 |
| London | 2274 | 4 | 550.69 |
| Manchester | 1129 | 3 | 364.67 |

**London** has the highest revenue. The cities total £4,588: order 105 (£15) has **no city**, so `groupby` drops it, and $4603 - 15 = 4588$. Use `groupby("city", dropna=False)` to keep a NaN group. (Leeds's count of 4 includes order 112, which has NaN revenue.)

**3.**

```python
df["city_share"] = df["revenue"] / df.groupby("city")["revenue"].transform("sum")
```

Order 103: $1250/2274 = \mathbf{0.550}$. It alone is 55% of London's revenue.

**4.**

| month | Books | Home | Tech |
|---|---|---|---|
| 2026-01 | 25 | 0 | 2149 |
| 2026-02 | 15 | 60 | 90 |
| 2026-03 | 35 | 130 | 2099 |

**January** had no Home revenue.

**5.**

- **(a)** The left join has **12 rows**, and **2** have a missing tier (Farah and Gita are not in `cust`).
- **(b)** The inner join has **10** rows. The outer join has **13**: 10 `both`, 2 `left_only` and 1 `right_only` (Hari, who has no orders).
- **(c)** Revenue by tier: Bronze **1115** (Dev), Gold **1370** (Asha + Chloe), Silver **2048** (Ben + Eve).

**6.** `pd.qcut(df.price, 4)` puts **3 orders in each quartile** (12/4). `pd.cut(df.rating, [0, 2, 3, 5], labels=["low", "mid", "high"])` gives high 7, mid 2, low 1, NaN 2.

**7.** January **£2,174**, February **£165**, March **£2,264**.

**8.**

| store | month | sales |
|---|---|---|
| A | Jan | 100 |
| B | Jan | 80 |
| A | Feb | 120 |
| B | Feb | 90 |

## A4.9 Outliers

**1.**

- **(a)** **IQR:** $Q_1 = 15$, $Q_3 = 19$, $IQR = 4$, so the fences are $[9, 25]$. **58 is flagged.**
- **(b)** **z:** $\bar x = 20.89$, $s = 14.18$, $z = 2.62$. **Not flagged.**
- **(c)** **Modified z:** median 16, MAD 2, $M = 0.6745 \times 42/2 = 14.16$. **Flagged.**

*Masking* means the outlier inflates the mean and SD used to judge it, so it hides itself. Robust methods (IQR, MAD) use statistics the outlier can't distort.

**2.**

```python
x = pd.Series([12, 14, 15, 15, 16, 18, 19, 21, 58])
q1, q3 = x.quantile([.25, .75]); iqr = q3 - q1
print(x.clip(q1 - 1.5 * iqr, q3 + 1.5 * iqr).tolist())
```

The output is `[12, 14, 15, 15, 16, 18, 19, 21, 25]`.

**3.**

- **(a)** An age of 420 is a data error: **correct it or set it to NaN and impute**.
- **(b)** The £2m house is genuine but extreme: **log-transform the price**, or cap it, or use a robust or tree model. Don't delete it unless it is out of scope.
- **(c)** The £9,000 transaction: **keep it and flag it**. Extremes are exactly the signal in fraud detection.

**4.** The fences are learned parameters (they come from quartiles). Computing them with the test data included leaks test information. The test set must be treated like future, unseen data.

## A4.10 Feature engineering

**1.**

```python
df = df.sort_values(["customer", "date"])
df["days_since_prev"] = df.groupby("customer")["date"].diff().dt.days
```

The gaps are Asha 37, Ben 44, Chloe 67, Dev 17 and Eve 26 days. **Dev** reordered fastest. Farah and Gita have only one order each, so NaN.

**2.**

```python
df["n_orders"] = df.groupby("customer")["order_id"].transform("count")
```

**Farah and Gita** have 1 order; everyone else has 2.

**3.** 5 January 2026 was a **Monday**. **4** orders were at a weekend: 14 February (Sat), 15 March (Sun), 21 March (Sat) and 28 March (Sat).

**4.** Three sensible features:

- `company_age = 2026 - yr_of_estab`: older firms may have more established sponsorship records.
- `wage_annual`: convert `prevailing_wage` to a yearly figure using `unit_of_wage` (Hour × 2080, Week × 52, Month × 12). Raw wages in different units aren't comparable, and this is the biggest win.
- `wage_per_employee`, or a log of the employee count: size effects are multiplicative.

Each must be computable at application time, and these are.

**5.** The "average over *all* orders" includes **future** orders, and possibly the current order's outcome, so the model sees information it won't have at prediction time. That is leakage. Fix: use only *previous* orders.

```python
df = df.sort_values(["customer", "date"])
df["prev_avg"] = df.groupby("customer")["revenue"].transform(lambda s: s.expanding().mean().shift(1))
```

# Part 5 answers

## A5.1 Choosing charts

**1.**

- **(a)** A **line chart** (time on the x-axis).
- **(b)** A **bar chart**, or a pie/donut, which is acceptable for 3 slices.
- **(c)** A **histogram**, or histogram + KDE, or a box plot.
- **(d)** A **scatter plot** coloured by fuel type, plus trend lines.
- **(e)** A **horizontal bar chart sorted descending** (perhaps the top 10 + "Other").
- **(f)** A **card / big number** with a comparison (vs target, vs last year).

**2.**

- "Revenue by month" → "**Revenue peaked in March at £2.3k after a weak February**" (state the actual finding).
- "Certification rate by education" → "**Doctorate applicants are certified far more often than high-school applicants**" (put the real percentages in).

**3.** A truncated y-axis on a **bar** chart exaggerates the difference: bar length encodes value, so the axis must start at **0**. Alternatives: use a dot plot or a line chart, where a non-zero baseline is acceptable, or annotate the difference ("+2.7%").

**4.**

- Remove the 3-D and the "explode" (they distort the angles).
- Replace the pie with a sorted **bar chart** (9 slices is too many for a pie).
- Label directly instead of using a legend.
- Highlight the one important category in colour and make the rest grey.
- Add an insight title.

## A5.2 matplotlib and seaborn

**1.** The mean of `tip_pct` is **16.08%** and the median **15.48%** (slightly right-skewed by a few very generous tips).

```python
tips["tip_pct"] = tips["tip"] / tips["total_bill"] * 100
fig, ax = plt.subplots()
sns.histplot(tips["tip_pct"], kde=True, ax=ax)
ax.axvline(tips["tip_pct"].median(), color="red", ls="--", label="median 15.5%")
ax.set(title="Most tips are 12–20% of the bill", xlabel="Tip (% of bill)"); ax.legend()
```

`ax.axvline(x)` draws a vertical line across the whole plot at $x$. `ls="--"` makes it dashed.

**2.** The mean tips are Thur 2.77, Fri 2.73, Sat 2.99 and **Sun 3.26** (the highest).

```python
m = tips.groupby("day", observed=True)["tip"].mean()
fig, ax = plt.subplots()
bars = ax.bar(m.index.astype(str), m.values, color=["grey", "grey", "grey", "tab:blue"])
ax.bar_label(bars, fmt="$%.2f")
ax.set(title="Sunday diners tip the most", ylabel="Mean tip ($)")
```

`observed=True` keeps only the categories that actually occur (`day` is a categorical dtype). `ax.bar_label(bars, fmt=…)` writes each bar's value on top. Colouring only Sunday follows the "colour to highlight" rule.

**3.**

```python
sns.lmplot(data=tips, x="total_bill", y="tip", hue="time")
```

Or use `sns.regplot(...)` for a single fitted line. The correlation is `tips.total_bill.corr(tips.tip)` = **0.676**: a moderately strong positive relationship. Bigger bills get bigger tips, but with a lot of spread.

**4.**

```python
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
sns.countplot(data=tips, x="time", ax=ax[0]).set_title("Most meals are dinners (176 vs 68)")
sns.boxplot(data=tips, x="smoker", y="tip_pct", ax=ax[1]).set_title("Smokers' tip % varies more")
plt.tight_layout(); plt.savefig("tips.png", dpi=150)
```

There are 176 dinners and 68 lunches. The mean tip % is 16.32 for smokers and 15.93 for non-smokers: very similar on average, but the smokers' box is wider.

**5.**

```python
mon = df.set_index("date")["revenue"].resample("ME").sum()
fig, ax = plt.subplots()
ax.plot(mon.index, mon.values, marker="o")
ax.annotate(f"Peak £{mon.max():,.0f}", xy=(mon.idxmax(), mon.max()),
            xytext=(10, -15), textcoords="offset points")
ax.set(title="Revenue collapsed in February, then recovered", ylabel="£")
```

`idxmax()` gives the index label (the date) of the maximum: March, £2,264. `xy` is the point being labelled; `xytext` with `textcoords="offset points"` places the text 10 points right and 15 down from it.

## A5.3 Power BI and DAX

**1.** For 2026 with no slicer: Total Sales = **200**, Sales LY = 160, YoY % = $(200 - 160)/160 = \mathbf{25\%}$.

**2.**

- India: 2026 = 25 + 55 = 80, and 2025 = 60 + 20 = 80, so **YoY = 0%**.
- UK: 2026 = 70 + 40 + 10 = 120, and 2025 = 50 + 30 = 80, so **YoY = 50%**.

The overall 25% hides a flat India and a booming UK. This is why slicing matters.

**3.** In the UK 2026 context, the Laptop row is $70 / 120 = \mathbf{58.3\%}$. `ALL(Product)` removes the Laptop filter but keeps UK and 2026.

**4.**

```dax
Tech Share = DIVIDE ( CALCULATE ( [Total Sales], Product[Category] = "Tech" ),
                      CALCULATE ( [Total Sales], ALL ( Product ) ) )
```

For 2026: Tech = 70 + 40 + 55 = 165, so $165/200 = \mathbf{82.5\%}$.

**5.** For 2026, the rows with Amount > 40 are 70 (UK Laptop) and 55 (India Laptop), so **125**. `FILTER` iterates over the rows already filtered to 2026, and `SUMX` adds up their amounts.

**6.** It shows **120** (the UK 2026 total). `CALCULATE`'s filter `Country = "UK"` **replaces** the existing filter on that column (India), while the Year = 2026 filter is kept. The measure deliberately ignores the row's country, which is useful for "compare every country with the UK" visuals.

**7.**

- The **fact table** is `Sales` (DateKey, CountryKey, ProductKey, Amount).
- The **dimension tables** are `Date` (Date, Year, Quarter, Month), `Country`/`Geography` (Country, Region) and `Product` (Product, Category).
- Each dimension connects **one-to-many** to Sales, with filters flowing from the dimension to the fact table. Drawn out, it is a star: Sales in the centre, three dimensions around it.

**8.**

- **(a)** Profit band per order: a **calculated column** (a fixed row-level label, used for slicing).
- **(b)** Average order value: a **measure** (`DIVIDE([Total Sales], [Total Orders])`; it must respond to filters).
- **(c)** Customer age group: a **calculated column**, in the Customer dimension.

## A5.4 Tableau

**1.**

- **(a)** $\text{SUM(Profit)}/\text{SUM(Sales)} = 15/110 = \mathbf{13.6\%}$.
- **(b)** The average of the row ratios is $(10\% + 50\%)/2 = \mathbf{30\%}$.
- **(c)** The sum of the row ratios is **60%**.

(a) is correct: profit ratio means total profit over total sales. (b) gives the tiny £10 order the same weight as the £100 order. (c) is meaningless. In Tableau, write `SUM([Profit])/SUM([Sales])`, not `[Profit]/[Sales]` (which is computed per row and then aggregated).

**2.**

```text
IF DATEDIFF('day', [Order Date], [Ship Date]) <= 1 THEN "Next-day"
ELSEIF DATEDIFF('day', [Order Date], [Ship Date]) <= 5 THEN "Standard"
ELSE "Slow" END
```

**3.** The first-order months are:

- Asha, Ben and Chloe: **January**;
- Dev: **February**;
- Eve, Farah and Gita: **March**.

So the cohort sizes are January 3, February 1, March 3. In Tableau, put `DATETRUNC('month', {FIXED [Customer] : MIN([Date])})` on Columns and `COUNTD([Customer])` on Rows.

**4.**

```text
SUM([Sales]) - { FIXED [Category] : AVG({ FIXED [Category], [Sub-Category] : SUM([Sales]) }) }
```

A simpler, common version for a view showing Sub-Category: `SUM([Sales]) - {EXCLUDE [Sub-Category] : AVG([Sales])}`. Note this compares with the category's average *per order line*. The nested FIXED version compares with the average *sub-category total*, which is usually what's meant.

**5.**

- A **quick filter** is a control the user sets (a dropdown or slider, e.g. Region). It filters the sheets it is applied to.
- A **filter action** is triggered by **clicking a mark** on one sheet (e.g. a state on the map), which then filters the other sheets.

Actions make dashboards feel interactive and guided. Quick filters are explicit controls.

## A5.5 Dashboard design

**1.** One good design:

- **KPIs:** total applications (25,480), certification rate (66.8%), median annual wage.
- **Visuals:**
  1. A bar chart of certification rate by education, titled "Higher education → higher certification".
  2. A map or bar chart of rate by region of employment.
  3. A box plot of annual wage by case status.
  4. A 100% stacked bar of job experience × status.
- **Filters:** continent, full-time position, unit of wage. Add a filter action from the region chart.
- Each title states the finding.

**2.** For example: "The 12 orders (Jan–Mar 2026) generated £4,603, 94% of it from Tech, which is only 5 orders. London is the largest market (£2,274), driven by one £1,250 order. Home products have the lowest ratings (2.5/5) and should be investigated. Revenue collapsed in February (£165) before recovering in March. Data quality issues were fixed: inconsistent names, a duplicate order, prices stored as text, and missing city/qty/rating values."

**3.**

- What decision will this dashboard support, and who will use it, and how often?
- Which KPIs and definitions do they trust (e.g. what counts as "revenue")?
- What level of detail and which filters do they need, and how fresh must the data be (the refresh schedule)?
