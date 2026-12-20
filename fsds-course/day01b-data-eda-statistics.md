# Day 1 (part 2): Data handling, EDA and the statistics behind it

**Goal:** given any unfamiliar table, get from "I've just loaded it" to "I understand it,
it's clean, and it's ready for a model", and be able to justify each decision.

**Course files:** `EDA/EDA_Session_1–8`, `EDA/Pandas_Df_Analysis.ipynb`, `STATISTICS/Session 1–12`,
`Numpy/Session_1–3`. Practice data: `DATA FILES/Visadataset.csv` (the dataset the EDA sessions use:
25,480 US visa applications, target `case_status` = Certified/Denied), and
`EDA Assignments/telecom_churn_data.csv`, `train_ctrUa4K.csv` (loan data).

➕ marks material that goes beyond the course.

---

## 1. First contact: the five-minute data audit

```python
import pandas as pd, numpy as np
df = pd.read_csv("Visadataset.csv")

df.shape            # rows, columns
df.head(); df.tail()
df.info()           # dtypes and non-null counts in one view
df.isnull().sum()   # missing values per column
df.duplicated().sum()
df.describe()                   # numeric summary
df.describe(include="object")   # categorical: count, unique, top, freq
df.nunique()        # spot IDs (all unique) and constants (1 unique value)

cat_cols = df.select_dtypes(include="object").columns
num_cols = df.select_dtypes(exclude="object").columns
```

Questions to answer before going on:
1. What is one row? (one application, one customer-month…)
2. What is the target, and is it numeric or categorical? How balanced is it? (`df[target].value_counts(normalize=True)`)
3. Which columns are IDs (`case_id`) and should be dropped from modelling?
4. Are any columns known only *after* the outcome? ➕ These cause **target leakage**. For example,
   in a churn dataset, "number of retention calls made" may happen *because* the customer was churning.
5. Are units consistent? In the visa data `prevailing_wage` is quoted per `Hour`, `Week`, `Month`
   or `Year` (`unit_of_wage`). Comparing wages without converting first is meaningless.

### pandas essentials (Session 1 + Pandas_Df_Analysis)
| Task | Code |
|---|---|
| Select by label / position | `df.loc[rows, "col"]`, `df.iloc[0:5, 2]` |
| Filter | `df[(df.continent == "Asia") & (df.prevailing_wage > 50000)]` |
| New column | `df["wage_yr"] = np.where(df.unit_of_wage == "Hour", df.prevailing_wage*2080, df.prevailing_wage)` |
| Group summary | `df.groupby("continent")["prevailing_wage"].agg(["mean", "median", "count"])` |
| Two-way table | `pd.crosstab(df.continent, df.case_status, normalize="index")` |
| Save / read | `df.to_csv("out.csv", index=False)`, `pd.read_excel("x.xlsx")` |
| ➕ Join | `pd.merge(a, b, on="id", how="left")` |
| ➕ Reshape | `df.pivot_table(index=…, columns=…, values=…, aggfunc="mean")`, `df.melt(…)` |

---

## 2. EDA: what to plot for which kind of column (Sessions 2–4)

| Analysis | Column types | Table | Plot |
|---|---|---|---|
| Univariate | categorical | frequency / relative frequency (`value_counts`) | bar, pie |
| Univariate | numerical | `describe`, percentiles | histogram, KDE, box plot |
| Bivariate | cat × cat | `pd.crosstab` | stacked / grouped bar |
| Bivariate | num × num | correlation | scatter, heatmap |
| Bivariate | cat × num | `groupby().mean()` | box plot per category, violin |
| Multivariate | many | correlation matrix | heatmap, pairplot, `hue=` |

**For a supervised project, always do each feature against the target.** For example
`pd.crosstab(df.education_of_employee, df.case_status, normalize="index")` shows how the
approval rate changes with education.

### Outliers (Session 3)
- **IQR rule:** with $IQR = Q_3 - Q_1$, flag $x < Q_1 - 1.5\,IQR$ or $x > Q_3 + 1.5\,IQR$ (the box-plot whiskers).
- **Z-score rule:** flag $|z| > 3$. Only sensible if the data is roughly normal.
- Treatments taught: replace with the median, or **cap** (winsorise) at chosen percentiles.
- ➕ First ask whether the outlier is an error (age = 999) or real (a CEO's salary). Real extremes
  usually call for a transform or a robust model, not deletion.

---

## 3. The statistics you actually need (STATISTICS sessions 1–12)

### Describing data
- **Levels of measurement:** nominal (colour), ordinal (education level), interval (°C), ratio (salary).
  The level decides which encoding and which averages make sense.
- **Central tendency:** mean (sensitive to outliers), median (robust), mode (categorical).
  Right (positive) skew: mean > median. Left skew: mean < median.
- **Dispersion:** range; variance $s^2 = \frac{1}{n-1}\sum (x_i-\bar x)^2$ (units squared); standard deviation $s$ (original units).
  ➕ Why $n-1$: it makes $s^2$ an *unbiased* estimator of $\sigma^2$, because one degree of freedom is used up estimating $\bar x$.
- **Percentiles / quartiles** (Session 8): "25% of applicants earn less than $Q_1$".
- **Covariance vs correlation** (Session 7): $r = \dfrac{\operatorname{cov}(X,Y)}{s_X s_Y}\in[-1,1]$, unit-free.
  It measures **linear** association only: $r \approx 0$ does not mean the variables are independent ($y=x^2$ on symmetric $x$).
  ➕ Spearman's rank correlation handles monotone non-linear relationships and is robust to outliers.

### The empirical rule vs Chebyshev (Session 6)
| Within | Normal data (empirical rule) | Any distribution (Chebyshev, $1-1/k^2$) |
|---|---|---|
| $\mu\pm1\sigma$ | 68% | at least 0% (no information) |
| $\mu\pm2\sigma$ | 95% | at least 75% |
| $\mu\pm3\sigma$ | 99.7% | at least 88.9% |

Session 3 uses exactly this test: if far fewer than 68% of wages lie within $\pm1\sigma$, the wage data isn't normal.

### Standardisation vs normalisation (Session 9 + EDA Session 6)
- **Z-score** (`StandardScaler`): $z = (x-\mu)/\sigma$, giving mean 0 and SD 1. Doesn't bound the range. The usual default.
- **Min–max** (`MinMaxScaler`): $x' = (x-\min)/(\max-\min) \in [0,1]$. Very sensitive to outliers. Common for neural-net/image inputs.
- ➕ `RobustScaler`: $(x - \text{median})/IQR$, for data with outliers.
- **Who needs scaling:** distance- and gradient-based models (KNN, K-means, SVM, PCA, neural nets,
  regularised regression). **Who doesn't:** tree models (decision tree, random forest, boosting).

### Sampling, CLT, estimation and hypothesis tests (Sessions 10–12)
- **Central Limit Theorem:** for $n$ large (≈30+), $\bar X \approx N(\mu, \sigma^2/n)$ whatever the
  population's distribution. The **standard error** is $\sigma/\sqrt n$.
- **Confidence interval** for a mean: $\bar x \pm z_{\alpha/2}\,\sigma/\sqrt n$ (use $t_{n-1}$ and $s$ when $\sigma$ is unknown).
  A 95% CI means that 95% of intervals built this way contain $\mu$. It does *not* mean "95% probability $\mu$ is in this one".
- **Hypothesis test, step by step** (course method):
  1. $H_0$ is the claim/status quo ($\mu = 50$); $H_1$ is the alternative ($\mu \ne 50$, or one-sided).
  2. Pick $\alpha$ (0.05).
  3. Test statistic $z = \dfrac{\bar x - \mu_0}{\sigma/\sqrt n}$.
  4. Reject $H_0$ if $|z| > 1.96$ (two-sided, 5%), or equivalently if the p-value < α.
  5. Conclude in words. Say "reject" or "fail to reject", **never "accept"** (as the course stresses).

  Course example: $\bar x = 28.1$, $\mu_0 = 25$, $\sigma = 8.46$, $n = 57$ gives
  $z = 3.1/(8.46/\sqrt{57}) = 2.77 > 1.96$, so reject $H_0$.

- ➕ **Which test when** (what you'll reach for in real projects):

| Question | Test | Python |
|---|---|---|
| Mean of one group vs a value | one-sample t | `scipy.stats.ttest_1samp` |
| Means of two groups | two-sample (Welch) t | `ttest_ind(a, b, equal_var=False)` |
| Same subjects before/after | paired t | `ttest_rel` |
| Means of 3+ groups | one-way ANOVA | `f_oneway` |
| Two categorical variables independent? | chi-square | `chi2_contingency(pd.crosstab(…))` |
| Non-normal, two groups | Mann–Whitney U | `mannwhitneyu` |
| Two proportions (A/B test) | two-proportion z | `statsmodels…proportions_ztest` |

- ➕ **Errors:** Type I means rejecting a true $H_0$ (probability α). Type II means missing a real effect
  (probability β; power = 1 − β). With huge datasets almost everything is "significant", so always also report the
  **effect size** (difference in means, odds ratio).

---

## 4. Feature engineering: turning columns into model inputs (EDA Sessions 5–8)

### Missing values (Session 7)
| Situation | Treatment |
|---|---|
| Numeric, roughly symmetric | mean |
| Numeric, skewed or with outliers | median |
| Categorical | mode, or a new category "Unknown" |
| Related to other columns | `KNNImputer` (average of the k most similar rows) |
| ➕ The fact that it's missing is informative | add a flag column `x_missing = x.isna()` |
| ➕ Mostly missing (>50–60%) | consider dropping the column |

➕ Ask *why* it's missing. Values missing at random are safe to impute. Values missing *because*
of the outcome (e.g. income left blank by high earners) bias the model.

### Encoding (Session 5)
- `LabelEncoder` / `OrdinalEncoder` map categories to 0, 1, 2…
  - Right for the **target** and for **ordinal** features (High School < Bachelor's < Master's < Doctorate):
    `OrdinalEncoder(categories=[["High School","Bachelor's","Master's","Doctorate"]])`.
  - ➕ **Wrong for nominal features** (continent) in linear/distance models. It invents an order
    (Asia=1 < Europe=2…) that the model will treat as meaningful.
- ➕ `OneHotEncoder` / `pd.get_dummies(drop_first=True)`: one 0/1 column per category. Standard for nominal features.
  Use `drop_first` for linear regression to avoid the dummy-variable trap (perfect multicollinearity).
- ➕ High-cardinality columns (zip code, product ID): group rare categories into "Other", or use target/frequency encoding.
- **fit vs transform** (as the course explains): `fit` learns the mapping (categories, means); `transform` applies it.
  ➕ Fit on train data only.

### Transformations for skewed data (Session 8)
- Right-skewed (wages, populations, counts): `np.log1p(x)`, `np.sqrt(x)`.
- **Box–Cox** (strictly positive data) and **Yeo–Johnson** (any sign): `PowerTransformer` picks λ
  automatically. λ = 1 means no change, λ = 0.5 is ≈ square root, λ = 0 is log.
- Why: linear models and many tests behave better with symmetric features and residuals.
  Trees don't care.

### ➕ Creating features (often the biggest win in real projects)
- Ratios and per-unit values: wage → annual wage, rooms per household.
- Dates: `yr_of_estab` → company age; also day-of-week, month, "is weekend".
- Aggregates: a customer's average spend over the last 3 months.
- Domain flags: `has_job_experience == "Y"`.

---

## 5. ➕ The leakage-proof way to put it together: pipelines

Every preprocessing step that *learns* something (means for imputing, scaling, category lists)
must learn it from the training data only, and the same fitted steps must be reused at prediction
time. A `Pipeline` + `ColumnTransformer` does both automatically:

```python
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder, OrdinalEncoder
from sklearn.linear_model import LogisticRegression

y = (df.case_status == "Certified").astype(int)
X = df.drop(columns=["case_id", "case_status"])
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)

num = ["no_of_employees", "yr_of_estab", "prevailing_wage"]
nominal = ["continent", "region_of_employment", "unit_of_wage",
           "has_job_experience", "requires_job_training", "full_time_position"]
ordinal = ["education_of_employee"]

pre = ColumnTransformer([
    ("num", Pipeline([("imp", SimpleImputer(strategy="median")), ("sc", StandardScaler())]), num),
    ("nom", OneHotEncoder(handle_unknown="ignore"), nominal),
    ("ord", OrdinalEncoder(categories=[["High School", "Bachelor's", "Master's", "Doctorate"]]), ordinal),
])
clf = Pipeline([("pre", pre), ("model", LogisticRegression(max_iter=1000))])
clf.fit(X_tr, y_tr)
print(clf.score(X_te, y_te))
# joblib.dump(clf, "visa.joblib")  -> one file holds the preprocessing AND the model
```

`stratify=y` keeps the Certified/Denied ratio the same in train and test. Always use it for classification.

---

## 6. ➕ SQL: the other half of "get the data"

In most jobs the data lives in a database, not a CSV. The course has SQL with another faculty
member (plus `Installation Materials/SQL_Server_Installation.docx` and the `Sqlite_Session.ipynb` notebook). The core you need:

```sql
SELECT continent, education_of_employee,
       COUNT(*)                                              AS n,
       AVG(CASE WHEN case_status = 'Certified' THEN 1.0 END) AS approval_rate
FROM   visa
WHERE  full_time_position = 'Y'
GROUP  BY continent, education_of_employee
HAVING COUNT(*) > 100
ORDER  BY approval_rate DESC;
```

Learn: `SELECT/WHERE/GROUP BY/HAVING/ORDER BY`, `JOIN`s (inner, left), subqueries/CTEs (`WITH …`),
window functions (`ROW_NUMBER() OVER (PARTITION BY … ORDER BY …)`, running totals).
In Python: `pd.read_sql(query, connection)`.

---

## 7. Mini-project for today (about 1.5 h)

Using `Visadataset.csv`:
1. Run the five-minute audit and write down the answers to the five questions in §1.
2. Convert `prevailing_wage` to an annual figure (Hour × 2080, Week × 52, Month × 12).
3. Make one plot of each kind in the table in §2, including each feature against `case_status`.
4. Use a chi-square test to check whether `education_of_employee` and `case_status` are independent.
5. Build the pipeline from §5, then swap in a `RandomForestClassifier`. Which scores better? (Day 2 explains why.)

## Self-check
1. Mean salary £48k, median £36k. What's the skew, and which average would you report?
2. Why is label-encoding `continent` a problem for logistic regression but not for a random forest?
3. You standardised the whole dataset, then split it. What's wrong, and how do you fix it?
4. p = 0.03 at α = 0.05. State the conclusion correctly.
5. A feature is 70% missing. Give two options.
6. Correlation between X and Y is 0.02. Can you conclude they are unrelated?

<details><summary>Answers</summary>

1. Right (positive) skew. Report the median, because a few very high earners pull the mean up.
2. Logistic regression treats the codes as numbers with an order and spacing (Europe = 2 × Asia), which is meaningless. A tree only splits on thresholds, so the arbitrary order does less harm (though one-hot is still often cleaner).
3. Test-set statistics leaked into training. Split first, fit the scaler on train only, then transform test. Or use a Pipeline.
4. Reject $H_0$ at the 5% level: there is significant evidence for $H_1$. (Not "$H_1$ is proven".)
5. Drop the column; or keep it with a "missing" flag plus imputation, if missingness carries information.
6. No. Correlation measures only *linear* association; the relationship could be non-linear (check a scatter plot, Spearman's correlation, or mutual information).
</details>
