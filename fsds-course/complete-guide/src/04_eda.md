# Part 4: Data analysis: cleaning, analysing and understanding data (EDA)

This part follows the course's EDA sessions 1–8: *loading → numerical analysis → categorical analysis → bivariate/multivariate → encoding → scaling → missing values → transformations.*


## 4.1 The five-minute audit (EDA Session 1)

::: terms
**Key terms for §4.1**

| Term | Meaning |
|---|---|
| **EDA (Exploratory Data Analysis)** | Investigating a dataset with summaries and plots *before* modelling: finding its structure, problems and patterns. |
| **Missing value (NaN)** | An empty cell. NaN = "Not a Number", pandas' missing-value marker. |
:::


```python
import pandas as pd, numpy as np
df = pd.read_csv("Visadataset.csv")
df.shape
df.head()
df.info()
df.describe()
df.describe(include="object")
df.isnull().sum()
df.duplicated().sum()
df.nunique()
cat_cols = df.select_dtypes(include="object").columns
num_cols = df.select_dtypes(exclude="object").columns
```

**Line by line**

- `pd.read_csv("Visadataset.csv")` reads a comma-separated file into a DataFrame. Useful options: `sep=";"`, `encoding="latin-1"` (for odd characters), `parse_dates=["date"]`, `na_values=["?", "NA"]` (extra strings to treat as missing). In Colab, either upload the file or `drive.mount` it first.
- `df.shape` gives (rows, columns): (25480, 12) for the visa data. Always check this first.
- `df.head()` shows the first 5 rows (`df.tail()` shows the last 5, and `df.sample(5)` shows random rows). It is a quick sanity check that the columns loaded correctly.
- `df.info()` lists each column's **dtype** and **non-null count**. A count below the row total means missing values. A numeric column showing `object` means it contains text (e.g. "1,200" or "N/A") and needs cleaning.
- `df.describe()` gives count, mean, std, min, 25%, 50%, 75% and max for the numeric columns. Look for impossible values (negative ages, a minimum of −26 employees in the visa data), and for big mean ≠ median gaps, which signal skew.
- `df.describe(include="object")` summarises the text columns: count, unique (the cardinality), top (the most frequent value) and freq.
- `df.isnull().sum()`: `isnull()` gives True/False for every cell; summing counts the True values per column, i.e. the missing values per column.
- `df.duplicated().sum()` gives the number of rows that are exact copies of an earlier row. Remove them with `df.drop_duplicates()`.
- `df.nunique()` gives the distinct values per column. A column where nunique equals the number of rows is an **ID** (like `case_id`): drop it before modelling, because it carries no generalisable information.
- `select_dtypes(include="object").columns` gives the list of text columns; `exclude="object"` gives the numeric ones. You'll loop over these lists.

**Typical cleaning operations:**

```python
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
df["salary"] = pd.to_numeric(df["salary"].str.replace(",", ""), errors="coerce")
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df = df.drop(columns=["case_id"]).drop_duplicates()
df["city"] = df["city"].str.strip().str.title()
df.loc[df["no_of_employees"] < 0, "no_of_employees"] = np.nan
```

**Line by line**

- `df.columns.str.strip().str.lower().str.replace(" ", "_")` tidies the column names: remove surrounding spaces, lower-case them, and replace spaces with underscores. Then you can write `df.prevailing_wage`. `.str` gives string methods for a whole column at once.
- `pd.to_numeric(…, errors="coerce")` converts text to numbers. `errors="coerce"` turns anything unparseable into NaN instead of crashing.
- `pd.to_datetime(…)` parses dates. Afterwards you can use `df.date.dt.year`, `.dt.month` and `.dt.dayofweek` as features.
- `drop(columns=[…])` removes columns; `.drop_duplicates()` removes repeated rows. Methods can be chained.
- `.str.title()` makes "  hyderabad" and "HYDERABAD" both "Hyderabad", so they count as one category.
- `df.loc[condition, "col"] = np.nan`: `.loc[rows, column]` selects by **label or boolean mask**. Here, impossible negative employee counts are set to missing, to be imputed later.

::: practice
**✎ Practice 4.1: audit and clean** (answers: Answers PDF, A4.1)

Paste this dataset into Colab. It is used for **all** of Part 4's practice.

```python
import pandas as pd, numpy as np
shop = pd.DataFrame({
 "order_id": [101,102,103,104,105,106,107,108,109,110,111,112,110],
 "customer": [" asha","Ben","CHLOE","Asha ","Dev","ben","Eve","Dev","Chloe","Farah","Eve","Gita","Farah"],
 "city": ["Leeds","London","London","Leeds",None,"London","Manchester","Leeds","London","Manchester","Manchester","Leeds","Manchester"],
 "date": ["2026-01-05","2026-01-07","2026-01-07","2026-02-11","2026-02-14","2026-02-20","2026-03-02",
          "2026-03-03","2026-03-15","2026-03-21","2026-03-28","2026-03-30","2026-03-21"],
 "category": ["Books","Tech","Tech","Home","Books","Tech","Home","Tech","Books","Home","Tech","Books","Home"],
 "qty": [2,1,1,3,1,2,1,1,4,2,1,np.nan,2],
 "price": ["12.50","899","1,250","20","15","45","60","1,100","8.75","35","999","10","35"],
 "rating": [5,4,np.nan,3,4,5,2,4,5,np.nan,3,4,np.nan],
})
```

1. **Predict before running:** what are `shop.shape`, `shop.isnull().sum()` and `shop.duplicated().sum()`? What dtype will `price` have, and why?
2. Write the cleaning code to:
   - **(a)** drop the duplicate row;
   - **(b)** strip and title-case `customer`;
   - **(c)** convert `price` to a float;
   - **(d)** parse `date`;
   - **(e)** create `revenue = qty * price`.
3. After cleaning, how many **distinct** customers are there? Why would `nunique()` have given a different answer before step (b)?
4. What is `df["revenue"].sum()`? Explain why order 112 contributes nothing, and say whether that is the behaviour you want.
5. `order_id` has as many unique values as there are rows. What does that tell you, and what should you do with it before modelling?
:::

## 4.2 Univariate analysis (Sessions 2 and 3)

::: terms
**Key terms for §4.2**

| Term | Meaning |
|---|---|
| **Class imbalance** | When one target class is much rarer than the others (fraud is 1%). |
:::


**Numerical columns.** Look at the centre (mean, median), the spread (SD, IQR), the shape (skew, kurtosis), outliers (box plot, IQR rule) and the distribution (histogram + KDE).

```python
import matplotlib.pyplot as plt, seaborn as sns
for c in num_cols:
    print(c, "skew=%.2f" % df[c].skew(), "kurt=%.2f" % df[c].kurt())
    fig, ax = plt.subplots(1, 2, figsize=(10, 3))
    sns.histplot(df[c], kde=True, ax=ax[0])
    sns.boxplot(x=df[c], ax=ax[1])
    plt.show()
```

**Line by line**

- `for c in num_cols:` repeats the analysis for every numeric column.
- `"skew=%.2f" % value` is old-style formatting: `%.2f` means "a float with 2 decimals". The f-string equivalent is `f"skew={df[c].skew():.2f}"`.
- `plt.subplots(1, 2, figsize=(10, 3))` creates a **figure** with 1 row × 2 columns of **axes** (panels), 10 × 3 inches. `ax` is an array of the two panels.
- `sns.histplot(…, ax=ax[0])` draws the histogram in the left panel; `ax=` tells seaborn which panel to use.
- `sns.boxplot(x=…, ax=ax[1])` draws a horizontal box plot in the right panel. The dots beyond the whiskers are outliers by the 1.5×IQR rule.

**Reading the skew:** $\lvert\text{skew}\rvert < 0.5$ is roughly symmetric; 0.5–1 is moderate; above 1 is highly skewed (consider a log or Yeo–Johnson transform).

**Categorical columns.** Look at the counts, the proportions, rare categories, and class balance in the target.

```python
for c in cat_cols:
    print(df[c].value_counts(normalize=True).round(3).head(10))
    sns.countplot(y=df[c], order=df[c].value_counts().index); plt.show()
rare = df["region"].value_counts(normalize=True) < 0.01
df["region"] = df["region"].where(~df["region"].map(rare), "Other")
```

**Line by line**

- `value_counts(normalize=True).round(3).head(10)`: the proportions of the 10 most common categories, rounded to 3 decimals.
- `sns.countplot(y=…, order=…)`: a horizontal bar chart of counts, ordered from most to least frequent so it's easy to read.
- `rare = … < 0.01` gives a True/False Series indexed by category: True for categories under 1%.
- `df["region"].map(rare)` looks up each row's category in `rare`. `~` means NOT. `.where(cond, "Other")` keeps the value where `cond` is True and replaces it with "Other" elsewhere. The result: categories under 1% are merged into "Other", which reduces cardinality.

::: practice
**✎ Practice 4.2: univariate analysis** (answers: A4.2)

1. For the cleaned `price` column, compute the mean, the median and `skew()`. What does the gap between the mean and the median tell you? Is the column right- or left-skewed?
2. Using `np.percentile`, find $Q_1$, $Q_3$, the IQR and the upper fence for `price`. Are any prices outliers by the 1.5×IQR rule? Explain the result in plain words.
3. Give the proportions of `category` (`value_counts(normalize=True)`). What would a bar chart of these show?
4. **Maths.** For $x = (1, 2, 3, 10)$:
   - **(a)** compute the moment skewness $g_1 = m_3/m_2^{3/2}$ by hand, where $m_k = \frac1n\sum (x_i - \bar x)^k$;
   - **(b)** pandas reports the *adjusted* skewness $G_1 = g_1\frac{\sqrt{n(n-1)}}{n-2}$. Compute it and check it with `pd.Series([1,2,3,10]).skew()`.
5. Write a loop that, for every numeric column of a DataFrame, prints the skew and flags the column "consider log transform" if the skew is above 1.
:::

## 4.3 Bivariate and multivariate analysis (Session 4)

::: terms
**Key terms for §4.3**

| Term | Meaning |
|---|---|
| **Univariate / bivariate / multivariate** | Analysing one variable / a pair / many at once. |
:::


| Pair | Numbers | Plot |
|---|---|---|
| Numeric–numeric | Pearson / Spearman correlation | scatter, heatmap, pairplot |
| Categorical–numeric | group means/medians; t-test or ANOVA | box/violin plot per category |
| Categorical–categorical | crosstab (row %); $\chi^2$ test | stacked or grouped bar |

```python
df.corr(numeric_only=True)
sns.heatmap(df.corr(numeric_only=True), annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1)
pd.crosstab(df["education_of_employee"], df["case_status"], normalize="index")
df.groupby("continent")["prevailing_wage"].agg(["mean", "median", "count"])
sns.boxplot(data=df, x="case_status", y="prevailing_wage")
sns.pairplot(df[list(num_cols) + ["case_status"]], hue="case_status")
```

**Line by line**

- `df.corr(numeric_only=True)` gives the correlation matrix of the numeric columns. `numeric_only=True` skips the text columns (newer pandas requires it).
- `sns.heatmap(…, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1)`: a coloured grid of correlations. `annot` writes the numbers in the cells, `fmt` sets 2 decimals, `cmap` uses blue for negative and red for positive, and `vmin`/`vmax` fix the colour scale to [−1, 1] so the colours mean the same thing on every plot.
- `pd.crosstab(rows, cols, normalize="index")`: a contingency table of counts. `normalize="index"` makes each **row** sum to 1. *Reading it:* the certification rate for Doctorate versus High School applicants. If the rates differ a lot, education matters.
- `groupby("continent")["prevailing_wage"].agg([...])`: split by continent, take the wage column, and compute several statistics at once.
- `sns.boxplot(data=df, x=…, y=…)`: compare a numeric distribution across categories.
- `sns.pairplot(…, hue="case_status")`: scatter plots of every numeric pair, with histograms on the diagonal and points coloured by class. It shows separability at a glance (it is slow on big data, so sample first).

::: practice
**✎ Practice 4.3: bivariate analysis** (answers: A4.3)

1. **Maths.** For hours = (1, 2, 3, 4, 5) and score = (52, 55, 61, 64, 68), compute Pearson's $r$ by hand, using $r = S_{xy}/\sqrt{S_{xx}S_{yy}}$.
2. For $x = (1, 2, 3, 4, 5)$ and $y = (1, 4, 9, 16, 100)$, compute Pearson's and Spearman's correlations in Python. Why is Spearman exactly 1 while Pearson is not?
3. Produce `pd.crosstab(df.city, df.category, normalize="index")` for the cleaned shop data. Read one row out loud as a sentence.
4. Using named aggregation, produce, per category, the mean rating, the total revenue and the number of orders. Which category drives the revenue?
5. **Maths ($\chi^2$ test by hand).** Visa outcome by job experience:

   | | Certified | Denied |
   |---|---|---|
   | Experience: yes | 60 | 20 |
   | Experience: no | 40 | 30 |

   - **(a)** Compute the expected counts.
   - **(b)** Compute $\chi^2 = \sum (O - E)^2/E$.
   - **(c)** Give the degrees of freedom and test at 5% (the critical value is 3.841).
   - **(d)** Check with `scipy.stats.chi2_contingency(table, correction=False)`.
:::

## 4.4 Missing values (Session 7)

::: terms
**Key terms for §4.4**

| Term | Meaning |
|---|---|
| **Imputation** | Filling in missing values with estimates (mean, median, mode, model-based). |
:::


**Why the values are missing matters:**

- **MCAR** (Missing Completely At Random): unrelated to anything, e.g. a random data-entry glitch. Dropping rows is safe.
- **MAR** (Missing At Random): depends on *other* observed columns, e.g. older people skip the "social media" question. Impute using the other columns.
- **MNAR** (Missing Not At Random): depends on the *missing value itself*, e.g. high earners hide their income. The fact that it's missing is informative, so add a flag.

| Strategy | When |
|---|---|
| Drop rows | few missing (< 5%) and MCAR |
| Drop the column | most values missing (> 60–70%) and not important |
| Mean imputation | numeric, roughly symmetric, no outliers |
| **Median** imputation | numeric and skewed or with outliers (the safe default) |
| Mode, or a "Missing" category | categorical |
| KNN / iterative (model-based) imputation | relationships between columns matter |
| Missing-indicator column | the missingness itself is informative (MNAR) |

```python
from sklearn.impute import SimpleImputer, KNNImputer
df["age"] = df["age"].fillna(df["age"].median())
df["city"] = df["city"].fillna(df["city"].mode()[0])
df["income_missing"] = df["income"].isnull().astype(int)
num_imp = SimpleImputer(strategy="median")
knn_imp = KNNImputer(n_neighbors=5)
```

**Line by line**

- `.fillna(df["age"].median())` replaces NaNs with the column median. Doing this on the *whole* dataset leaks a little test information, so in real projects use the imputer inside a Pipeline (§4.7).
- `.mode()[0]` gives the most frequent category (the first one if there's a tie).
- `.isnull().astype(int)` makes a 0/1 flag column. `astype` converts the type (here bool → int).
- `SimpleImputer(strategy="median")` is the scikit-learn version. It *learns* the median at `fit` (on train) and *fills* at `transform` (on train and test).
- `KNNImputer(n_neighbors=5)` fills each missing value with the average of that column in the 5 most similar rows (by the other features). Scale the data first.

::: practice
**✎ Practice 4.4: missing values** (answers: A4.4)

1. For the cleaned shop data, choose a strategy for each of `city`, `qty` and `rating`, and compute the value each would be filled with. What is surprising about `city.mode()`?
2. Classify each case as MCAR, MAR or MNAR:
   - **(a)** a sensor fails randomly 1% of the time;
   - **(b)** people with high debt leave "debt" blank;
   - **(c)** younger respondents skip the "pension" question.
3. **Maths.** Data $(2, 4, 6, \text{NaN}, \text{NaN})$. Compute the sample SD of the observed values, then of the data after mean imputation. What does mean imputation do to the variance, and why does that matter for later statistics?
4. A `SimpleImputer(strategy="median")` is fitted on the training values `[1, 2, 3, NaN]`. What does it output for the test values `[NaN, 10]`? Why must it *not* be fitted on the test data?
5. Write code that adds a 0/1 missing-indicator column for `rating` **and** median-imputes it.
:::

## 4.5 Encoding categorical variables (Session 5)

::: terms
**Key terms for §4.5**

| Term | Meaning |
|---|---|
| **dtype** | A column's data type in pandas: `int64`, `float64`, `object` (text), `bool`, `datetime64`, `category`. |
| **Cardinality** | The number of distinct values in a column. High cardinality means many categories (e.g. city). |
| **Target (label, y, dependent variable)** | The column you want to predict. |
| **Encoding** | Converting categories to numbers so that models can use them. |
| **One-hot encoding / dummy variables** | One 0/1 column per category. |
| **Ordinal encoding** | Ordered integers that respect a natural order. |
| **Dummy-variable trap** | Perfect multicollinearity caused by keeping all $k$ one-hot columns alongside an intercept. |
:::


Models do maths, so they need numbers. The right encoding depends on the level of measurement (§2.1).

| Encoder | Output | Use for |
|---|---|---|
| **One-hot** (`OneHotEncoder`, `pd.get_dummies`) | one 0/1 column per category | **nominal** data, low cardinality |
| **Ordinal** (`OrdinalEncoder` with an order) | 0, 1, 2… respecting the order | **ordinal** data: High School < Bachelor's < Master's < Doctorate |
| Label (`LabelEncoder`) | 0, 1, 2… arbitrary | the **target** $y$ only |
| Frequency / target encoding | the category's count, or its mean target | high cardinality (target encoding must be done inside CV to avoid leakage) |

**Example.** Continent ∈ {Africa, Asia, Europe}.

- One-hot gives columns `continent_Asia` and `continent_Europe`, with Africa as the baseline (0, 0) after `drop="first"`.
- Why not label-encode it as 0, 1, 2? A linear model would believe that Europe = 2 × Asia and that Asia is "between" Africa and Europe, which is meaningless.
- The **dummy-variable trap**: with all 3 columns plus an intercept, Africa + Asia + Europe = 1 = the intercept column. That is perfect multicollinearity, so the coefficients can't be determined. Dropping one column fixes it (for linear models; trees don't care).

```python
pd.get_dummies(df, columns=["continent"], drop_first=True, dtype=int)
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, LabelEncoder
ohe = OneHotEncoder(handle_unknown="ignore", drop="first", sparse_output=False)
ord_enc = OrdinalEncoder(categories=[["High School", "Bachelor's", "Master's", "Doctorate"]])
y = LabelEncoder().fit_transform(df["case_status"])
```

**Line by line**

- `pd.get_dummies(df, columns=[…], drop_first=True, dtype=int)` replaces the listed columns with 0/1 dummy columns. It is quick for analysis, but it can produce *different columns* on new data that lacks a category. For models, use `OneHotEncoder`.
- `OneHotEncoder(handle_unknown="ignore", …)`: if a new category appears at prediction time, it is encoded as all zeros instead of crashing. `sparse_output=False` returns a normal dense array.
- `OrdinalEncoder(categories=[[…]])`: you **specify the order**, so High School = 0 … Doctorate = 3. Without this, it would sort alphabetically (Bachelor's = 0), which is wrong.
- `LabelEncoder().fit_transform(y)` maps the target labels to 0..k−1 (Certified = 0, Denied = 1, alphabetically).

::: practice
**✎ Practice 4.5: encoding** (answers: A4.5)

1. One-hot encode `category` with `drop_first=True`. Which category is the baseline? Write out the encoded values for a **Tech** order and for a **Books** order.
2. Write an `OrdinalEncoder` for T-shirt sizes S < M < L < XL. What would happen without `categories=`?
3. Frequency-encode `city` (the count of each city). Which two cities get the same code, and why could that be a problem?
4. **Maths (smoothed target encoding).** A category seen $n = 3$ times has target mean 1.0; the global mean is 0.4; the smoothing strength is $m = 5$. Compute
$$\text{enc} = \frac{n\bar y_{cat} + m\,\bar y_{global}}{n + m}.$$
   Why is smoothing needed for rare categories?
5. In the visa data, the nominal columns have 6, 5, 4, 2, 2 and 2 categories. How many columns does `OneHotEncoder(drop="first")` create? With 3 numeric and 1 ordinal column also passed through, how many features reach the model?
:::

## 4.6 Scaling (Session 6) and transformations (Session 8)

::: terms
**Key terms for §4.6**

| Term | Meaning |
|---|---|
| **fit / transform / fit_transform** | *Learn* parameters from data / *apply* them / do both. |
| **Robust scaling** | Scaling with the median and IQR, so outliers don't distort the result. |
| **Box–Cox / Yeo–Johnson** | Power transforms that make skewed data more normal (Box–Cox needs positive data; Yeo–Johnson doesn't). |
:::


**Why scale?** Features come in very different units: age 18–70, salary 15,000–200,000, rating 1–5. Any model that measures **distance** or uses **gradients** is dominated by the feature with the biggest numbers.

*Example:* in KNN, two applicants who differ by £1,000 in salary and 40 years in age are "closer" than two who differ by £2,000 and 0 years, because $\sqrt{1000^2 + 40^2} = 1000.8 < 2000$. Salary swamps age. After scaling, both features count fairly.

| Scaler | Formula | Result | Use when |
|---|---|---|---|
| **Standardisation** (`StandardScaler`) | $z = \dfrac{x - \mu}{\sigma}$ | mean 0, SD 1 (the shape is unchanged) | the default for linear/logistic regression, SVM, PCA, neural networks |
| **Min–max normalisation** (`MinMaxScaler`) | $x' = \dfrac{x - x_{\min}}{x_{\max} - x_{\min}}$ | squeezed into [0, 1] | bounded inputs (pixel values, neural networks); **very sensitive to outliers** |
| **Robust scaling** (`RobustScaler`) | $x' = \dfrac{x - \text{median}}{IQR}$ | median 0, IQR 1 | data **with outliers** (median and IQR ignore extremes) |
| Max-abs (`MaxAbsScaler`) | $x' = x/\max\lvert x\rvert$ | in [−1, 1], zeros stay zero | sparse data (text counts) |

**Worked example (all three, by hand).** $x = (10, 20, 30, 40, 100)$.

1. **Standardise.**
   - Mean $\mu = 200/5 = 40$.
   - Deviations: $-30, -20, -10, 0, 60$. Their squares: $900, 400, 100, 0, 3600$, summing to 5000.
   - `StandardScaler` uses the **population** SD (it divides by $n$, not $n - 1$): $\sigma = \sqrt{5000/5} = \sqrt{1000} = 31.62$.
   - $z = (-0.949, -0.632, -0.316, 0, 1.897)$.
2. **Min–max** ($x_{\min} = 10$, range $= 90$): $(0, 0.111, 0.222, 0.333, 1)$. The single outlier 100 squashes the other four values into [0, 0.33].
3. **Robust.**
   - The median is 30. With NumPy's default (linear interpolation) quartiles, $Q_1 = 20$ and $Q_3 = 40$, so $IQR = 20$.
   - $x' = (-1, -0.5, 0, 0.5, 3.5)$.
   - The bulk keeps a sensible spread, and the outlier simply shows up as large.

**Transformations change the *shape*** of a distribution, to reduce skew or stabilise variance. Scaling only shifts and stretches it.

| Transform | Formula | Use for |
|---|---|---|
| Log | $\ln x$ (or `np.log1p(x)` $= \ln(1 + x)$ when zeros occur) | right-skewed positive data: income, prices, counts. Turns multiplicative effects into additive ones. |
| Square root | $\sqrt x$ | counts; a milder version of log |
| Reciprocal | $1/x$ | very strong right skew (rates) |
| **Box–Cox** | $\dfrac{x^\lambda - 1}{\lambda}$ ($\lambda \ne 0$), or $\ln x$ ($\lambda = 0$) | **strictly positive** data; $\lambda$ chosen by maximum likelihood to make the result as normal as possible |
| **Yeo–Johnson** | a Box–Cox-like formula that also handles $x \le 0$ | any real data (the default in `PowerTransformer`) |
| Quantile transform | maps the ranks onto a normal or uniform distribution | very irregular distributions; destroys distances |

*Why log works:* $\ln 10 = 2.30$, $\ln 100 = 4.61$ and $\ln 1000 = 6.91$. Each **×10** becomes a **+2.30**, so a long right tail is pulled in. For the incomes $(18, 22, 25, 27, 30, 32, 35, 40, 55, 90)$ (in £k), the skewness falls from 1.99 to 1.01 after taking logs.

```python
from sklearn.preprocessing import StandardScaler, MinMaxScaler, RobustScaler, PowerTransformer, FunctionTransformer
import numpy as np
X_tr = np.array([[10], [20], [30], [40], [100]])
sc = StandardScaler().fit(X_tr)
print(sc.mean_, sc.scale_)
print(sc.transform([[55]]))
print(MinMaxScaler().fit(X_tr).transform([[120]]))
log_tf = FunctionTransformer(np.log1p)
pt = PowerTransformer(method="yeo-johnson")
X_pt = pt.fit_transform(X_tr); print(pt.lambdas_)
```

**Line by line**

- `StandardScaler().fit(X_tr)` **learns** $\mu$ and $\sigma$ from the training data only. scikit-learn wants a 2-D array (rows × columns), hence the double brackets.
- `sc.mean_` and `sc.scale_` are the learned parameters: 40 and 31.62. The trailing underscore is scikit-learn's convention for "learned during fit".
- `sc.transform([[55]])` applies the **training** parameters to a new value: $(55 - 40)/31.62 = 0.474$. New data is never re-fitted; that is how leakage is avoided.
- `MinMaxScaler…transform([[120]])` gives $(120 - 10)/90 = 1.222$. New values outside the training range fall outside [0, 1]. That is normal, but worth knowing.
- `FunctionTransformer(np.log1p)` wraps any NumPy function as a scikit-learn step, so it can go inside a Pipeline.
- `PowerTransformer(method="yeo-johnson")` finds the best $\lambda$ per column (stored in `pt.lambdas_`), and by default also standardises the output.

**Which models need scaling?** Those based on **distances or gradients**:

- KNN, SVM, K-means, PCA;
- linear and logistic regression (essential with Ridge/Lasso, because the penalty treats all coefficients alike);
- neural networks.

**Tree-based models** (decision trees, random forests, XGBoost) split on thresholds such as "salary > 50,000". Any monotonic rescaling keeps the same order, so the same splits are found. Scaling makes no difference to them.

> **Order of operations inside a Pipeline:** impute → (transform) → scale. Scaling before imputing would let NaNs poison the mean. Fit every step on the **training set only**.

::: practice
**✎ Practice 4.6: scaling and transformations** (answers: A4.6)

1. **Maths.** For $x = (2, 4, 6, 8, 100)$, compute by hand:
   - **(a)** standardisation (population SD, as `StandardScaler` uses);
   - **(b)** min–max;
   - **(c)** robust scaling (NumPy quartiles).

   Which one keeps the first four values well spread out?
2. A `MinMaxScaler` is fitted on `[10, 20, 30]`. What does it output for the new values 40 and 5? Is that a bug?
3. Which of these models need scaled features? KNN, random forest, logistic regression with L2 penalty, XGBoost, K-means, PCA, decision tree, SVM.
4. For incomes (£k) = (18, 22, 25, 27, 30, 32, 35, 40, 55, 90), compute the mean, the median and the skew, then the skew of $\ln(\text{income})$. Did the log help?
5. Compute `np.log1p` of 0, 9, 99 and 999. What pattern do you see, and why is `log1p` used instead of `log` for counts?
:::

## 4.7 Putting it together: a leak-free preprocessing pipeline

::: terms
**Key terms for §4.7**

| Term | Meaning |
|---|---|
| **Data leakage** | When information unavailable at prediction time (test data, or the future) sneaks into training, making scores unrealistically good. |
| **Pipeline** | A chain of preprocessing steps plus a model, fitted and applied as one object (this prevents leakage). |
| **ColumnTransformer** | Applies different preprocessing to different columns (scale the numbers, one-hot the categories). |
| **Stratified split** | A train/test split that keeps the class proportions the same in both parts. |
:::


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
model.fit(X_tr, y_tr)
print(model.score(X_te, y_te))        # about 0.73 accuracy
```

**Line by line**

- `X = df.drop(columns=["case_id", "case_status"])`: the features are everything except the ID (useless) and the target (that would be cheating).
- `y = (df["case_status"] == "Certified").astype(int)`: the comparison gives True/False, and `astype(int)` turns it into 1/0. Certified is now the positive class 1.
- `num`, `nominal`, `ordinal` are plain lists of column names, grouped by how each should be treated.
- `ColumnTransformer([(name, transformer, columns), …])` applies each transformer **only to its own columns**, then glues the outputs side by side.
  - `("num", Pipeline([...]), num)`: for the numeric columns, first impute the median, then standardise. The inner `Pipeline` chains the two steps.
  - `("nom", OneHotEncoder(...), nominal)`: one-hot the nominal columns.
  - `("ord", OrdinalEncoder(...), ordinal)`: ordinal-encode education in the right order.
- `Pipeline([("pre", pre), ("clf", LogisticRegression(max_iter=1000))])`: the full chain is *preprocess → classify*. `max_iter=1000` gives the solver enough iterations to converge (the default of 100 sometimes isn't enough, which triggers a warning).
- `train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)` holds out 20% for testing. `stratify=y` keeps the certified/denied ratio (about 67/33) the same in both parts. `random_state=42` makes the split reproducible.
- `model.fit(X_tr, y_tr)`: this one call fits the imputer, the scaler and the encoders **on the training data only**, then trains the logistic regression. That is why Pipelines prevent leakage.
- `model.score(X_te, y_te)` transforms the test set with the *already-learned* parameters, predicts, and returns the accuracy.
- Bonus: `joblib.dump(model, "visa.joblib")` saves the **whole** chain, so the deployed app applies identical preprocessing (Part 7).

::: practice
**✎ Practice 4.7: pipelines and leakage** (answers: A4.7)

1. **Find the leaks.** What is wrong with this code? Rewrite it correctly.

   ```python
   df["wage"] = df["wage"].fillna(df["wage"].mean())
   X = StandardScaler().fit_transform(df[num_cols])
   X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2)
   ```

2. Write a `ColumnTransformer` for the shop data that:
   - median-imputes and scales `qty` and `price`;
   - most-frequent-imputes and one-hot encodes `city` and `category`.

   Wrap it in a Pipeline with `LogisticRegression`, predicting `high_rating = rating >= 4` (drop the rows with missing ratings first).
3. What does `model.named_steps["pre"].get_feature_names_out()` return, and why is it useful?
4. Why does `stratify=y` matter more when the classes are 95/5 than when they are 50/50?
5. Explain in two sentences why `joblib.dump(model)` on the **whole Pipeline** is safer than saving only the classifier.
:::

## 4.8 pandas power tools: select, group, reshape, join, dates

::: terms
**Key terms for §4.8**

| Term | Meaning |
|---|---|
| **DataFrame** | pandas' 2-D table: rows with an index, and named columns that can each have a different type. |
| **Series** | One column of a DataFrame (a 1-D labelled array). |
| **groupby / transform / agg** | Split rows into groups and compute per group; `agg` returns one row per group, `transform` returns a value for every original row. |
| **merge / join** | Combine two tables on a key column (like SQL JOIN). |
| **pivot_table / melt** | Reshape long → wide (a summary grid) / wide → long ("tidy" data). |
| **resample** | Group a time-indexed series into regular periods (daily, monthly). |
:::


Most EDA questions are answered with a handful of pandas operations. This section uses the small **`shop`** dataset introduced in Practice 4.1 (12 orders after cleaning), so you can check every output by hand.

### Selecting rows and columns

```python
df[["customer", "price"]]
df.loc[df["city"] == "London", ["order_id", "price"]]
df.iloc[0:3, 1:4]
df[(df["category"] == "Tech") & (df["price"] > 500)]
df.query("category == 'Books' and qty >= 2")
df[df["city"].isin(["Leeds", "Manchester"])]
df.sort_values(["city", "price"], ascending=[True, False])
df.nlargest(3, "revenue")
```

**Line by line**

- `df[["customer", "price"]]`: a list of names inside the brackets gives a DataFrame with just those columns. Single brackets with one name give a Series.
- `df.loc[row_condition, columns]` selects **by label / boolean mask**. Here it gives the London rows, showing only two columns.
- `df.iloc[0:3, 1:4]` selects **by integer position**: rows 0–2 and columns 1–3. As with Python slicing, the end is excluded.
- `(cond1) & (cond2)`: combine conditions with `&` (and), `|` (or) and `~` (not). **The brackets around each condition are compulsory**, because `&` binds more tightly than `==`. Python's `and` doesn't work element-wise.
- `df.query("…")` does the same filtering as a readable string. Refer to Python variables as `@var`.
- `.isin([...])` is True when the value is in the list. It is the SQL `IN`.
- `sort_values([...], ascending=[True, False])` sorts by city A→Z, then by price high→low within each city (SQL `ORDER BY city, price DESC`).
- `nlargest(3, "revenue")` gives the top 3 rows by revenue. It is shorter than sorting and taking the head.

### Grouping: split → apply → combine

```python
df.groupby("city")["revenue"].sum()
df.groupby("city").agg(revenue=("revenue", "sum"),
                       orders=("order_id", "count"),
                       avg_price=("price", "mean"))
df.groupby(["city", "category"])["revenue"].sum().unstack(fill_value=0)
df["city_share"] = df["revenue"] / df.groupby("city")["revenue"].transform("sum")
df.groupby("category").filter(lambda g: len(g) >= 4)
```

**Line by line**

- `groupby("city")["revenue"].sum()` **splits** the rows by city, **applies** `sum` to each group's revenue, and **combines** the results into one Series indexed by city. It is SQL `SELECT city, SUM(revenue) … GROUP BY city`. Rows where the city is NaN are **dropped** by default (`dropna=False` keeps them as their own group).
- `.agg(new_name=("column", "function"), …)` is **named aggregation**: several statistics at once, with clean column names. The functions can be `"sum"`, `"mean"`, `"median"`, `"count"`, `"nunique"`, `"min"`, `"max"`, `"std"`, or your own lambda.
- `groupby([...]).sum().unstack(fill_value=0)`: grouping by two keys gives a Series with a two-level index. `unstack()` moves the inner level (category) into columns, giving a city × category table. Missing combinations become 0.
- `transform("sum")` returns a result **the same length as the original DataFrame**: each row gets its group's total. Dividing gives each order's share of its city's revenue. Compare this with `agg`, which returns **one row per group**.
- `filter(lambda g: len(g) >= 4)` keeps only the rows belonging to groups with at least 4 orders. It is like SQL `HAVING COUNT(*) >= 4`, but it returns the original rows.

### Reshaping: pivot_table and melt

```python
df["month"] = df["date"].dt.to_period("M")
df.pivot_table(index="month", columns="category", values="revenue",
               aggfunc="sum", fill_value=0, margins=True)
wide = pd.DataFrame({"store": ["A", "B"], "Jan": [100, 80], "Feb": [120, 90]})
long = wide.melt(id_vars="store", var_name="month", value_name="sales")
```

**Line by line**

- `.dt.to_period("M")` turns each date into its month (`2026-03`), a handy grouping key.
- `pivot_table(index=…, columns=…, values=…, aggfunc=…)` is Excel's pivot table: rows = months, columns = categories, cells = summed revenue. `fill_value=0` fills empty cells. `margins=True` adds "All" totals for each row and column.
- `melt` does the reverse (**wide → long**). `id_vars` are the columns to keep. Every other column becomes a row with two new columns: `month` (the old column name) and `sales` (the value). Plotting libraries, Power BI ("Unpivot") and most models want **long** ("tidy") data: one row per observation.

### Combining tables: merge and concat

```python
cust = pd.DataFrame({"customer": ["Asha", "Ben", "Chloe", "Dev", "Eve", "Hari"],
                     "tier": ["Gold", "Silver", "Gold", "Bronze", "Silver", "Gold"]})
m = df.merge(cust, on="customer", how="left", validate="many_to_one")
chk = df.merge(cust, on="customer", how="outer", indicator=True)
chk["_merge"].value_counts()
both = pd.concat([df_jan, df_feb], ignore_index=True)
```

**Line by line**

- `df.merge(cust, on="customer", how="left")` is SQL `LEFT JOIN`: every order is kept, and the tier is added where the customer exists in `cust`. Customers missing from `cust` (Farah, Gita) get `NaN` tiers. `how` can be `"inner"`, `"left"`, `"right"` or `"outer"`. Use `left_on=`/`right_on=` when the key columns have different names.
- `validate="many_to_one"` makes pandas **check** that each customer appears at most once in `cust`. Duplicate keys on the right silently multiply rows, which is one of the commonest bugs in analysis.
- `indicator=True` adds a `_merge` column saying `both`, `left_only` or `right_only`. It is the quickest way to audit a join: here there are 10 matched rows, 2 orders with no customer record, and 1 customer (Hari) with no orders.
- `pd.concat([a, b], ignore_index=True)` **stacks** tables with the same columns on top of each other (SQL `UNION ALL`). `ignore_index=True` renumbers the rows 0..n−1. `axis=1` would glue them side by side instead.

### Dates and time series

```python
df["date"] = pd.to_datetime(df["date"])
df["year"], df["month_num"] = df["date"].dt.year, df["date"].dt.month
df["weekday"] = df["date"].dt.day_name()
df.set_index("date")["revenue"].resample("ME").sum()
df.set_index("date")["revenue"].rolling("30D").mean()
(pd.Timestamp("2026-03-03") - pd.Timestamp("2026-02-14")).days
```

**Line by line**

- `.dt` is the date accessor (as `.str` is for text): `.year`, `.month`, `.day`, `.dayofweek` (Monday = 0), `.day_name()`, `.quarter`, `.is_month_end`.
- `resample("ME")` groups a **date index** into calendar months ("ME" = month-end; "W" = weekly, "D" = daily, "QE" = quarterly). `.sum()` totals each month. It is a groupby for time.
- `rolling("30D").mean()` gives a moving average over the previous 30 days. It smooths noise to show the trend.
- Subtracting two timestamps gives a `Timedelta`; `.days` extracts the whole days (17 here).

### Applying functions

```python
df["band"] = df["price"].apply(lambda p: "premium" if p >= 500 else "standard")
df["city_code"] = df["city"].map({"Leeds": "LDS", "London": "LDN", "Manchester": "MAN"})
df["price_band"] = pd.cut(df["price"], bins=[0, 50, 500, np.inf], labels=["low", "mid", "high"])
df["price_quartile"] = pd.qcut(df["price"], q=4, labels=["Q1", "Q2", "Q3", "Q4"])
df["is_big"] = np.where(df["revenue"] > 500, 1, 0)
```

**Line by line**

- `.apply(func)` runs a Python function on every value. It is flexible but slow on big data: prefer vectorised operations or `np.where` when you can.
- `.map(dict)` replaces each value using a lookup dictionary. Values not in the dict become NaN.
- `pd.cut(x, bins=[…], labels=[…])` makes **fixed-width bins** you choose: (0, 50], (50, 500], (500, ∞). The intervals are right-inclusive by default.
- `pd.qcut(x, q=4)` makes **quantile bins** with (roughly) equal *counts*: 3 orders in each quartile here.
- `np.where(cond, a, b)` is a vectorised if/else: `a` where the condition is True, `b` elsewhere.

::: practice
**✎ Practice 4.8: pandas power tools** (answers: A4.8)

Use the cleaned shop `df` from Practice 4.1.

1. List the `order_id`s of **Tech orders in London with a price above £500**, using a boolean mask. Then list the **Books orders with qty ≥ 2**, using `.query()`.
2. Produce the revenue, the order count and the average price per city. Which city has the highest revenue? Why do the city revenues sum to £4,588 rather than £4,603?
3. Add `city_share` (each order's share of its city's revenue) using `transform`. What is the share for order 103?
4. Build a month × category pivot table of revenue (fill 0). Which month had no Home revenue?
5. Merge with the `cust` tier table of §4.8:
   - **(a)** How many rows does the left join have, and how many have a missing tier?
   - **(b)** How many rows do the inner and outer joins have?
   - **(c)** What is the total revenue per tier?
6. Use `pd.qcut` to split `price` into quartiles. How many orders fall in each? Use `pd.cut` with bins [0, 2, 3, 5] to band `rating`.
7. Monthly revenue with `resample("ME")`: give the three totals.
8. Melt the `wide` store table of §4.8 into long format and write out the result.
:::

## 4.9 Outliers: detect, then decide

::: terms
**Key terms for §4.9**

| Term | Meaning |
|---|---|
| **MAD** | Median absolute deviation, a robust measure of spread: median of the absolute deviations from the median. |
| **Winsorising (capping)** | Replacing extreme values with a chosen limit (e.g. the IQR fence or the 99th percentile). |
| **Masking** | When an outlier inflates the mean/SD so much that a z-score test fails to flag it. |
:::


An **outlier** is a value far from the rest. It may be an **error** (a typo such as an age of 420, negative employees), a **genuine extreme** (a billionaire's income), or **the very thing you're looking for** (fraud). Never delete one automatically. Investigate first.

**Detection methods:**

| Method | Rule | Strength / weakness |
|---|---|---|
| **IQR (Tukey) rule** | outlier if $x < Q_1 - 1.5\,IQR$ or $x > Q_3 + 1.5\,IQR$ | robust: uses quartiles, so isn't distorted by the outliers themselves. The box-plot whiskers use this rule. |
| **z-score** | outlier if $\lvert z\rvert > 3$, where $z = \frac{x - \bar x}{s}$ | assumes roughly normal data. **Masking:** a big outlier inflates $\bar x$ and $s$, which can hide itself. |
| **Modified z-score** | $M = \dfrac{0.6745\,(x - \text{median})}{MAD}$; outlier if $\lvert M\rvert > 3.5$ | robust version of z. $MAD = \text{median}(\lvert x - \text{median}\rvert)$. The 0.6745 makes MAD comparable to the SD for normal data. |
| Model-based | Isolation Forest, Local Outlier Factor, DBSCAN noise points | multivariate (unusual *combinations*); needs tuning |

**Worked example.** $x = (12, 14, 15, 15, 16, 18, 19, 21, 58)$.

1. **IQR rule.** NumPy quartiles: $Q_1 = 15$, $Q_3 = 19$, so $IQR = 4$. The fences are $15 - 6 = 9$ and $19 + 6 = 25$. **58 is an outlier.**
2. **z-score.**
   - $\bar x = 188/9 = 20.89$ and $s = 14.18$.
   - $z_{58} = (58 - 20.89)/14.18 = 2.62 < 3$, so **not flagged**.
   - This is masking: the 58 itself inflated $s$ from about 3 to 14.
3. **Modified z.**
   - The median is 16. The absolute deviations are $4, 2, 1, 1, 0, 2, 3, 5, 42$, so $MAD = 2$.
   - $M_{58} = 0.6745 \times 42/2 = 14.2 \gg 3.5$, so **flagged**.

**Treatment options:**

| Option | Code | When |
|---|---|---|
| Correct or remove | `df = df[df.age.between(0, 110)]` | clear data errors |
| **Cap (winsorise)** at the fences or the 1st/99th percentiles | `df["x"] = df["x"].clip(lower, upper)` | genuine but extreme values that would dominate a linear model |
| Transform | `np.log1p(x)` | right-skewed data with a long tail |
| Robust methods | `RobustScaler`, median, Huber regression, tree models | keep the data and use methods that aren't sensitive to outliers |
| Flag | `df["x_outlier"] = (z.abs() > 3).astype(int)` | the extremeness itself is informative |

```python
q1, q3 = df["price"].quantile([0.25, 0.75])
iqr = q3 - q1
lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
outliers = df[(df["price"] < lower) | (df["price"] > upper)]
df["price_capped"] = df["price"].clip(lower, upper)
lo, hi = df["price"].quantile([0.01, 0.99])
df["price_w"] = df["price"].clip(lo, hi)
```

**Line by line**

- `.quantile([0.25, 0.75])` returns both quartiles. Unpacking them into `q1, q3` works because a two-element Series unpacks like a tuple.
- The fences are computed exactly as in the worked example.
- `outliers = df[(…) | (…)]` gives the rows outside either fence, **to inspect them**: look at them before deciding anything.
- `.clip(lower, upper)` replaces values below `lower` with `lower` and values above `upper` with `upper`. This is capping.
- Percentile capping at the 1st/99th percentiles (winsorising) is the alternative when the IQR fences are too aggressive for skewed data.
- As with every learned value, compute the fences **on the training set** and apply them to the test set.

::: practice
**✎ Practice 4.9: outliers** (answers: A4.9)

1. **Maths.** For $x = (12, 14, 15, 15, 16, 18, 19, 21, 58)$, apply:
   - **(a)** the IQR rule;
   - **(b)** the $\lvert z\rvert > 3$ rule;
   - **(c)** the modified z-score rule.

   Which methods flag 58? Explain the word "masking".
2. Write the code to cap `x` at the IQR fences and print the result.
3. For each case, say whether you would remove, cap, transform, or keep and flag:
   - **(a)** an age of 420;
   - **(b)** a £2m house in a dataset of mostly £200k houses, for a price model;
   - **(c)** a £9,000 card transaction in a fraud dataset.
4. Why should outlier fences be computed on the training set only?
:::

## 4.10 Feature engineering: making the data more informative

::: terms
**Key terms for §4.10**

| Term | Meaning |
|---|---|
| **Feature (X, predictor, independent variable, input)** | A column used to make the prediction. |
| **Feature engineering** | Creating new, more informative input columns (ratios, date parts, group statistics, lags). |
:::


**Feature engineering** creates new input columns that expose patterns more directly. It is often worth more than switching algorithm, especially for linear models, which can't invent ratios or interactions themselves.

| Type | Example | Code |
|---|---|---|
| Date parts | month, weekday, is_weekend, quarter, days since an event | `df.date.dt.month`, `df.date.dt.dayofweek >= 5` |
| Ratios and differences | price per unit, wage per employee, debt-to-income | `df.a / df.b` |
| Binning | age bands, price bands | `pd.cut`, `pd.qcut` |
| Group statistics | a customer's order count, their average spend, the deviation from the city average | `groupby(...).transform(...)` |
| Lags and differences (time) | days since the customer's previous order; last month's sales | `groupby(...).diff()`, `.shift(1)` |
| Interactions | income × age; polynomial terms | `df.a * df.b`, `PolynomialFeatures` |
| Text | length, word count, contains "free" | `df.text.str.len()`, `.str.contains("free")` |
| Domain flags | `is_premium = price ≥ 500` | `np.where` |

```python
df = df.sort_values(["customer", "date"])
df["days_since_prev"] = df.groupby("customer")["date"].diff().dt.days
df["n_orders"] = df.groupby("customer")["order_id"].transform("count")
df["avg_spend"] = df.groupby("customer")["revenue"].transform("mean")
df["is_weekend"] = (df["date"].dt.dayofweek >= 5).astype(int)
df["company_age"] = 2026 - df["yr_of_estab"]
df["wage_per_employee"] = df["prevailing_wage"] / df["no_of_employees"]
```

**Line by line**

- `sort_values(["customer", "date"])` puts each customer's orders in time order, which is essential before any `diff` or `shift`.
- `groupby("customer")["date"].diff()` gives, for each row, the time since **that customer's** previous order. It is `NaT` for each customer's first order. `.dt.days` converts it to a number. (Asha: 5 January → 11 February is 37 days.)
- `transform("count")` / `transform("mean")` attach the customer-level statistics to every row (§4.8), so the model sees "this is a repeat customer who usually spends a lot".
- `dayofweek >= 5` is True for Saturday (5) and Sunday (6). `.astype(int)` gives 0/1.
- `company_age` (for the visa data) is more meaningful than the raw founding year, and **wage per employee** combines two weak features into one that may be stronger. Watch for division by zero (or by the invalid negative employee counts: clean them first).
- **Leakage check:** a feature must be computable **at prediction time**. "Customer's average spend over *all* their orders" uses the future if you predict order by order. Use only past orders (`expanding().mean().shift(1)`) in that case.

::: practice
**✎ Practice 4.10: feature engineering** (answers: A4.10)

1. For the cleaned shop data, compute `days_since_prev` for each customer's second order. Which customer reordered fastest?
2. Add `n_orders` (orders per customer) using `transform`. Which customers have only one order?
3. On what weekday was 5 January 2026? How many of the 12 orders were placed at a weekend?
4. Suggest three engineered features for the visa dataset, and say why each might help predict `case_status`.
5. **Leakage.** You predict whether *each new order* will be returned, and you add the feature "customer's average revenue over all their orders". What is wrong with it, and how do you fix it?
:::

::: watch
**▶ Watch for Part 4 (pandas and EDA)**

1. **Keith Galli: "Complete Python Pandas Data Science Tutorial! (2024 Updated Edition)"**. Loading, filtering, groupby, merging, cleaning.
2. **Corey Schafer: "Python Pandas Tutorial"** series (DataFrames, indexes, filtering, updating, sorting, grouping, missing values, dates). One topic per video.
3. **Rob Mulla: "Exploratory Data Analysis with Pandas Python"**. A real EDA done live, start to finish.
4. **Data School (Kevin Markham)**: his scikit-learn videos on **ColumnTransformer, Pipeline and OneHotEncoder**. The exact pattern of §4.7.
5. **Krish Naik**: his EDA and feature-engineering playlists (missing values, encoding, outliers). The closest in style to your course.
:::
