# Day 6: Doing a complete project, and a playbook for any project

Today's goal: do the visa project from start to finish in one notebook, write it up, and leave with a checklist you can apply to any dataset you're handed.

## 6.1 The playbook: twelve steps for any project

::: terms
**Key terms for §6.1**

| Term | Meaning |
|---|---|
| **Problem framing** | Turning a vague request into a precise data question with a target, a metric and a decision. |
| **Success metric** | How you'll know the project worked, in business terms and as a model metric. |
| **Baseline** | The result to beat (a simple rule or the dumbest model). |
| **Iteration** | Going round the loop again with what you learnt. |
:::

::: idea
**In plain English.** Every project, whatever the data, follows the same twelve steps. When you get stuck, find which step you're on and look at its question.
:::

| # | Step | The question to answer | Tools |
|---|---|---|---|
| 1 | **Frame** | What decision will this support? Is it describe, explain, predict or generate? What's the target? | Talk to the stakeholder |
| 2 | **Define success** | Which mistake is worse? Which metric? What would be "good enough"? | §4.5 |
| 3 | **Get the data** | Where is it? Do I need SQL? Is it allowed to be used? | SQL, `pd.read_csv` |
| 4 | **Audit** | What's wrong with it? (the ten checks) | §3.1 |
| 5 | **Clean** | Missing, duplicates, types, impossible values, outliers: fix or flag each, and record what you did | §3.2 |
| 6 | **Explore** | What does each feature say about the target? Three to five findings with numbers | §3.3, §2.4 |
| 7 | **Prepare** | Split first; encode, scale and engineer features inside a pipeline; check every feature for leakage | §3.4 |
| 8 | **Baseline** | What score does the dumbest approach get? | `DummyClassifier`, the mean |
| 9 | **Model** | Simple model first (linear/logistic), then trees, forests and boosting; compare with cross-validation | §4.2–4.7 |
| 10 | **Evaluate** | On the untouched test set, with the right metric; choose the threshold; inspect the errors | §4.5 |
| 11 | **Explain** | Which features matter? Does it make sense? Any bias? | Feature importance |
| 12 | **Deliver** | Report, dashboard or app, plus limitations and next steps | §3.7, §5.7 |

**Recognising the problem type from the request.**

| You're asked… | It's… | Go to |
|---|---|---|
| "What were sales by region last quarter?" | Describe: SQL/pandas + a dashboard | §2.7, §3.6 |
| "Did the new website design increase sign-ups?" | Explain: an A/B test | §2.4 |
| "Predict next month's demand." | Regression (and time series: split by date) | §4.2 |
| "Which customers will cancel?" | Classification, probably imbalanced (recall matters) | §4.4–4.6 |
| "Group our customers." | Clustering | §4.8 |
| "Classify support tickets" / "summarise reviews" | NLP: an LLM with a good prompt, or embeddings + a classifier | §5.3–5.4 |
| "Answer questions from our documents." | RAG | §5.5 |

::: practice
**✎ Practice 6.1** (answers: A6.1)

1. Frame this request as a data question (target, type, metric): "We lose too many gym members. Can data help?"
2. Which steps of the playbook would you skip for "make a monthly sales dashboard"? Which would you add?
3. A colleague's churn model has 98% accuracy. What three questions do you ask before believing it?
:::

## 6.2 The visa project, start to finish

::: terms
**Key terms for §6.2**

| Term | Meaning |
|---|---|
| **Positive class** | The class you call "1": here **Denied**, because that's what the consultancy wants to catch. |
| **Threshold tuning** | Choosing the probability cut-off that gives the best balance of recall and precision for the business. |
| **Hold-out test set** | The 20% of data set aside at the start and used once at the end. |
:::

::: idea
**In plain English.** This is the whole course in one notebook. Read the code, then type it into a fresh Colab notebook with `Visadataset.csv` uploaded, and run it cell by cell. Every number in the commentary is what you should see.
:::

**Step 1–2: frame and define success.** *Decision:* the consultancy wants to identify applications at risk of denial, so it can advise those clients early. *Target:* `case_status`, with **Denied = 1**. *Type:* binary classification. *Metric:* **recall for Denied** (missing an at-risk client is the costly mistake), while keeping precision reasonable so advisers aren't swamped; **AUC** to compare models.

**Steps 3–5: load, audit, clean** (findings from §3.1):

```python
import pandas as pd, numpy as np, warnings
warnings.filterwarnings("ignore")

df = pd.read_csv("Visadataset.csv")
print(df.shape, df.isna().sum().sum(), df.duplicated().sum())    # (25480, 12) 0 0

df["no_of_employees"] = df["no_of_employees"].abs()   # 33 negative values: sign typos
df["company_age"] = 2016 - df["yr_of_estab"]          # easier to interpret than a year
# prevailing_wage is kept as it is: its units are unreliable (§3.1), so unit_of_wage stays as a feature
```

**Step 6: explore** (the findings from §3.3): approval falls from 87% (Doctorate) to 34% (High School); 75% with experience versus 56% without; 35% for "hourly" wages versus 70% for yearly; region and continent matter less; 67% of all applications are certified.

**Step 7: prepare, split first.**

```python
from sklearn.model_selection import train_test_split
y = (df["case_status"] == "Denied").astype(int)               # 1 = Denied: the class to catch
X = df.drop(columns=["case_id", "case_status", "yr_of_estab"])
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)        # 20,384 train / 5,096 test

num = X.select_dtypes("number").columns.tolist()   # no_of_employees, prevailing_wage, company_age
cat = [c for c in X.columns if c not in num]       # the 7 text columns

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
prep_linear = ColumnTransformer([("num", StandardScaler(), num),
                                 ("cat", OneHotEncoder(handle_unknown="ignore"), cat)])
prep_trees  = ColumnTransformer([("num", "passthrough", num),          # trees don't need scaling
                                 ("cat", OneHotEncoder(handle_unknown="ignore"), cat)])
```

**Steps 8–9: baseline, then models compared by cross-validation.**

```python
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.model_selection import cross_val_score

models = {
    "baseline": Pipeline([("prep", prep_trees), ("clf", DummyClassifier())]),
    "logistic": Pipeline([("prep", prep_linear), ("clf", LogisticRegression(max_iter=1000))]),
    "forest":   Pipeline([("prep", prep_trees), ("clf", RandomForestClassifier(
                    n_estimators=300, min_samples_leaf=5, random_state=42, n_jobs=-1))]),
    "boosting": Pipeline([("prep", prep_trees), ("clf", HistGradientBoostingClassifier(random_state=42))]),
}
for name, m in models.items():
    auc = cross_val_score(m, X_train, y_train, cv=5, scoring="roc_auc")
    print(f"{name:9s} CV AUC = {auc.mean():.3f}")
```

Expect roughly: baseline 0.50, logistic 0.77, forest 0.78, boosting 0.78. The tree ensembles win, by a little.

**Tune the best family** (as in §4.7): `GridSearchCV` over `learning_rate` [0.05, 0.1] and `max_depth` [3, 6] picks **learning_rate 0.05, max_depth 6**, with CV AUC **0.783**.

**Step 10: evaluate once on the test set, and choose the threshold.**

```python
from sklearn.metrics import roc_auc_score, confusion_matrix, recall_score, precision_score
best = grid.best_estimator_
proba = best.predict_proba(X_test)[:, 1]
print("Test AUC:", round(roc_auc_score(y_test, proba), 3))        # 0.779

for t in [0.5, 0.35, 0.3]:
    pred = (proba >= t).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_test, pred).ravel()
    print(t, "recall", round(recall_score(y_test, pred), 3),
             "precision", round(precision_score(y_test, pred), 3),
             "flagged", tp + fp)
```

| Threshold | Denials caught (recall) | Flags that are right (precision) | Applications flagged | Accuracy |
|---|---|---|---|---|
| 0.50 | 851 of 1,692 (50%) | 65% | 1,317 | 74.4% |
| **0.35** | **1,082 of 1,692 (64%)** | **58%** | **1,870** | 72.6% |
| 0.30 | 1,242 of 1,692 (73%) | 53% | 2,364 | 69.2% |

**The choice is a business decision.** At 0.35 the model catches nearly two-thirds of the future denials while more than half of its flags are correct. Accuracy falls slightly, which doesn't matter: accuracy isn't the goal. If advisers have time to review more cases, 0.30 catches 73%.

**Step 11: explain.** The top features (from the random forest) are prevailing wage, "education = High School", company size, company age and "education = Master's". That matches the EDA, which is reassuring: the model has learnt sensible patterns, not quirks.

**Inspect the errors.** Look at the denied applications the model missed (`X_test[(y_test == 1) & (pred == 0)]`). If they share something (for example, they're mostly Master's applicants), that suggests a feature you don't have, and it belongs in "next steps".

::: practice
**✎ Practice 6.2** (answers: A6.2)

1. Run the whole notebook. Do your numbers match? (Small differences can come from library versions.)
2. Add `requires_job_training` × `has_job_experience` as a combined feature. Does CV AUC change?
3. At threshold 0.35, how many denied applications are *missed*? How many approved ones are wrongly flagged? (Use the table.)
4. Repeat steps 3–10 for the course's `Churn_data_cleaned_Classification.csv` (target: churn).
:::

## 6.3 Writing it up

::: terms
**Key terms for §6.3**

| Term | Meaning |
|---|---|
| **Executive summary** | The first paragraph: question, answer, key numbers, recommendation (§3.7). |
| **Limitations** | What could make the conclusions wrong. |
| **Next steps** | What you'd do with more time or data. |
:::

::: idea
**In plain English.** Here is a complete one-page report for the visa project. Use it as a template: copy the headings and replace the content.
:::

> **Visa application risk: summary report**
>
> **Summary.** Using 25,480 past applications, we built a model that identifies applications at high risk of denial. At our recommended setting it flags about 1 in 3 applications and catches **64% of those that are eventually denied**; 58% of the flagged applications are in fact denied (versus 33% overall). Education, job experience and the stated wage basis are the strongest signals. **We recommend** reviewing every flagged application before submission, prioritising applicants without a degree or without job experience.
>
> **Data.** 25,480 applications, 12 fields, no missing values or duplicates. We corrected 33 negative employee counts and converted founding year into company age. *Caution:* the wage-unit field is unreliable (most "weekly" and "monthly" wages are clearly annual figures), so wages were not converted between units.
>
> **Findings.**
>
> 1. Approval rises with education: 34% (high school), 62% (bachelor's), 79% (master's), 87% (doctorate).
> 2. Applicants with job experience are approved 75% of the time, versus 56% without.
> 3. Applications quoting an hourly wage are approved only 35% of the time, versus 70% for annual wages.
> 4. Region and continent of origin make smaller differences (58%–79%).
>
> **Model.** A gradient-boosted tree model, tested on 5,096 applications it never saw: AUC 0.78 (a random guess gives 0.50). Always predicting "approved" would be right 67% of the time but would catch *no* at-risk cases.
>
> **Limitations.** The data appear to be historical (company ages run to 2016), and policy may have changed since. The model can only use these 10 fields; it knows nothing about the job itself or the applicant's documents. Continent of origin is used as a feature, so the model's use must be checked for fairness before it influences any real decision.
>
> **Next steps.** Obtain recent data and retrain; add job-type information; review the missed denials with an expert; re-check performance every quarter.

::: practice
**✎ Practice 6.3** (answers: A6.3)

1. Rewrite the summary for a technical audience in three sentences (mention the method and the validation).
2. Turn the report into a 6-slide outline: give each slide's title as a full-sentence message.
3. Why is the fairness point in the limitations important here?
:::

## 6.4 Self-test: can you do any project now?

::: terms
**Key terms for §6.4**

| Term | Meaning |
|---|---|
| **Feynman test** | If you can explain an idea simply to someone else, you understand it. |
:::

::: idea
**In plain English.** Answer these without looking anything up. Any you can't answer show you which section to reread.
:::

::: practice
**✎ Practice 6.4: twenty questions** (answers: A6.4)

1. What are the six CRISP-DM steps?
2. When do you report the median instead of the mean?
3. What does a p-value of 0.03 mean?
4. Write SQL for the total amount per customer name, including customers with no orders.
5. What's the difference between WHERE and HAVING?
6. Name three checks from the data audit.
7. Why split before scaling?
8. One-hot or ordinal for "colour"? For "small/medium/large"?
9. Which chart for a trend over time? For comparing groups?
10. What's a DAX measure, and why is "Approval %" one?
11. Regression or classification: predicting a credit score from 300 to 850?
12. What do R² = 0.6 and RMSE = 5 mean?
13. Training accuracy 99%, test 75%: what's happening?
14. Precision vs recall: which matters more for fraud detection?
15. Why does a random forest beat a single tree?
16. What does cross-validation give you that one train/test split doesn't?
17. What is an embedding?
18. What are the steps of RAG?
19. How do you keep an API key out of your code?
20. Why save the whole pipeline when deploying?
:::

## 6.5 Where to go next, and the sources used

**After this week, in order:**

1. Do two more complete projects with the course datasets (`telecom_churn_data.csv` for classification, `california_housing.csv` for regression, `HRanalytics.xlsx` for EDA and a dashboard), each with a one-page report.
2. Kaggle: enter a "Getting Started" competition (Titanic, House Prices) and read the top public notebooks.
3. Put your best project on GitHub with a clear README and a Streamlit demo.

**Sources used in this guide** (all free unless marked):

| Topic | Source |
|---|---|
| Project lifecycle | CRISP-DM (Cross-Industry Standard Process for Data Mining, 1999): IBM's CRISP-DM documentation |
| Python and pandas | Kaggle Learn: *Python*, *Pandas* (kaggle.com/learn); pandas documentation, "10 minutes to pandas" |
| Statistics | StatQuest with Josh Starmer (YouTube); OpenIntro Statistics (openintro.org, free textbook) |
| SQL | SQLBolt (sqlbolt.com); DB Browser for SQLite (sqlitebrowser.org/dl); Microsoft SQL Server and SSMS download pages; the course's `SQL_Server_Installation.docx` and `Sqlite_Session.ipynb` |
| Machine learning | Google Machine Learning Crash Course (developers.google.com/machine-learning/crash-course); scikit-learn User Guide and "Common pitfalls and recommended practices" (scikit-learn.org); Kaggle Learn *Intro* and *Intermediate Machine Learning* |
| Visualisation and reporting | Kaggle Learn *Data Visualization*; Microsoft Learn Power BI paths; *Storytelling with Data*, C. Nussbaumer Knaflic (book, paid) |
| Deep learning and LLMs | 3Blue1Brown, "Neural networks" (YouTube); J. Alammar, *The Illustrated Transformer* (jalammar.github.io); Vaswani et al. (2017), *Attention Is All You Need* (in the course folder); Hugging Face LLM Course (huggingface.co/learn) |
| RAG and LangChain | LangChain documentation, "Build a RAG app" and "Retrieval" (docs.langchain.com); the course's `GenAI-LangChain-RAG` notebooks |
| Deployment | Streamlit, FastAPI and Docker official "Get started" guides; the course's `Flask`, `Streamlit`, `DOCKER Setup` and `GitHub` folders |
| Datasets | The course's `DATA FILES` folder (visa, California housing, churn, budget speech) |
