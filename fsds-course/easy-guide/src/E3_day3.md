# Day 3: Cleaning, EDA, preparing data, charts, dashboards and reporting

Today's goal: take a raw dataset, find and fix its problems, discover what's in it, get it ready for a model without cheating, and present what you found.

## 3.1 The data audit: find every problem first

::: terms
**Key terms for §3.1**

| Term | Meaning |
|---|---|
| **EDA** | Exploratory Data Analysis: looking at data (numbers and charts) to understand it before modelling. |
| **Data audit** | A fixed checklist of checks you run on every new dataset. |
| **Data quality issue** | Anything wrong: missing values, duplicates, impossible values, wrong types, inconsistent labels. |
| **Cardinality** | The number of distinct values in a column. An ID column has one per row. |
| **Sanity check** | Asking "does this number make sense in the real world?" |
:::

::: idea
**In plain English.** Before analysing anything, interrogate the data like a detective. Every dataset has problems, and finding them early is the most valuable thing you'll do. A model trained on bad data gives confident wrong answers.
:::

**The ten-check audit (run it on every dataset).**

```python
import pandas as pd
df = pd.read_csv("Visadataset.csv")

df.shape                                   # 1. size: (25480, 12)
df.dtypes                                  # 2. are numbers stored as numbers?
df.isna().sum()                            # 3. missing values per column: all 0 here
df.duplicated().sum()                      # 4. duplicate rows: 0
df.nunique()                               # 5. cardinality: case_id has 25480 -> an ID, drop it
df.describe()                              # 6. min/max: impossible values?
for c in df.select_dtypes(exclude="number").columns:
    print(df[c].value_counts(), "\n")      # 7. category labels: typos, "N"/"No" mixes?
df["case_status"].value_counts(normalize=True)   # 8. target balance: 67% / 33%
(df["no_of_employees"] < 0).sum()          # 9. impossible values: 33 negative companies
df.groupby("unit_of_wage")["prevailing_wage"].median()   # 10. sanity-check units
```

**What the visa audit finds.**

1. **No missing values or duplicates.** Lucky: real data usually has both (§3.2 covers them).
2. **`case_id` is an ID**: unique for every row, so it carries no pattern. Drop it before modelling.
3. **33 negative employee counts.** A company can't have −26 employees. Probably a sign typo: take the absolute value (or treat them as missing).
4. **`yr_of_estab` runs from 1800 to 2016.** Plausible but extreme; turn it into **company age** ($2016 - $ year), which is easier to interpret.
5. **The wage units don't make sense.** This is the big one:

| unit_of_wage | count | median prevailing_wage | sanity check |
|---|---|---|---|
| Year | 22,962 | 76,175 | ✓ a plausible yearly salary |
| Week | 272 | 85,076 | ✗ £85k a *week* is absurd: looks yearly |
| Month | 89 | 81,826 | ✗ also looks yearly |
| Hour | 2,157 | 373 | ✗ \$373/hour × 2,080 hours = \$775k a year: implausible |

The obvious fix ("multiply hourly by 2,080, weekly by 52…") would **create** nonsense: weekly wages would become millions. The honest choice is to keep `prevailing_wage` as it is, keep `unit_of_wage` as a feature (the model can learn that "Hour" rows behave differently; indeed only 35% of them are certified versus 70% of "Year" rows), and **write the issue down** in your report as a data-quality risk.

**The lesson:** never apply a transformation because it "should" be right. Check what the numbers look like in each group first.

::: practice
**✎ Practice 3.1** (answers: A3.1)

1. Run the ten checks on the course's `bank.csv` or `telecom_churn_data.csv`. List every problem you find.
2. A column `age` has min −1 and max 999. What are these likely to be, and what would you do?
3. Why must you drop an ID column before training a model?
:::

## 3.2 Cleaning: missing values, duplicates, types and outliers

::: terms
**Key terms for §3.2**

| Term | Meaning |
|---|---|
| **Imputation** | Filling in missing values (with the median, the mode, a constant, or a model's prediction). |
| **Missing indicator** | A new 0/1 column marking which values were missing, so the model can learn whether "missing" itself means something. |
| **Quartiles (Q1, Q3)** | The values with 25% and 75% of the data below them. |
| **IQR** | Interquartile range, $Q3 - Q1$: the spread of the middle half. |
| **IQR rule** | Flag values below $Q1 - 1.5\,IQR$ or above $Q3 + 1.5\,IQR$ as possible outliers. |
| **Capping (winsorising)** | Replacing extreme values with a limit (e.g. the 1st and 99th percentiles). |
:::

::: idea
**In plain English.** Cleaning means making the data true and usable, not making it pretty. For each problem, ask *why* it happened before choosing a fix. And never delete outliers just because they're big: a £10m house is real; a person aged 999 is not.
:::

**Missing values: choose the fix by the situation.**

| Situation | Fix | pandas |
|---|---|---|
| A few rows (< ~5%) missing at random | Drop those rows | `df.dropna(subset=["col"])` |
| Numeric column | Fill with the **median** (robust to outliers) | `df["col"].fillna(df["col"].median())` |
| Categorical column | Fill with the mode, or a new category `"Unknown"` | `df["col"].fillna("Unknown")` |
| Missingness might mean something (no income reported) | Fill **and** add an indicator | `df["col_missing"] = df["col"].isna().astype(int)` |
| Most of the column is missing (> ~60%) | Consider dropping the column | `df.drop(columns="col")` |

In a real project, the median should be computed on the **training data only** and then applied to the test data (§3.4 explains why), which is what scikit-learn's `SimpleImputer` does inside a pipeline.

**Duplicates and types.**

```python
df = df.drop_duplicates()                                    # exact duplicate rows
df["price"] = pd.to_numeric(df["price"].str.replace(",", ""), errors="coerce")   # "1,200" -> 1200; junk -> NaN
df["date"] = pd.to_datetime(df["date"])                      # text -> real dates (.dt.month, .dt.dayofweek)
df["city"] = df["city"].str.strip().str.title()              # " london" and "LONDON" -> "London"
```

**Outliers: the IQR rule, worked by hand.** Data (sorted): 10, 12, 13, 14, 15, 16, 18, 45.

1. **Q1** (pandas/NumPy method): position $(n-1) \times 0.25 = 7 \times 0.25 = 1.75$ counting from 0, i.e. three-quarters of the way from the 2nd value (12) to the 3rd (13): $12 + 0.75 \times 1 = 12.75$.
2. **Q3:** position $7 \times 0.75 = 5.25$, a quarter of the way from 16 to 18: $16 + 0.25 \times 2 = 16.5$.
3. **IQR** $= 16.5 - 12.75 = 3.75$. Fences: $12.75 - 1.5 \times 3.75 = 7.125$ and $16.5 + 5.625 = 22.125$.
4. **45 > 22.125**, so 45 is flagged. Nothing is below 7.125.

(Textbooks sometimes use a different quartile method and get slightly different values. That's fine; just be consistent.)

**Then decide.** Is 45 an error (fix or drop), a genuine rare value (keep; perhaps log-transform or cap), or the thing you're looking for (fraud detection: the outliers *are* the answer)? On the visa data, 1,556 companies are above the employee-count upper fence (7,227): they're simply big firms, so we keep them. Tree models don't mind.

```python
q1, q3 = df["no_of_employees"].quantile([0.25, 0.75])
iqr = q3 - q1
outliers = df[(df["no_of_employees"] < q1 - 1.5*iqr) | (df["no_of_employees"] > q3 + 1.5*iqr)]
len(outliers)                                      # 1556
df["no_of_employees"] = df["no_of_employees"].abs()   # fix the 33 negative values
```

::: practice
**✎ Practice 3.2** (answers: A3.2)

1. Find Q1, Q3, the IQR and the fences for 2, 4, 5, 7, 8, 9, 30 (use the $(n-1)p$ positions). Is 30 an outlier?
2. An `income` column is 20% missing, mostly for unemployed people. What would you do, and why is "fill with the mean" a bad idea here?
3. Write pandas code to replace `"N/A"`, `"-"` and `""` with real missing values in every column. (Hint: `df.replace([...], np.nan)`.)
:::

## 3.3 Exploring: one column, then two, then the story

::: terms
**Key terms for §3.3**

| Term | Meaning |
|---|---|
| **Univariate** | One variable at a time: its distribution. |
| **Bivariate** | Two variables together: their relationship (usually a feature against the target). |
| **Crosstab** | A table counting combinations of two categorical columns. With `normalize="index"`, row percentages. |
| **Class imbalance** | When one target class is much rarer than the other (fraud: 0.1%). |
| **Insight** | A finding that matters for the decision, stated with a number. |
:::

::: idea
**In plain English.** First look at each column alone (what values, how spread, any skew?). Then look at each feature against the target (does it change the outcome?). Then write down three to five findings in plain sentences, each with a number. That's your EDA.
:::

**Which analysis for which pair of columns?**

| Columns | Numbers | Chart | Test (Day 2) |
|---|---|---|---|
| One numeric | mean, median, SD, skew | histogram, box plot | — |
| One categorical | counts and percentages | bar chart | — |
| Numeric vs numeric | correlation | scatter plot | correlation test |
| Categorical vs numeric | group means/medians | box plot by group | t-test / ANOVA |
| Categorical vs categorical | crosstab with row % | stacked/grouped bar | chi-square |

**The visa EDA in code.**

```python
import seaborn as sns, matplotlib.pyplot as plt

df["certified"] = (df["case_status"] == "Certified").astype(int)

# Univariate
df["prevailing_wage"].describe()
sns.histplot(df["prevailing_wage"], bins=50); plt.show()

# Bivariate: approval rate by each categorical feature
for col in ["education_of_employee", "has_job_experience", "continent",
            "region_of_employment", "unit_of_wage", "requires_job_training"]:
    print(df.groupby(col)["certified"].agg(["mean", "count"]).round(3), "\n")

pd.crosstab(df["education_of_employee"], df["case_status"], normalize="index")
sns.boxplot(data=df, x="case_status", y="prevailing_wage"); plt.show()
```

**What it shows (these are the visa findings you'll use in the Day 6 report).**

1. **Education is the strongest signal.** Approval rises from 34% (High School) to 62% (Bachelor's), 79% (Master's) and 87% (Doctorate).
2. **Experience helps:** 75% approved with job experience versus 56% without.
3. **"Hourly" wage applications do badly:** 35% approved versus 70% for yearly wages.
4. **Region and continent matter less:** Midwest 76% versus Northeast 63%; Europe 79% versus South America 58%.
5. **Company size barely differs:** median 2,147 employees for certified versus 2,033 for denied.
6. **The target is imbalanced but not extremely:** 67% certified. So accuracy must be compared with the 66.8% you'd get by always guessing "Certified".

::: practice
**✎ Practice 3.3** (answers: A3.3)

1. Produce the approval-rate table for `requires_job_training` and `full_time_position`. Are they strong signals?
2. Draw a box plot of `prevailing_wage` by `education_of_employee`. Describe it in one sentence.
3. Write the visa findings above as three sentences a manager would understand (no jargon).
:::

## 3.4 Preparing data for a model (without cheating)

::: terms
**Key terms for §3.4**

| Term | Meaning |
|---|---|
| **Encoding** | Turning text categories into numbers a model can use. |
| **One-hot encoding** | One 0/1 column per category ("is_Asia", "is_Europe"…). For categories with no order. |
| **Ordinal encoding** | Numbers that keep an order: High School = 0 … Doctorate = 3. |
| **Scaling** | Putting numeric columns on similar ranges. Needed for distance- and gradient-based models (KNN, SVM, logistic regression, neural nets), not for trees. |
| **Standardisation** | $z = (x - \text{mean})/\text{SD}$: mean 0, SD 1. `StandardScaler`. |
| **Min–max scaling** | $(x - \min)/(\max - \min)$: squeezes into $[0, 1]$. |
| **Train/test split** | Holding back part of the data (e.g. 20%) to test the model on rows it never saw. |
| **Data leakage** | Information from the test set (or the future) sneaking into training, making results look better than they'll be in real life. |
| **Pipeline** | A scikit-learn object chaining preprocessing and a model, so every step is learnt from training data only. |
| **Feature engineering** | Creating new, more useful columns from existing ones (company age from year founded). |
:::

::: idea
**In plain English.** Models only understand numbers, so text becomes numbers (encoding) and big-and-small columns become comparable (scaling). The golden rule: **split first, then learn every cleaning step from the training data only**. The test set is a sealed exam paper; if anything about it leaks into training, your score is fake.
:::

**Scaling, worked by hand.** $x$ = 10, 20, 30, 40, 100.

- Mean $= 200/5 = 40$. Deviations $-30, -20, -10, 0, 60$; squares sum to $900+400+100+0+3600 = 5000$; population SD $= \sqrt{5000/5} = 31.62$ (StandardScaler uses the population SD).
- **Standardised:** $-30/31.62 = -0.949$, then $-0.632, -0.316, 0, 1.897$.
- **Min–max:** $(x - 10)/90$ gives $0, 0.111, 0.222, 0.333, 1$. Notice how the outlier squashes the others into a small range; standardising is less affected, and `RobustScaler` (median and IQR) even less.

**Encoding.** `pd.get_dummies(df, columns=["continent"])` one-hot encodes in pandas, but inside a project use scikit-learn's `OneHotEncoder` in a pipeline: it remembers the categories it saw in training and handles new ones safely (`handle_unknown="ignore"`).

**Leakage: the three classic ways to cheat by accident.**

1. **Preprocessing before splitting.** Scaling or imputing with the mean of the *whole* dataset lets test-set information into training. Fix: split first; use a Pipeline.
2. **A feature that contains the answer.** In a churn dataset, a column "cancellation_reason" exists only for customers who left. It predicts churn perfectly in training and is useless in real life. Ask of every feature: *would I know this at the moment of prediction?*
3. **Time travel.** Predicting March sales with a model trained on April data. Fix: split by time for time-ordered data.

**The leak-free template (memorise this shape: it fits almost every tabular project).**

```python
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression

df["company_age"] = 2016 - df["yr_of_estab"]           # feature engineering (uses one row only: safe before splitting)
y = (df["case_status"] == "Denied").astype(int)         # 1 = the outcome we want to catch
X = df.drop(columns=["case_id", "case_status", "yr_of_estab"])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)  # split FIRST

num = X.select_dtypes("number").columns.tolist()
cat = [c for c in X.columns if c not in num]

preprocess = ColumnTransformer([
    ("num", Pipeline([("impute", SimpleImputer(strategy="median")),
                      ("scale", StandardScaler())]), num),
    ("cat", Pipeline([("impute", SimpleImputer(strategy="most_frequent")),
                      ("onehot", OneHotEncoder(handle_unknown="ignore"))]), cat),
])

model = Pipeline([("prep", preprocess), ("clf", LogisticRegression(max_iter=1000))])
model.fit(X_train, y_train)            # every step learns from the training rows only
model.score(X_test, y_test)            # accuracy on the sealed test set: about 0.73
```

**Line by line.**

- `stratify=y` keeps the 67/33 class split the same in both parts. `random_state=42` makes the split repeatable (any fixed number works).
- `select_dtypes("number")` finds the numeric columns; everything else is categorical.
- `ColumnTransformer` applies different steps to different columns: impute + scale the numbers, impute + one-hot the categories.
- `Pipeline([...])` chains steps. When you call `model.fit(X_train, …)`, the imputer learns medians, the scaler learns means and SDs, and the encoder learns categories, **all from the training rows**. When you call `model.score(X_test, …)` they are *applied* (not re-learnt) to the test rows. That's leakage prevention built in.

::: practice
**✎ Practice 3.4** (answers: A3.4)

1. Standardise 2, 4, 6, 8 by hand (population SD). Then min–max scale them.
2. For each feature, say whether it leaks when predicting loan default at application time: (a) applicant's income, (b) number of missed payments on *this* loan, (c) credit score at application, (d) "account closed by collections" flag.
3. Should `education_of_employee` be one-hot or ordinal encoded? Give a reason for each choice.
4. Run the template. Then replace `LogisticRegression` with `RandomForestClassifier(random_state=42)` (and remove the scaler, which trees don't need). Which scores better?
:::

## 3.5 Charts: choosing and drawing them

::: terms
**Key terms for §3.5**

| Term | Meaning |
|---|---|
| **matplotlib** | The basic Python plotting library: full control, more typing. |
| **seaborn** | Built on matplotlib: good-looking statistical charts in one line, works directly with DataFrames. |
| **Histogram** | Bars showing how many values fall in each range: the shape of one numeric column. |
| **Box plot** | Median, quartiles and outliers in one picture; great for comparing groups. |
| **Heatmap** | A grid of coloured squares, typically for a correlation matrix. |
| **Insight title** | A chart title that states the finding ("Approval rises with education"), not just the variables. |
:::

::: idea
**In plain English.** Pick the chart from the question: distribution → histogram; comparison → bar chart; relationship → scatter plot; trend over time → line chart; composition → stacked bar. Then give it a title that *says* what the reader should see.
:::

```python
import matplotlib.pyplot as plt
import seaborn as sns

fig, axes = plt.subplots(1, 3, figsize=(15, 4))

rate = df.groupby("education_of_employee")["certified"].mean().sort_values()
rate.plot(kind="barh", ax=axes[0], color="teal")
axes[0].set_title("Approval rises sharply with education")
axes[0].set_xlabel("Share certified")

sns.histplot(df["prevailing_wage"], bins=50, ax=axes[1])
axes[1].set_title("Wages are right-skewed (median 70k)")

sns.boxplot(data=df, x="has_job_experience", y="prevailing_wage", ax=axes[2])
axes[2].set_title("Wage distribution by experience")

plt.tight_layout()
plt.savefig("visa_eda.png", dpi=150)    # for your report
plt.show()

sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm", vmin=-1, vmax=1)
```

**Line by line.** `plt.subplots(1, 3)` makes one row of three charts; `ax=axes[0]` draws into the first. `kind="barh"` is a horizontal bar chart (easier to read long labels). `tight_layout()` stops labels overlapping; `savefig` saves the image. In the heatmap, `annot=True` writes the numbers in the squares and `vmin=-1, vmax=1` fixes the colour scale to the full range of r.

**Five rules that make charts honest and clear.** Bar charts start at zero. Sort bars by value, not alphabetically. Use one highlight colour, not a rainbow. Avoid pie charts with more than three or four slices. Label axes with units.

::: practice
**✎ Practice 3.5** (answers: A3.5)

1. Which chart for: (a) monthly revenue over two years, (b) wage distribution, (c) approval rate by continent, (d) wage vs company size?
2. Draw a bar chart of the approval rate by `continent`, sorted, with an insight title.
3. What's misleading about a bar chart whose y-axis starts at 60%?
:::

## 3.6 Dashboards with Power BI (and Tableau)

::: terms
**Key terms for §3.6**

| Term | Meaning |
|---|---|
| **Dashboard** | One screen of key numbers and charts that people check regularly. |
| **KPI** | Key performance indicator: the headline number (approval rate, monthly revenue). |
| **Power Query** | Power BI's cleaning tool (remove columns, change types, filter) before the data loads. |
| **Data model** | The tables and the relationships between them (like SQL foreign keys). |
| **Measure** | A calculation done on the fly for whatever is filtered: `Total Sales = SUM(Sales[Amount])`. |
| **Calculated column** | A new column computed row by row and stored. |
| **DAX** | Data Analysis Expressions: Power BI's formula language. |
| **Slicer** | A clickable filter on the dashboard. |
:::

::: idea
**In plain English.** A dashboard is a report that updates itself and lets people filter it. Power BI: load data, tidy it in Power Query, link tables, write a few measures, drag charts onto the canvas, add slicers. Tableau does the same with different names.
:::

**The Power BI workflow for the visa data (about 30 minutes).**

1. **Get data → Text/CSV →** `Visadataset.csv` → **Transform Data** (opens Power Query).
2. In Power Query: check each column's type (whole number, decimal, text); remove `case_id` if not needed; **Close & Apply**.
3. **New measure** (Modelling tab), one per line:

```
Applications = COUNTROWS(Visa)
Certified    = CALCULATE(COUNTROWS(Visa), Visa[case_status] = "Certified")
Approval %   = DIVIDE([Certified], [Applications])
Median Wage  = MEDIAN(Visa[prevailing_wage])
```

4. **Visuals:** three **Card** visuals (Applications, Approval %, Median Wage) along the top; a **clustered bar chart** of Approval % by education; a **map** or bar chart by region; a **100% stacked bar** of case_status by continent.
5. **Slicers** for `has_job_experience` and `unit_of_wage`. Click "Y" and every visual updates: that's the power of measures.
6. Format Approval % as a percentage; give each visual an insight title.

**Measure vs calculated column.** `Approval %` must be a measure: it's a ratio that must be recomputed for whatever is filtered. A *column* computes once per row (e.g. `Company Age = 2016 - Visa[yr_of_estab]`).

**`CALCULATE` in one sentence:** it computes an expression after changing the filters. `CALCULATE(COUNTROWS(Visa), Visa[case_status] = "Certified")` counts rows with the extra filter "Certified" on top of whatever the slicers already filter.

**Tableau equivalents:** *Data Source* (≈ Power Query), *dimensions* and *measures* (blue and green pills), calculated fields like `SUM(IF [case_status]="Certified" THEN 1 ELSE 0 END) / COUNT([case_id])`, and *dashboards* built from worksheets.

::: practice
**✎ Practice 3.6** (answers: A3.6)

1. Write a DAX measure for the denial rate.
2. Measure or calculated column: (a) wage band ("<50k", "50–100k", "100k+") for each application, (b) average wage of whatever is selected?
3. Build the dashboard above. Filter `education_of_employee` = High School: what's the approval %?
:::

## 3.7 Reporting: turning analysis into a decision

::: terms
**Key terms for §3.7**

| Term | Meaning |
|---|---|
| **Executive summary** | The first few lines of a report: the answer and the recommendation, for someone who reads nothing else. |
| **Audience** | Who reads it. Managers want decisions and money; technical readers want method and validity. |
| **Business metric** | A result in the stakeholder's terms (cases caught, money saved), not the model's (F1 = 0.57). |
| **Limitation** | Something that could make your conclusion wrong (data quality, bias, small sample). |
| **Recommendation** | What you suggest they *do*, based on the evidence. |
| **Pyramid principle** | Start with the answer, then the supporting points, then the detail. |
:::

::: idea
**In plain English.** Nobody reads a report from start to finish. Put the answer first, in plain words, with numbers. Then say how confident you are and why, what could be wrong, and what to do next. Translate every technical number into what it means for the reader.
:::

**The one-page report structure (use it for every project).**

1. **Headline / executive summary** (3–5 sentences): the question, the answer, the key numbers, the recommendation.
2. **Background:** why this matters and the decision it supports.
3. **Data:** source, size, period, and what you cleaned (and any data you didn't trust).
4. **Findings:** three to five points, each a sentence with a number and, if useful, a chart with an insight title.
5. **Model (if any):** what it does, how well (on held-out data), compared with a simple baseline, **in business terms**.
6. **Limitations and risks:** data quality, bias, what the model can't do.
7. **Recommendations and next steps.**

**Translating technical results.**

| Technical | For a manager |
|---|---|
| "Recall for Denied = 0.64 at threshold 0.35." | "Of every 100 applications that will be denied, the model flags about 64 in advance." |
| "Precision = 0.58." | "When the model raises a flag, it's right about 6 times in 10." |
| "AUC = 0.78." | "If you pick one denied and one approved application at random, the model ranks the denied one as riskier 78% of the time." |
| "RMSE = £18k." | "Predictions are typically off by about £18k." |
| "p = 0.003." | "This difference is very unlikely to be a fluke." |

**Writing good findings.** Bad: "Education is significant." Good: "Applicants with a Master's degree are approved 79% of the time, compared with 34% for those with only a high-school education." Every finding should say *what*, *how much*, and (if you can) *so what*.

**Presenting with slides.** One message per slide, written as the slide title. A chart rather than a table where possible. Ten slides for a 15-minute talk: title, summary, 3–5 findings, model results, limitations, recommendations, appendix (method details for questions).

**Automated EDA reports.** The free libraries `ydata-profiling` (`pip install ydata-profiling`; then `ProfileReport(df).to_file("report.html")`) and `sweetviz` produce a full EDA web page in one line. They're a good *first* look, but they don't replace your own findings and judgement.

::: practice
**✎ Practice 3.7** (answers: A3.7)

1. Rewrite as a manager-friendly sentence: "The random forest achieved 0.74 accuracy versus a 0.668 baseline."
2. Write a three-sentence executive summary of the visa EDA findings in §3.3 (no model yet).
3. List two limitations of the visa dataset that belong in any report.
:::

::: watch
**▶ Watch / read:** Kaggle Learn's free **Data Visualization** course (seaborn). Microsoft Learn's free "Get started with Power BI" path. *Storytelling with Data* by Cole Nussbaumer Knaflic (book) for reporting and chart design.
:::
