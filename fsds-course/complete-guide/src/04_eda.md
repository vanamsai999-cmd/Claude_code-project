# Part 4: Data analysis: cleaning, analysing and understanding data (EDA)

This part follows the course's EDA sessions 1–8: *loading → numerical analysis → categorical analysis → bivariate/multivariate → encoding → scaling → missing values → transformations.*

::: terms
**Key terms for Part 4**

| Term | Meaning |
|---|---|
| **EDA (Exploratory Data Analysis)** | Investigating a dataset with summaries and plots *before* modelling: finding its structure, problems and patterns. |
| **DataFrame** | pandas' 2-D table: rows with an index, and named columns that can each have a different type. |
| **Series** | One column of a DataFrame (a 1-D labelled array). |
| **dtype** | A column's data type in pandas: `int64`, `float64`, `object` (text), `bool`, `datetime64`, `category`. |
| **Univariate / bivariate / multivariate** | Analysing one variable / a pair / many at once. |
| **Cardinality** | The number of distinct values in a column. High cardinality means many categories (e.g. city). |
| **Target (label, y, dependent variable)** | The column you want to predict. |
| **Feature (X, predictor, independent variable, input)** | A column used to make the prediction. |
| **Class imbalance** | When one target class is much rarer than the others (fraud is 1%). |
| **Missing value (NaN)** | An empty cell. NaN = "Not a Number", pandas' missing-value marker. |
| **Imputation** | Filling in missing values with estimates (mean, median, mode, model-based). |
| **Encoding** | Converting categories to numbers so that models can use them. |
| **One-hot encoding / dummy variables** | One 0/1 column per category. |
| **Ordinal encoding** | Ordered integers that respect a natural order. |
| **Dummy-variable trap** | Perfect multicollinearity caused by keeping all $k$ one-hot columns alongside an intercept. |
| **Data leakage** | When information unavailable at prediction time (test data, or the future) sneaks into training, making scores unrealistically good. |
| **Pipeline** | A chain of preprocessing steps plus a model, fitted and applied as one object (this prevents leakage). |
| **ColumnTransformer** | Applies different preprocessing to different columns (scale the numbers, one-hot the categories). |
| **fit / transform / fit_transform** | *Learn* parameters from data / *apply* them / do both. |
| **Stratified split** | A train/test split that keeps the class proportions the same in both parts. |
:::

## 4.1 The five-minute audit (EDA Session 1)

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

## 4.2 Univariate analysis (Sessions 2 and 3)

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

## 4.3 Bivariate and multivariate analysis (Session 4)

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

## 4.4 Missing values (Session 7)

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

## 4.5 Encoding categorical variables (Session 5)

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

## 4.6 Scaling (Session 6) and transformations (Session 8)

These are covered in §2.8. **Which models need scaling?** The ones based on **distances or gradients**: KNN, SVM, K-means, PCA, linear and logistic regression (especially with regularisation), and neural networks. **Tree-based models** (decision trees, random forests, XGBoost) split on thresholds, so scaling makes no difference to them.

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

::: watch
**▶ Watch for Part 4 (pandas and EDA)**

1. **Keith Galli: "Complete Python Pandas Data Science Tutorial! (2024 Updated Edition)"**. Loading, filtering, groupby, merging, cleaning.
2. **Corey Schafer: "Python Pandas Tutorial"** series (DataFrames, indexes, filtering, updating, sorting, grouping, missing values, dates). One topic per video.
3. **Rob Mulla: "Exploratory Data Analysis with Pandas Python"**. A real EDA done live, start to finish.
4. **Data School (Kevin Markham)**: his scikit-learn videos on **ColumnTransformer, Pipeline and OneHotEncoder**. The exact pattern of §4.7.
5. **Krish Naik**: his EDA and feature-engineering playlists (missing values, encoding, outliers). The closest in style to your course.
:::
