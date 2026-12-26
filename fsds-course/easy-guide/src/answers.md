---
title: "Data Science & Gen AI, Made Simple: Practice Answers"
subtitle: "Answers to every ✎ Practice box. Try each box yourself first, then mark it here."
author: "Answer **A3.2** goes with Practice 3.2"
date: "26 to 31 December 2026"
---

# Day 1 answers

## A1.1

1. **Target:** length of stay in days. **Features:** age, diagnosis, admission type (emergency or planned), number of previous admissions, test results on arrival. **Type:** predict a number, so regression.
2. Ask the manager what decision the model will support → remove duplicate rows → train a random forest → check accuracy on the test set → build a dashboard.
3. It's the **baseline**. Always predicting "Certified" is already 66.8% accurate, so a model with 70% accuracy is only slightly better than doing nothing. It also shows that this baseline catches **no** denials, which is why accuracy alone is the wrong measure.

## A1.2

1. `2`.
2. (a) `matplotlib` or `seaborn`; (b) `scipy.stats`; (c) `sklearn` (`DecisionTreeClassifier`); (d) `pandas` (`pd.read_excel`, which uses the `openpyxl` package behind the scenes).
3. `SELECT TOP 3 * FROM orders;`

## A1.3

1. `20 30 [20, 30]`. Slices `x[1:3]` include the start position and stop *before* the end position.
2. ```python
   def grade(score):
       if score >= 40:
           return "Pass"
       return "Fail"
   grade(39), grade(40)    # ('Fail', 'Pass')
   ```
3. ```python
   for unit, factor in per_year.items():
       print(unit, 20.00 * factor)    # Hour 41600.0, Week 1040.0, Month 240.0, Year 20.0
   ```
4. It's missing the colon, and the action must be indented on its own line:
   ```python
   if wage > 100:
       print("yearly")
   ```

## A1.4

1. `8`; `1` (positions start at 0); `[8 6 2]`; `3` (3, 8 and 6 are greater than 2).
2. `[41600, 62400, 50000]`: hourly wages are multiplied by 2,080, and the yearly one is left as it is. `np.where(condition, if_true, if_false)` is a vectorised if/else.
3. `[3., 4.]`: the mean of each column, (1+3+5)/3 and (2+4+6)/3.

## A1.5

1. `(df["unit_of_wage"] == "Hour").sum()` gives **2,157**. Then `df[df["unit_of_wage"] == "Hour"]["case_status"].eq("Certified").mean()` gives **0.346, i.e. 34.6%** certified (versus 66.8% overall).
2. Y: **74.5%**, N: **56.1%**. Experience is linked to a much higher approval rate. (Day 2 shows that the gap is far too large to be chance.)
3. **33.** A negative number of employees is impossible, so these rows contain errors that would mislead any average or model. §3.1 fixes them.
4. **Asia**, with 16,861 applications (66% of the total), then Europe (3,732) and North America (3,292).

# Day 2 answers

## A2.1

1. Mean $= 40/5 = 8$. Median $= 7$. Mode $= 7$. Range $= 13 - 3 = 10$. Deviations $-5, -1, -1, 2, 5$; squares $25, 1, 1, 4, 25$, which sum to $56$. Sample variance $= 56/4 = 14$, so $s = \sqrt{14} = 3.742$.
2. With 100 added: mean $= 140/6 = 23.33$ (from 8), median $= (7 + 10)/2 = 8.5$ (from 7). The mean triples; the median barely moves.
3. The **median** (25k). The mean is 218.8k, which describes nobody: one huge salary drags it up.

## A2.2

1. 190 cm is $z = (190 - 170)/10 = 2$, so about **2.5%** are taller (2.3% exactly). 160–180 cm is within 1 SD, so about **68%**.
2. $z = (9 - 5)/2 = 2$.
3. Right-skewed: **house prices** and **follower counts** (a few enormous values). Shoe sizes are roughly symmetric. Marks on an easy test are **left-skewed** (most people score high; a tail of low scores).

## A2.3

1. $SE = 5/\sqrt{100} = 0.5$. 95% CI $= 30 \pm 1.96 \times 0.5 = 30 \pm 0.98 = (29.02,\ 30.98)$ minutes.
2. Four times as many: **400** deliveries.
3. $SE = \sqrt{0.52 \times 0.48/400} = 0.025$. CI $= 0.52 \pm 1.96 \times 0.025 = (0.471,\ 0.569)$. The interval includes 0.5, so you **can't** confidently claim a majority.

## A2.4

1. $SE = 1.5/\sqrt{25} = 0.3$; $t = (4.6 - 4)/0.3 = 2.0$. Since $2.0 < 2.064$, **don't reject** $H_0$ at the 5% level (p ≈ 0.057). There's weak evidence that waits are longer, but it isn't conclusive.
2. (a) Two-sample t-test (Welch: `equal_var=False`). (b) Chi-square test of independence. (c) Paired t-test.
3. $\chi^2 = 940$, p ≈ $2 \times 10^{-206}$, which is essentially zero. Approval and experience are definitely related (74.5% versus 56.1%). With 25,480 rows, even small gaps give tiny p-values; here the gap is also large, so it is significant *and* important.

## A2.5

1. Means $\bar x = 2$, $\bar y = 4$. Deviations $(-1, 0, 1)$ and $(2, 0, -2)$. Products sum to $-2 + 0 - 2 = -4$; $\sum dx^2 = 2$; $\sum dy^2 = 8$. $r = -4/\sqrt{16} = -1$: a perfect downward line.
2. **National wealth.** Rich countries can afford both more chocolate and more research funding.
3. All three correlations are tiny (|r| < 0.02). No straight-line relationships between these numeric columns.

## A2.6

1. 7 rows.
2. The primary key is `order_id`. The foreign key is `customer_id`, which points to `customers.customer_id`.
3. It would repeat the same facts many times (Asha's city on all 3 of her orders), waste space, and risk contradictions: if Asha moves, you'd have to update every one of her orders, and missing one leaves the data inconsistent.

## A2.7

1. `SELECT name FROM customers WHERE city = 'London';` gives Asha and Chloe.
2. `SELECT COUNT(*) FROM orders WHERE order_date >= '2026-02-01' AND order_date < '2026-03-01';` gives **2** (orders 103 and 104). Dates stored as `YYYY-MM-DD` text compare correctly as text.
3. ```sql
   SELECT c.name, MAX(o.amount) AS biggest
   FROM customers c JOIN orders o ON c.customer_id = o.customer_id
   GROUP BY c.name ORDER BY biggest DESC;
   ```
   Chloe 300, Asha 200, Ben 150.
4. ```sql
   SELECT c.name FROM customers c
   LEFT JOIN orders o ON c.customer_id = o.customer_id
   WHERE o.order_id IS NULL;
   ```
   Dev. (You must write `IS NULL`; `= NULL` never matches anything.)
5. ```sql
   SELECT customer_id, order_id, amount,
          LAG(amount) OVER (PARTITION BY customer_id ORDER BY order_date) AS prev_amount
   FROM orders ORDER BY customer_id, order_date;
   ```
   Asha: NULL, 120, 200. Ben: NULL, 80. Chloe: NULL, 50.
6. ```sql
   SELECT month, revenue, ROUND(100.0 * revenue / SUM(revenue) OVER (), 1) AS pct
   FROM (SELECT substr(order_date, 1, 7) AS month, SUM(amount) AS revenue
         FROM orders GROUP BY month);
   ```
   2026-01: 200 (20.2%), 2026-02: 250 (25.3%), 2026-03: 540 (54.5%). `100.0` (not `100`) forces decimal division.

# Day 3 answers

## A3.1

1. **`bank.csv`**:
   - **The separator is a semicolon**, so `pd.read_csv` gives one giant column (shape (4521, 1)). Use `pd.read_csv("bank.csv", sep=";")` to get (4521, 17).
   - No NaNs and no duplicates, but **"unknown" is hidden missing data**: `contact` (1,324), `education` (187), `job` (38), and `poutcome` (3,705, i.e. 82%).
   - `pdays = -1` is a **code** for "never contacted before" (82% of rows), not a number of days. Make a separate yes/no feature.
   - Negative `balance` (down to −3,313) is genuine: overdrafts.
   - **Imbalanced target:** only 11.5% "yes".
   - **`duration` leaks**: a call's length is known only after the call, when the outcome is already known. Drop it for a predictive model.
2. They're codes for "missing" or data-entry errors. Replace them with NaN, then impute (or drop those rows if there are few), and ask the data owner what they mean.
3. An ID is unique to each row, so it has no pattern that applies to new rows. A model can still use it to memorise the training rows (overfitting), and if IDs were assigned in time order it can leak time information.

## A3.2

1. Sorted, $n = 7$. Q1 is at position $6 \times 0.25 = 1.5$: halfway between 4 and 5, so **4.5**. Q3 is at position $4.5$: halfway between 8 and 9, so **8.5**. IQR $= 4$. Fences: $4.5 - 6 = -1.5$ and $8.5 + 6 = 14.5$. **30 > 14.5, so 30 is an outlier.**
2. The values are missing *for a reason* (unemployment), not at random. Filling with the mean would give unemployed people an average salary, which is false and hides a real pattern. Better: add an `income_missing` indicator (or an employment-status feature) and fill with 0 or a sensible value, so the model can learn that "missing" means something.
3. `df = df.replace(["N/A", "-", ""], np.nan)` (after `import numpy as np`). Then `df.isna().sum()` to check.

## A3.3

1. `requires_job_training`: N 66.6%, Y 67.9%. `full_time_position`: N 68.5%, Y 66.6%. Both differences are tiny: **weak signals**.
2. The medians are similar across education levels (about 58k–75k), and doctorates actually have the *lowest* median (57.5k). Wage does not rise with education in this dataset: another reason to be cautious about the wage column.
3. For example: "Education matters most: about 9 in 10 applicants with a doctorate are approved, but only about 1 in 3 with a high-school education. Having job experience raises the approval rate from 56% to 75%. Applications that state an hourly wage are approved only about a third of the time."

## A3.4

1. Mean 5; deviations $-3, -1, 1, 3$; squares sum to 20; population SD $= \sqrt{5} = 2.236$. Standardised: **−1.342, −0.447, 0.447, 1.342**. Min–max: **0, 0.333, 0.667, 1**.
2. (a) No leak: known at application. (b) **Leaks**: missed payments happen after the loan is granted. (c) No leak. (d) **Leaks**: it's practically the outcome itself.
3. **Ordinal:** education has a natural order, it gives one column instead of four, and trees handle it well. **One-hot:** it doesn't assume the steps are equal (High School → Bachelor's may not be the same "distance" as Master's → Doctorate), which matters for linear models. Both are defensible; say which you chose and why.
4. Logistic regression: **0.733**. A default random forest (with the same imputers, without the scaler): **0.722**. The default forest overfits slightly; with `min_samples_leaf=5` it reaches about 0.74 (§4.5). The lesson: try both, and tune.

## A3.5

1. (a) Line chart. (b) Histogram (or box plot). (c) Bar chart, sorted. (d) Scatter plot (log scales help with the skew).
2. ```python
   rate = df.groupby("continent")["certified"].mean().sort_values()
   ax = rate.plot(kind="barh", color="teal")
   ax.set_title("Europe has the highest approval rate (79%), South America the lowest (58%)")
   ax.set_xlabel("Share certified")
   ```
3. Starting the axis at 60% makes a 62% versus 79% gap look several times bigger than it is. Bar lengths must be proportional to the values, so bars start at zero.

## A3.6

1. `Denial % = DIVIDE(CALCULATE(COUNTROWS(Visa), Visa[case_status] = "Denied"), [Applications])`, or simply `1 - [Approval %]`.
2. (a) **Calculated column**: a fixed label for each row. (b) **Measure**: it must recompute for whatever is selected.
3. **34.0%** (1,164 of 3,420 high-school applications).

## A3.7

1. "The model correctly predicts the outcome for about 74 in every 100 applications. Simply assuming every application is approved would be right for about 67 in 100, so the model adds a real but modest improvement, and it's what it does with the *denied* cases that matters most."
2. For example: "We analysed 25,480 visa applications to understand what drives approval. Education is the strongest factor: approval rises from 34% for high-school applicants to 87% for doctorates, and applicants with job experience are approved 75% of the time versus 56% without. We recommend focusing advice on applicants with lower qualifications or no experience, and on those quoting hourly wages, who are approved only 35% of the time."
3. Any two of: the wage-unit field is unreliable; the data seem to be historical (up to 2016), so policy may have changed; important information is missing (job type, the applicant's documents); continent of origin raises fairness concerns.

# Day 4 answers

## A4.1

1. (a) Regression. (b) Classification. (c) Clustering. (d) Classification (yes/no). (e) Regression.
2. Regression: predict the **mean (or median) price** of the training data for every house. Classifier: always predict **"legitimate"**, which is 90% accurate and catches no fraud.
3. A model can memorise the training data (a deep tree scores 100% on it). Only data it hasn't seen shows whether it learnt a pattern that **generalises**.

## A4.2

1. $\bar x = 2.5$, $\bar y = 5.5$. Deviations $(-1.5, -0.5, 0.5, 1.5)$ and $(-2.5, -0.5, 0.5, 2.5)$. Products sum to $3.75 + 0.25 + 0.25 + 3.75 = 8$; $\sum dx^2 = 5$. Slope $= 8/5 = 1.6$; intercept $= 5.5 - 1.6 \times 2.5 = 1.5$. **$\hat y = 1.5 + 1.6x$**; at $x = 5$, $\hat y = 9.5$.
2. Predictions 3.1, 4.7, 6.3, 7.9; residuals $-0.1, 0.3, -0.3, 0.1$. **MAE** $= 0.8/4 = 0.2$. $\text{SS}_{res} = 0.01 + 0.09 + 0.09 + 0.01 = 0.2$, so **RMSE** $= \sqrt{0.2/4} = 0.224$. $\text{SS}_{tot} = 6.25 + 0.25 + 0.25 + 6.25 = 13$, so **R²** $= 1 - 0.2/13 = 0.985$.
3. "Our price predictions are typically off by about £30k. The model accounts for 85% of the differences in price between houses; the other 15% depends on things it doesn't know."

## A4.3

1. **Overfitting.** Fixes: a simpler model or regularisation (limit `max_depth`, raise `min_samples_leaf`, Ridge/Lasso), more data, fewer or better features, an ensemble such as a random forest.
2. **Underfitting**: it's barely better than the baseline. Try a more flexible model (trees, boosting), better features (feature engineering), or check that the features actually contain information about the target.
3. The test set has then been used to *choose* the model, so it's no longer unseen. With 50 tries, one will look good partly by luck, and its test score will overstate real performance. Choose with cross-validation on the training data; use the test set once.

## A4.4

1. 6 hours: $z = 0$, so $p = 0.5$. 10 hours: $z = 2$, so $p = 1/(1 + e^{-2}) = 0.881$.
2. $e^{1.2} = 3.32$: the word multiplies the odds of spam by about 3.3.
3. Missing fraud is very costly, and checking a flagged transaction is cheap. A low threshold flags more transactions, which raises **recall** at the cost of more false alarms.

## A4.5

1. Accuracy $= (8 + 9898)/10000 = 0.991$. Precision $= 8/(8 + 92) = 0.08$. Recall $= 8/10 = 0.80$. F1 $= 2 \times 0.08 \times 0.8/(0.08 + 0.8) = 0.145$. It catches 80% of fraud, but 92 of every 100 alerts are false alarms. Whether that's acceptable depends on the cost of checking an alert compared with the cost of a missed fraud. Note that "always legitimate" would score 99.9% accuracy: accuracy is meaningless here.
2. **Precision 0.5 / recall 0.95.** Missing a cancer (a false negative) is far worse than a false alarm, which a follow-up test can clear.
3. "Pick one application that was denied and one that was approved: 77% of the time the model gives the denied one the higher risk score."

## A4.6

1. Before: $1 - (0.5^2 + 0.5^2) = 0.5$. Each child: $1 - (0.75^2 + 0.25^2) = 1 - 0.625 = 0.375$. Weighted after: $\frac48 (0.375) + \frac48 (0.375) = 0.375$. **Drop = 0.125.**
2. Each tree sees a different random sample of rows and features, so each makes *different* mistakes. Averaging (voting) cancels much of the individual trees' noise while keeping the shared signal.
3. Prevailing wage (0.157), education = High School (0.151), number of employees (0.122), company age (0.105), education = Master's (0.061).

## A4.7

1. $3 \times 4 \times 2 = 24$ combinations × 5 folds = **120** fits (plus one final refit of the best).
2. Recall measures the share of at-risk applications caught, which is the business goal. But a model that flags *every* application has recall 1.0 and is useless. Keep an eye on precision too, or optimise F1/AUC and then set the threshold.
3. The best settings are learning_rate 0.05 and max_depth 6 (CV AUC 0.783); test AUC **0.779**. Close to the CV score, which is a good sign that the model is not overfitted to the validation folds.

## A4.8

1. Assign: 2 → centre 2; 4, 6, 20, 22, 24 → centre 4. Update: 2 and $76/5 = 15.2$. Assign: 4 and 6 are now nearer to 2, so the clusters are {2, 4, 6} and {20, 22, 24}. Update: 4 and 22. Assign again: no change, so stop.
2. k-means uses distances, so the column with the biggest numbers dominates. With income (in pounds, tens of thousands) and age (tens), "nearest" would mean "nearest income", and age would be ignored.
3. **Two** components: together they keep 90% of the variance. The third adds only 6%.

# Day 5 answers

## A5.1

1. Hidden $z = 0.5 \times 1 - 1 \times 3 + 0.5 = -2$; ReLU gives **0** (it blocks negative values). Output $z = 2 \times 0 - 0.5 = -0.5$, so sigmoid gives **0.378**.
2. Learning rate 0.5: $w = 0 - 0.5 \times (-6) = 3$ in one step, then the gradient is 0 and it stays at 3 (lucky: exactly the right step size for this function). Learning rate 1.0: $w \to 6 \to 0 \to 6 \to \dots$: it bounces for ever and never converges. Too large a learning rate is unstable.
3. $100 \times 64 + 64 = 6{,}464$.

## A5.2

1. $e^3 = 20.09$, $e^1 = 2.72$, $e^1 = 2.72$; total $25.52$; probabilities **0.787, 0.107, 0.107**. With temperature 0.5 the logits become 6, 2, 2: $403.4$, $7.39$, $7.39$; probabilities **0.965, 0.018, 0.018**.
2. The model writes text that *looks like* what usually follows: references have a typical pattern (author, year, title, journal), so it produces a plausible-looking one, token by token. Nothing checks that the reference exists.
3. **RAG.** The policy is private and changes over time; RAG gives the model the current text and lets it cite it. Fine-tuning would be expensive, would go out of date, and still wouldn't reliably give exact facts.

## A5.3

1. $(1,0,1) \cdot (0,1,1) = 1$; both lengths are $\sqrt2$; cosine $= 1/2 = 0.5$: somewhat similar. $(1,1) \cdot (-1,-1) = -2$; lengths $\sqrt2$ each; cosine $= -1$: opposite directions.
2. Sentences with the same meaning should score high (above about 0.6) even with different words; unrelated ones low (about 0–0.2).
3. The two phrases share no words, so keyword search finds no match. Embeddings place them close together because they mean the same thing.

## A5.4

1. For example: "You are a data analyst. Below is a CSV of 500 customer orders with columns date, region, product and amount. Summarise the three most important patterns for a sales manager, using only this data. Give each as one sentence with a number. If something can't be determined from the data, say so. Output a numbered list."
2. For example:
   ```text
   Standardise each job title to one of: Data Scientist, Senior Data Scientist, Data Analyst, ML Engineer.
   Examples:
   "sr data scientist" -> Senior Data Scientist
   "Data Sci. II" -> Data Scientist
   "analyst - data" -> Data Analyst
   Now standardise: "{title}"
   Reply with the standard title only.
   ```
3. You want the same input to give the same answer every time, and the most likely label rather than a creative one.

## A5.5

1. Load → chunk → embed the chunks → store → (when a question comes) embed the question → retrieve → generate.
2. Overlap stops an idea being split across two chunks so that neither chunk makes sense alone. With 50 characters, each chunk is a fragment with too little context to answer anything. With 50,000, each chunk is so long that its embedding is a blurry average, retrieval is imprecise, and the prompt fills up with irrelevant text.
3. A well-built prompt (with "only the context" and "say you don't know") should make it decline the unanswerable question. If it invents an answer, strengthen the instruction and check what was retrieved.

## A5.6

1. The model's SQL may differ in style from yours, but the results should match the answers in A2.7. Check the outputs, not just the SQL.
2. (a) It could write a destructive query (`DELETE`, `DROP`): allow only `SELECT` and connect with a read-only user. (b) It could expose sensitive data (salaries, personal details): restrict which tables and columns it can see. Others: a wrong query that looks right (show the SQL and the result for checking); huge queries that slow the database (add `LIMIT` and timeouts).
3. An agent can **take actions with tools** and decide its next step from the results, in a loop. A chatbot only produces text.

## A5.7

1. The app must transform new inputs exactly as the training data was transformed (the same medians, scaling and categories). Saving the pipeline guarantees this; rebuilding the steps by hand in the app is a common source of bugs.
2. (a) **Streamlit**: people, interactively. (b) **FastAPI**: another program calls it for every application.
3. Policy rules, the mix of applicants, wage levels (inflation) and job markets. Watch for it by comparing the distributions of new inputs with the training data, and tracking the model's accuracy as real outcomes arrive. Retrain when they diverge.

# Day 6 answers

## A6.1

1. **Target:** whether a member cancels within the next month (yes/no). **Type:** classification. **Metric:** recall for "will cancel" (so the gym can offer something to people at risk), with an eye on precision (the offers cost money). **Decision supported:** whom to contact with a retention offer.
2. You'd skip modelling (steps 8–11). You'd add: agreeing the KPI definitions with the stakeholder, a SQL query or Power Query to refresh the data automatically, and dashboard design and testing with real users.
3. What's the baseline (if 98% of customers stay, 98% is what "nobody churns" scores)? What's the recall for churners? Was the test set truly unseen, and is there leakage (a feature that's only known after someone churns)?

## A6.2

1. They should be close: CV AUCs of about 0.50, 0.77, 0.78 and 0.78; test AUC about 0.78; and the threshold table. Library versions can shift the third decimal place.
2. CV AUC stays about **0.784**: no real gain. Tree models already find this interaction themselves. Not every feature idea helps, and that's normal.
3. Missed denials: $1692 - 1082 = $ **610**. Approved applications wrongly flagged: $1870 - 1082 = $ **788**.
4. The churn file (3,406 rows, 10 features, `churn` 0/1) is already numeric and scaled, with exactly 50% churners. Typical results: logistic regression CV AUC ≈ 0.80; random forest ≈ 0.97; gradient boosting ≈ 0.98. The top features are weekly minutes watched and customer-support calls. **Be suspicious:** the exact 50/50 balance and the fractional values suggest the file was balanced with synthetic oversampling (such as SMOTE) *before* it reached you. Synthetic rows close to real ones can end up in both training and test data, which inflates scores. In a real project, ask for the raw data and oversample only inside the training folds.

## A6.3

1. For example: "We trained a gradient-boosted tree classifier (scikit-learn `HistGradientBoostingClassifier`, tuned by 5-fold cross-validated grid search) on 20,384 applications to predict denial. On a stratified hold-out set of 5,096 it achieved AUC 0.78 against a 0.50 baseline; at a threshold of 0.35, recall for denials is 0.64 and precision 0.58. The leading features are prevailing wage, education level, company size and company age."
2. For example: (1) "We can flag two-thirds of at-risk visa applications before they're submitted." (2) "Education is the strongest driver of approval." (3) "Experience and wage basis also matter a lot." (4) "The model catches 64% of denials, and 58% of its flags are correct." (5) "The data have limits we must respect." (6) "We recommend reviewing flagged cases now and retraining on recent data."
3. Continent of origin is a feature. If the model is used to decide whom to help, it could treat applicants differently because of where they come from, which may be unfair or unlawful. Check the model's error rates for each group, and consider removing the feature.

## A6.4

1. Business understanding, data understanding, data preparation, modelling, evaluation, deployment.
2. When the data are skewed or have outliers (incomes, prices).
3. If there were really no effect, data at least this extreme would happen only 3% of the time. Below 0.05, so reject $H_0$.
4. `SELECT c.name, COALESCE(SUM(o.amount), 0) FROM customers c LEFT JOIN orders o ON c.customer_id = o.customer_id GROUP BY c.name;`
5. WHERE filters rows before grouping; HAVING filters the groups after grouping.
6. Any three of: shape, types, missing values, duplicates, cardinality, min/max for impossible values, category labels, target balance, units/sanity checks.
7. Otherwise the scaler learns from the test data (leakage), and the test score is optimistic.
8. Colour: one-hot (no order). Small/medium/large: ordinal (natural order).
9. Line chart; bar chart (or box plot for distributions).
10. A calculation evaluated for whatever is currently filtered. A ratio like Approval % must be recomputed for each filter, so it can't be stored per row.
11. Regression (it's a number). Even though it has a range, the values are ordered and continuous.
12. The model explains 60% of the variation in the target; its predictions are typically off by about 5 units.
13. Overfitting.
14. Usually recall (missing fraud is costly), balanced with precision so investigators aren't swamped.
15. Averaging many different trees cancels their individual errors (less variance).
16. Several estimates instead of one, so a more reliable average and a measure of how much the score varies.
17. A vector of numbers representing the meaning of text, where similar meanings are close together.
18. Load, chunk, embed, store; then for each question: embed it, retrieve the nearest chunks, generate an answer from them.
19. Colab Secrets or a `.env` file read with `python-dotenv`; never type it into code; add `.env` to `.gitignore`.
20. So that new data goes through exactly the same preprocessing as the training data.
