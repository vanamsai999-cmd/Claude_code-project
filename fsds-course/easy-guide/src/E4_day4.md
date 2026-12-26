# Day 4: Machine learning

Today's goal: know which kind of model a problem needs, build regression and classification models, judge them honestly, improve them, and group data without labels.

## 4.1 What machine learning is

::: terms
**Key terms for §4.1**

| Term | Meaning |
|---|---|
| **Machine learning (ML)** | Letting a computer learn a rule from examples instead of writing the rule by hand. |
| **Supervised learning** | Learning from examples where the answer (target) is known. |
| **Regression** | Supervised learning where the target is a number (house price). |
| **Classification** | Supervised learning where the target is a category (Certified/Denied, spam/not spam). |
| **Unsupervised learning** | Finding structure without a target: grouping customers (clustering), compressing columns (PCA). |
| **Training** | The model adjusting its internal numbers (parameters) to fit the training data. |
| **Generalisation** | Doing well on *new* data, which is the only thing that matters. |
| **Baseline** | The simplest possible prediction (the average, or the most common class). Your model must beat it. |
:::

::: idea
**In plain English.** You show the computer thousands of past examples with answers ("this application had a Master's and was certified"), and it finds a pattern it can apply to new examples. The test of a model is never "how well does it fit the past?" but "how well does it predict cases it hasn't seen?"
:::

**Pick the type of problem from the target.**

| Target | Problem | Example models | Example metric |
|---|---|---|---|
| A number | Regression | Linear regression, random forest regressor, gradient boosting | RMSE, MAE, R² |
| A category | Classification | Logistic regression, decision tree, random forest, gradient boosting | Accuracy, precision, recall, F1, AUC |
| No target | Clustering | k-means | Silhouette score, does it make sense? |
| Too many columns | Dimensionality reduction | PCA | Variance explained |

**The scikit-learn pattern.** Every model in scikit-learn works the same way, so once you know one you know them all:

```python
from sklearn.ensemble import RandomForestClassifier
model = RandomForestClassifier()       # 1. choose a model (and its settings)
model.fit(X_train, y_train)            # 2. learn from training data
pred = model.predict(X_test)           # 3. predict for new rows
model.predict_proba(X_test)            # (classifiers) probabilities for each class
```

::: practice
**✎ Practice 4.1** (answers: A4.1)

1. Regression, classification or clustering? (a) Predict tomorrow's temperature. (b) Decide if an email is spam. (c) Group shoppers by behaviour. (d) Predict whether a patient is readmitted within 30 days. (e) Predict a patient's length of stay in days.
2. What's the baseline for a regression model predicting house prices? For a classifier where 90% of transactions are legitimate?
3. Why can't you judge a model by its accuracy on the training data?
:::

## 4.2 Linear regression: fitting a line

::: terms
**Key terms for §4.2**

| Term | Meaning |
|---|---|
| **Linear regression** | Predicts $\hat y = b_0 + b_1 x_1 + b_2 x_2 + \dots$: a straight line (or flat plane). |
| **Coefficient ($b_1$)** | How much $\hat y$ changes when that feature rises by 1, holding the others fixed. |
| **Intercept ($b_0$)** | The prediction when every feature is 0. |
| **Residual** | Actual minus predicted: $y - \hat y$. |
| **Least squares** | Choosing the line that makes the sum of squared residuals as small as possible. |
| **MAE** | Mean absolute error: the average size of the mistakes. |
| **RMSE** | Root mean squared error: like MAE, but punishes big mistakes more. Same units as $y$. |
| **R²** | The share of the variation in $y$ that the model explains: 0 = no better than the mean, 1 = perfect. |
:::

::: idea
**In plain English.** Draw the straight line that passes as close as possible to all the points. "As close as possible" means the squared vertical gaps add up to the smallest total. The slope tells you how much $y$ goes up for each extra unit of $x$.
:::

**Worked example.** Hours studied $x$ = 1, 2, 3, 4, 5; marks $y$ = 2, 4, 5, 4, 5 (the data from §2.5).

1. **Slope:** $b_1 = \dfrac{\sum (x - \bar x)(y - \bar y)}{\sum (x - \bar x)^2} = \dfrac{6}{10} = 0.6$ (we computed both sums in §2.5).
2. **Intercept:** the line passes through the means, so $b_0 = \bar y - b_1 \bar x = 4 - 0.6 \times 3 = 2.2$.
3. **The model:** $\hat y = 2.2 + 0.6x$. Each extra hour adds 0.6 marks.
4. **Predictions:** 2.8, 3.4, 4.0, 4.6, 5.2. **Residuals:** $-0.8, 0.6, 1.0, -0.6, -0.2$.
5. **MAE** $= (0.8 + 0.6 + 1.0 + 0.6 + 0.2)/5 = 0.64$.
6. **RMSE:** squared residuals $0.64, 0.36, 1.00, 0.36, 0.04$ sum to $2.4$; $\sqrt{2.4/5} = \sqrt{0.48} = 0.693$.
7. **R²** $= 1 - \dfrac{\text{SS}_{res}}{\text{SS}_{tot}} = 1 - \dfrac{2.4}{6} = 0.6$, where $\text{SS}_{tot} = \sum (y - \bar y)^2 = 6$. Check: $r^2 = 0.775^2 = 0.6$ ✓. (For one feature, R² is always $r^2$.)

**In code, on the course's California housing data** (target `MedHouseVal`, in units of \$100,000):

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

d = pd.read_csv("california_housing.csv")
X, y = d.drop(columns="MedHouseVal"), d["MedHouseVal"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

lin = Pipeline([("scale", StandardScaler()), ("model", LinearRegression())])
lin.fit(X_train, y_train)
pred = lin.predict(X_test)
print(mean_squared_error(y_test, pred) ** 0.5)   # RMSE 0.746  (= $74,600)
print(mean_absolute_error(y_test, pred))         # MAE  0.533
print(r2_score(y_test, pred))                    # R²   0.576
```

- The **baseline** (always predict the training mean) has RMSE 1.145, so the model cuts the typical error by about a third, and explains 58% of the variation.
- Because the features were standardised, the coefficients are comparable: `MedInc` (median income) is $+0.85$ (richer areas, pricier houses), and `Latitude`/`Longitude` are about $-0.9$ (location matters a lot).
- A straight line can't capture everything here (prices along the coast don't follow a line). A random forest (§4.6) gets RMSE 0.504 and R² 0.806 on the same split.

::: practice
**✎ Practice 4.2** (answers: A4.2)

1. Fit the least-squares line by hand to $x$ = 1, 2, 3, 4 and $y$ = 3, 5, 6, 8. Predict $y$ at $x = 5$.
2. Compute MAE, RMSE and R² for your line.
3. A house-price model has RMSE £30k and R² 0.85. Explain both numbers to a non-technical person.
:::

## 4.3 Overfitting, underfitting and cross-validation

::: terms
**Key terms for §4.3**

| Term | Meaning |
|---|---|
| **Overfitting** | The model memorises the training data, including its noise: great on training data, poor on new data. |
| **Underfitting** | The model is too simple to capture the pattern: poor on both. |
| **Bias** | Error from an over-simple model (it's systematically off). |
| **Variance** | Error from an over-sensitive model (it changes a lot with different training data). |
| **Hyperparameter** | A setting *you* choose before training (tree depth, number of trees), as opposed to parameters the model learns. |
| **Validation set** | Data held back from training to choose hyperparameters, so the test set stays untouched. |
| **k-fold cross-validation** | Split the training data into $k$ parts; train on $k-1$, validate on the 1 left out; repeat $k$ times; average. |
| **Regularisation** | A penalty that keeps a model simpler to reduce overfitting (Ridge, Lasso, `max_depth`). |
:::

::: idea
**In plain English.** A student who memorises past papers word for word fails when the questions change (overfitting). A student who learns nothing fails everything (underfitting). You want the one who understood the ideas. Cross-validation is giving the student several different mock exams and averaging, instead of trusting one score.
:::

**Seeing it: decision trees of increasing depth on the housing data.**

| max_depth | R² on training data | R² on test data | Diagnosis |
|---|---|---|---|
| 2 | 0.45 | 0.42 | underfitting: too simple |
| 5 | 0.64 | 0.60 | better |
| 10 | 0.84 | 0.68 | best test score |
| unlimited | **1.00** | 0.62 | overfitting: memorised the training data |

The gap between training and test scores is the warning sign. Training 1.00 with test 0.62 means the tree learnt noise.

**Cross-validation in code.**

```python
from sklearn.model_selection import cross_val_score
from sklearn.tree import DecisionTreeRegressor

scores = cross_val_score(DecisionTreeRegressor(max_depth=10, random_state=42),
                         X_train, y_train, cv=5, scoring="r2")
print(scores.round(3), scores.mean().round(3))   # five scores and their average
```

`cv=5` splits the training data into five folds and trains five times, each time validating on a different fold. You get five scores: their **mean** is a more reliable estimate than one split, and their **spread** tells you how stable the model is.

**The rule for honest evaluation:** use cross-validation on the *training* data to compare models and choose hyperparameters; touch the **test set once**, at the very end, to report the final score.

::: practice
**✎ Practice 4.3** (answers: A4.3)

1. A model scores 99% on training and 70% on test. What's wrong, and name two fixes.
2. Another scores 62% on training and 61% on test, where the baseline is 60%. What's wrong, and what would you try?
3. Why is it cheating to try 50 models and pick the one with the best *test* score?
:::

## 4.4 Logistic regression: predicting a probability

::: terms
**Key terms for §4.4**

| Term | Meaning |
|---|---|
| **Logistic regression** | A classifier: computes a linear score, then squashes it into a probability between 0 and 1. |
| **Sigmoid** | The S-shaped squashing function $\sigma(z) = \dfrac{1}{1 + e^{-z}}$. |
| **Log-odds (logit)** | The linear score $z = b_0 + b_1 x_1 + \dots$. Odds $= p/(1-p)$, and $z = \log(\text{odds})$. |
| **Threshold** | The probability cut-off for saying "yes" (0.5 by default; you can change it). |
| **Decision boundary** | Where the probability equals the threshold. |
:::

::: idea
**In plain English.** Logistic regression adds up evidence (each feature times its weight) into a score, then turns the score into a probability with the S-curve. A score of 0 means 50/50; big positive scores mean nearly certain "yes", big negative scores nearly certain "no". Despite its name, it's for classification.
:::

**Worked example.** A model for passing an exam: $z = -3 + 0.5 \times \text{hours}$.

- 8 hours: $z = -3 + 4 = 1$, so $p = 1/(1 + e^{-1}) = 1/(1 + 0.368) = 0.731$. Predict *pass*.
- 4 hours: $z = -1$, $p = 1/(1 + e^{1}) = 0.269$. Predict *fail*.
- **Decision boundary** (threshold 0.5 means $z = 0$): $-3 + 0.5 \times \text{hours} = 0$, so hours $= 6$.
- **Interpreting the coefficient:** each extra hour adds 0.5 to the log-odds, i.e. multiplies the odds of passing by $e^{0.5} = 1.65$ (a 65% increase).

**On the visa data** (using the leak-free template from §3.4): logistic regression reaches **72.8% accuracy** against the 66.8% baseline.

```python
proba = model.predict_proba(X_test)[:, 1]     # column 1 = probability of class 1 (Denied)
pred_default = (proba >= 0.5).astype(int)      # what model.predict does
pred_cautious = (proba >= 0.35).astype(int)    # flag more cases as "at risk"
```

`predict_proba` returns two columns, P(class 0) and P(class 1); `[:, 1]` takes the second. Lowering the threshold flags more applications: you catch more real denials, at the cost of more false alarms. Choosing the threshold is a *business* decision (§4.5, and Day 6).

::: practice
**✎ Practice 4.4** (answers: A4.4)

1. With $z = -3 + 0.5 \times \text{hours}$, find $p$ for 6 and for 10 hours.
2. A spam model has coefficient 1.2 for "contains the word FREE". By what factor does that word multiply the odds of spam?
3. Why might a bank use a threshold of 0.2 rather than 0.5 to flag possible fraud?
:::

## 4.5 Judging a classifier: the confusion matrix and its metrics

::: terms
**Key terms for §4.5**

| Term | Meaning |
|---|---|
| **Confusion matrix** | A 2×2 table of predicted against actual classes. |
| **TP / FP / FN / TN** | True positive (caught), false positive (false alarm), false negative (missed), true negative (correctly ignored). |
| **Accuracy** | Share of all predictions that are right: $(TP+TN)/\text{total}$. Misleading when classes are imbalanced. |
| **Precision** | Of those flagged positive, the share that really are: $TP/(TP+FP)$. "When it says yes, how often is it right?" |
| **Recall (sensitivity)** | Of the real positives, the share caught: $TP/(TP+FN)$. "How many did we find?" |
| **F1 score** | The harmonic mean of precision and recall: $2PR/(P+R)$. One number balancing both. |
| **ROC curve / AUC** | Recall vs false-alarm rate across all thresholds; AUC is the area under it (0.5 = guessing, 1 = perfect). |
:::

::: idea
**In plain English.** Accuracy asks "how often is it right?", but if 99% of emails aren't spam, a model that never says "spam" is 99% accurate and useless. Precision asks "when it raises the alarm, is it usually right?" Recall asks "of all the real cases, how many did it catch?" Decide which mistake is worse for your problem, then choose the metric.
:::

**Worked example.** 100 test patients; the model screens for a disease.

| | Predicted positive | Predicted negative |
|---|---|---|
| **Actually positive** | TP = 40 | FN = 20 |
| **Actually negative** | FP = 10 | TN = 30 |

- Accuracy $= (40 + 30)/100 = 0.70$.
- Precision $= 40/(40 + 10) = 0.80$.
- Recall $= 40/(40 + 20) = 0.667$: it misses a third of sick patients.
- F1 $= 2 \times 0.8 \times 0.667/(0.8 + 0.667) = 1.0667/1.4667 = 0.727$.

**Which metric when?**

| Situation | The worse mistake | Prioritise |
|---|---|---|
| Disease screening, fraud, at-risk visa applications | Missing a real case (FN) | **Recall** |
| Spam filter, recommending a costly treatment | A false alarm (FP) | **Precision** |
| Both matter | — | **F1** |
| Ranking cases by risk (any threshold) | — | **AUC** |

**On the visa data** (predicting Denied, on the 5,096 test applications):

| Model | Accuracy | Recall (Denied) | Precision (Denied) | AUC |
|---|---|---|---|---|
| Always "Certified" (baseline) | 0.668 | 0.00 | — | 0.50 |
| Logistic regression | 0.728 | 0.44 | 0.63 | 0.76 |
| Random forest | 0.741 | 0.49 | 0.65 | 0.77 |

The baseline is 66.8% accurate and catches **zero** denials. That's why accuracy alone is dangerous.

```python
from sklearn.metrics import confusion_matrix, classification_report, roc_auc_score
print(confusion_matrix(y_test, pred))           # rows = actual, columns = predicted
print(classification_report(y_test, pred))      # precision, recall, F1 for each class
print(roc_auc_score(y_test, proba))             # needs probabilities, not 0/1 predictions
```

In `classification_report`, **support** is the number of real cases of each class; **macro avg** is the simple average over classes; **weighted avg** weights by support.

::: practice
**✎ Practice 4.5** (answers: A4.5)

1. A fraud model: TP = 8, FN = 2, FP = 92, TN = 9,898. Compute accuracy, precision, recall and F1. Is it a good model?
2. For a cancer screening test, which would you rather have: precision 0.9 / recall 0.6, or precision 0.5 / recall 0.95? Why?
3. Explain AUC = 0.77 in one plain sentence.
:::

## 4.6 Decision trees, random forests and gradient boosting

::: terms
**Key terms for §4.6**

| Term | Meaning |
|---|---|
| **Decision tree** | A flowchart of yes/no questions ("Education = High School?") ending in predictions. |
| **Gini impurity** | How mixed a group is: $1 - \sum p_k^2$. 0 = pure (one class); 0.5 = a 50/50 mix of two classes. |
| **Split** | The question that best separates the classes (biggest drop in impurity). |
| **Ensemble** | Combining many models to get a better one. |
| **Random forest** | Many trees, each trained on a random sample of rows and columns; they vote. Reduces overfitting. |
| **Gradient boosting** | Trees built one after another, each fixing the previous ones' mistakes (XGBoost, LightGBM, `HistGradientBoostingClassifier`). |
| **Feature importance** | How much each feature contributed to the trees' splits. |
:::

::: idea
**In plain English.** A decision tree plays "20 questions" with the data. One tree is easy to explain but overfits. A random forest asks hundreds of slightly different trees and takes a vote: the crowd is wiser than any one tree. Gradient boosting is a team where each new member specialises in the cases the others got wrong. For tables of data, boosting and forests usually win.
:::

**Worked example: choosing a split with Gini.** A node has 10 applications: 6 Certified, 4 Denied.

1. Gini before $= 1 - (0.6^2 + 0.4^2) = 1 - (0.36 + 0.16) = 0.48$.
2. Candidate split "Has a Master's?": the *yes* group has 5 (5 C, 0 D), the *no* group has 5 (1 C, 4 D).
3. Gini(yes) $= 1 - (1^2 + 0^2) = 0$. Gini(no) $= 1 - (0.2^2 + 0.8^2) = 1 - 0.68 = 0.32$.
4. Weighted Gini after $= \frac{5}{10}(0) + \frac{5}{10}(0.32) = 0.16$. **Impurity drop = 0.48 − 0.16 = 0.32.**
5. The tree tries every possible split on every feature and picks the biggest drop, then repeats inside each group until a stopping rule (`max_depth`, `min_samples_leaf`).

**In code.**

```python
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.tree import DecisionTreeClassifier, plot_tree

tree = DecisionTreeClassifier(max_depth=3)                 # small enough to draw and explain
rf   = RandomForestClassifier(n_estimators=300, min_samples_leaf=5, random_state=42)
gb   = HistGradientBoostingClassifier(learning_rate=0.05, max_depth=6, random_state=42)
# put each inside the Pipeline from §3.4 (trees don't need the scaler), then .fit and evaluate

# after fitting a pipeline called rf_pipe:
importances = pd.Series(rf_pipe.named_steps["clf"].feature_importances_,
                        index=rf_pipe.named_steps["prep"].get_feature_names_out())
importances.sort_values(ascending=False).head(8)
```

On the visa data the forest's top features are prevailing wage, "education = High School", number of employees, company age and "education = Master's": the same story the EDA told.

**Which algorithm when?** A cheat sheet for the models the course covers:

| Model | Good for | Watch out for |
|---|---|---|
| Linear / logistic regression | A fast, explainable baseline; coefficients tell a story | Needs scaling; misses curves and interactions |
| Decision tree | Explaining rules to people | Overfits unless kept shallow |
| Random forest | Strong default for tabular data; little tuning | Slower; less explainable |
| Gradient boosting (XGBoost, LightGBM) | Usually the most accurate on tables | Needs tuning; can overfit |
| KNN | Small datasets; "similar cases" logic | Needs scaling; slow on big data |
| Naive Bayes | Text classification (spam); very fast | Assumes features are independent |
| SVM | Small-to-medium data with clear margins | Needs scaling; slow on big data |
| Neural networks (Day 5) | Images, text, audio, huge datasets | Need lots of data; hard to explain |

::: practice
**✎ Practice 4.6** (answers: A4.6)

1. A node has 8 rows: 4 yes, 4 no. Compute its Gini. A split gives (3 yes, 1 no) and (1 yes, 3 no). Compute the weighted Gini after and the impurity drop.
2. Why does a random forest overfit less than a single deep tree?
3. Train a random forest on the visa pipeline and print the top five feature importances.
:::

## 4.7 Tuning a model

::: terms
**Key terms for §4.7**

| Term | Meaning |
|---|---|
| **Hyperparameter tuning** | Searching for the settings that give the best cross-validated score. |
| **Grid search** | Trying every combination from a list of values (`GridSearchCV`). |
| **Random search** | Trying random combinations; faster when there are many settings (`RandomizedSearchCV`). |
| **`best_params_`** | The winning settings. |
| **`best_estimator_`** | The model refitted on all the training data with the winning settings. |
:::

::: idea
**In plain English.** Models have dials (how deep the trees, how many trees, how fast to learn). Grid search tries combinations of dials, scores each with cross-validation, and keeps the best. Do it inside the pipeline, on the training data only.
:::

```python
from sklearn.model_selection import GridSearchCV

pipe = Pipeline([("prep", preprocess), ("clf", HistGradientBoostingClassifier(random_state=42))])
grid = GridSearchCV(
    pipe,
    param_grid={"clf__learning_rate": [0.05, 0.1],
                "clf__max_depth": [3, 6],
                "clf__max_iter": [200]},
    cv=5, scoring="roc_auc", n_jobs=-1)
grid.fit(X_train, y_train)
print(grid.best_params_, grid.best_score_)     # learning_rate 0.05, max_depth 6: CV AUC 0.783
best = grid.best_estimator_
```

- `"clf__max_depth"`: the double underscore means "the `max_depth` setting of the step named `clf`".
- 2 × 2 × 1 = 4 combinations × 5 folds = 20 fits. Grids grow fast, so start small.
- `scoring="roc_auc"` chooses by AUC. Use the metric that matches your goal (`"recall"`, `"f1"`, `"neg_root_mean_squared_error"` for regression).
- `n_jobs=-1` uses all CPU cores.

::: practice
**✎ Practice 4.7** (answers: A4.7)

1. A grid has 3 values of `n_estimators`, 4 of `max_depth` and 2 of `min_samples_leaf`, with `cv=5`. How many models are trained?
2. Why use `scoring="recall"` for the visa project's goal of catching at-risk applications, and what's the danger of optimising recall alone?
3. Run the grid above. Then evaluate `best` on the test set once.
:::

## 4.8 Unsupervised learning: clustering and PCA

::: terms
**Key terms for §4.8**

| Term | Meaning |
|---|---|
| **Clustering** | Grouping similar rows without any labels. |
| **k-means** | Choose $k$ centres; assign each point to the nearest centre; move each centre to the mean of its points; repeat. |
| **Centroid** | The centre (mean) of a cluster. |
| **Elbow method** | Plot the within-cluster spread for $k = 1, 2, 3, \dots$ and choose where the curve bends. |
| **Silhouette score** | From −1 to 1: how well each point fits its own cluster versus the next nearest. |
| **PCA** | Principal component analysis: makes a few new columns (components) that keep most of the information in many columns. |
:::

::: idea
**In plain English.** k-means is like putting $k$ flags on a map, sending everyone to their nearest flag, moving each flag to the middle of its crowd, and repeating until nobody moves. PCA is like photographing a 3D object from the angle that shows the most detail: fewer dimensions, most of the information.
:::

**Worked example: k-means with $k = 2$ on one dimension.** Points 1, 2, 3, 10, 11, 12; starting centres 1 and 2.

1. **Assign:** 1 is nearest to centre 1; 2, 3, 10, 11, 12 are nearest to centre 2.
2. **Update:** centre 1 = mean(1) = 1; centre 2 = mean(2, 3, 10, 11, 12) = 38/5 = 7.6.
3. **Assign again:** 2 is 1 from centre 1 but 5.6 from 7.6, so it moves to cluster 1; likewise 3. Now the clusters are {1, 2, 3} and {10, 11, 12}.
4. **Update:** centres 2 and 11. Assign again: nothing changes, so stop.

**In code.** Always scale first (distances!):

```python
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

Xs = StandardScaler().fit_transform(customers[["annual_spend", "visits", "basket_size"]])
km = KMeans(n_clusters=3, n_init=10, random_state=42).fit(Xs)
customers["segment"] = km.labels_
customers.groupby("segment").mean()             # describe each segment: that's the insight

pca = PCA(n_components=2).fit(Xs)
print(pca.explained_variance_ratio_)            # e.g. [0.62, 0.25]: 2 components keep 87%
```

**Using clustering in a project:** customer segmentation ("bargain hunters", "loyal big spenders"), grouping documents by topic, or finding unusual points (anomalies are far from every centroid). The output is only useful once you **describe and name** each cluster.

::: practice
**✎ Practice 4.8** (answers: A4.8)

1. Run k-means by hand with $k = 2$ on 2, 4, 6, 20, 22, 24 starting from centres 2 and 4.
2. Why must features be scaled before k-means? Give an example where not scaling goes wrong.
3. PCA gives explained variance ratios 0.70, 0.20, 0.06, 0.04. How many components would you keep, and why?
:::

::: watch
**▶ Watch / read:** Google's free **Machine Learning Crash Course** (developers.google.com/machine-learning/crash-course: linear and logistic regression, classification metrics, overfitting). Kaggle Learn **Intro to Machine Learning** and **Intermediate Machine Learning** (pipelines, leakage). StatQuest: "Decision and Classification Trees", "Random Forests Part 1", "ROC and AUC". scikit-learn's "Common pitfalls and recommended practices" page on leakage.
:::
