# Day 1: Anatomy of a data science project

**Goal for today:** follow one project from a raw table to a web app running in a Docker
container, and know what each stage is for. Everything else in the course goes deeper into
one of these stages.

**The project:** predict the median house value of a California district (`MedHouseVal`,
in units of $100,000) from 8 district statistics. 20,640 rows.

**Course files:** `ML Python/Linear Regression California hosuing dataset End to End.ipynb`
(the main one), `Machine Learning Class Notes/ML model development Process.docx`,
`ML Overview.docx`, `DOCKER Setup/` (Dockerfile, `california_app.py`, readme),
`ML Python/streamlit_app.py`, data in `DATA FILES/california_housing.csv`.

---

## 0. The map

| # | Stage | Question it answers | In this project |
|---|---|---|---|
| 1 | Problem definition | What are we predicting, and what kind of problem is it? | Numeric target → **supervised regression** |
| 2 | Data collection | Where does the data come from? | `sklearn.datasets.fetch_california_housing()` → a pandas DataFrame |
| 3 | Preprocessing / EDA | Is it clean? What do the variables look like and how do they relate? | Correlation heatmap, scatter plots |
| 4 | Feature selection & scaling | Which inputs, on what scale? | VIF to remove multicollinear columns; `StandardScaler` |
| 5 | Split | How will we test honestly? | `train_test_split(test_size=0.2, random_state=1234)` → 16,512 / 4,128 rows |
| 6 | Train | Fit the model | `LinearRegression().fit(X_train, y_train)` |
| 7 | Check assumptions | Is linear regression appropriate? | Residual plot, Durbin–Watson, histogram/Q–Q, VIF |
| 8 | Evaluate | How good is it on unseen data? | MAE 0.606, RMSE 0.822, R² 0.501 |
| 9 | Save | Persist the model | `pickle` / `joblib` |
| 10 | Deploy | Let other people use it | FastAPI (+ HTML form) → Docker; or Streamlit |

### Problem types (from *ML Overview*)
- **Supervised**: there is a target column.
  - *Regression*: the target is a number (house price, sales). Linear, Lasso, Ridge, Elastic Net.
  - *Classification*: the target is a category (loan yes/no, visa certified/denied). Logistic
    regression, decision tree, Naive Bayes, KNN, random forest (bagging), AdaBoost/XGBoost (boosting), SVM.
- **Unsupervised**: no target, so look for structure: K-means, hierarchical clustering, DBSCAN; PCA.

> **Exam/interview tip:** the first thing to say about any dataset is "what is the target,
> and is it numeric or categorical?" That one answer picks the model family and the metrics.

---

## 1–2. Problem and data

```python
from sklearn.datasets import fetch_california_housing
d = fetch_california_housing()
housing_df = pd.DataFrame(d['data'], columns=d['feature_names'])
housing_df['MedHouseVal'] = d['target']
```

Features: `MedInc` (median income), `HouseAge`, `AveRooms`, `AveBedrms`, `Population`,
`AveOccup`, `Latitude`, `Longitude`.

**What a real project adds here** (this dataset is already clean): `df.info()`,
`df.isnull().sum()`, `df.describe()`, duplicates, dtypes, outliers. That is Day 2 (the EDA sessions).

---

## 3–4. EDA, multicollinearity and scaling

### Correlation
`housing_df.corr()` plus a heatmap. Look for:
- features strongly correlated with the **target** (good: `MedInc` is the strongest, ≈ 0.69);
- features strongly correlated with **each other** (a problem for interpreting a linear model):
  `AveRooms`/`AveBedrms`, `Latitude`/`Longitude`.

### VIF: the maths
For feature $j$, regress $x_j$ on all the *other* features and take that regression's $R_j^2$. Then

$$\mathrm{VIF}_j = \frac{1}{1-R_j^2}.$$

- VIF = 1: $x_j$ is uncorrelated with the rest.
- VIF = 10: $R_j^2 = 0.9$, so 90% of $x_j$ is explained by the other features.
- Why it matters: $\operatorname{Var}(\hat\beta_j) = \dfrac{\sigma^2}{(n-1)\operatorname{Var}(x_j)}\cdot \mathrm{VIF}_j$.
  The VIF is literally the factor by which the variance of the coefficient estimate gets inflated.
  Large VIF means unstable, uninterpretable coefficients.

Course rule of thumb: 0–5 fine, 5–10 moderate, >10 high. The notebook uses a threshold of 15.

### The "drill": scale then VIF, or VIF then scale?
| | VIF of Lat / Long | Kept with threshold 15 |
|---|---|---|
| Unscaled data | 560 / 634 | `MedInc, HouseAge, Population, AveOccup` |
| Standardised data | 9.3 / 9.0 | (all 8) |

Why the difference? `statsmodels`' `variance_inflation_factor` regresses $x_j$ on the other columns
**without adding an intercept**. On raw data, Latitude (≈ 35) and Longitude (≈ −120) have
large non-zero means, so each "explains" the other through the missing intercept and the
$R_j^2$ (uncentred) is close to 1. Standardising centres every column, which removes that
artefact. **The scaled VIF values are the honest ones** (equivalently: add a constant column
with `sm.add_constant` before computing VIF on raw data).

### Scaling
`StandardScaler`: $z = (x-\mu)/\sigma$ for each column. Scale the **inputs only**, never the target.
Scaling doesn't change a plain linear regression's predictions. It matters for interpreting
coefficients, for regularisation (Lasso/Ridge), for gradient descent, and for distance-based
models (KNN, K-means, SVM).

---

## 5–6. Split and train

```python
X = data_scaled.drop('MedHouseVal', axis=1); y = data_scaled['MedHouseVal']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1234)
model = LinearRegression().fit(X_train, y_train)
```

The notebook's three sanity checks (good habits for any project):
1. `X_train.shape`, `X_test.shape`: is it 80/20? (16,512 / 4,128)
2. Do the row counts of `X_train` and `y_train` match?
3. Do the indices line up (`X_train.head()` vs `y_train.head()`)?

### Train error vs test error (from *ML model development Process*)
| Train error | Test error | Diagnosis |
|---|---|---|
| High | (high) | **Underfit**: model too simple |
| Low | High | **Overfit**: memorised the training set ("mug-up") |
| Low | Low | Good fit |

`random_state` fixes the random shuffle so results are reproducible. The default `test_size` is 0.25.

---

## 7. Linear regression assumptions (and how the notebook checks each)

Model: $y = X\beta + \varepsilon$, with OLS estimate $\hat\beta = (X^\top X)^{-1}X^\top y$, the orthogonal
projection of $y$ onto the column space of $X$.

| Assumption | About | Check in notebook |
|---|---|---|
| Linearity | features ↔ target | residuals vs fitted: no curve |
| Independence of errors | residuals | Durbin–Watson ≈ 2 (got **2.007**, fine) |
| Homoscedasticity | residuals | residuals vs fitted: no funnel shape |
| Normality of residuals | residuals | histogram, Q–Q plot |
| No multicollinearity | features | VIF |

Normality is only needed for t-tests and confidence intervals on $\beta$, not for the point
predictions. (Durbin–Watson $d = \sum_{t\ge 2}(e_t-e_{t-1})^2 / \sum_t e_t^2 \approx 2(1-\hat\rho_1)$.)

---

## 8. Evaluation

With $e_i = y_i - \hat y_i$ on the **test** set:

| Metric | Formula | Value | Meaning |
|---|---|---|---|
| MAE | $\frac1n\sum \lvert e_i\rvert$ | 0.606 | on average about $61k off |
| MSE | $\frac1n\sum e_i^2$ | 0.675 | penalises big errors heavily |
| RMSE | $\sqrt{\text{MSE}}$ | 0.822 | in target units: about $82k |
| R² | $1-\frac{\sum e_i^2}{\sum (y_i-\bar y)^2}$ | 0.501 | explains about 50% of the variance in house values |

The notebook computes MSE by hand first (error, then square, then mean), then with `sklearn.metrics`.
Doing it by hand once is how you really understand it.

---

## 9–10. Save and deploy

```python
pickle.dump(model, open('house_model.pkl', 'wb'))     # save   (wb = write bytes)
model = pickle.load(open('house_model.pkl', 'rb'))    # load
joblib.dump(model, 'house_model.joblib')              # joblib: better for big numpy arrays
```

**Batch prediction:** `model.predict(X_test)`, a whole DataFrame.
**Real-time prediction:** `model.predict([[x1, x2, x3, x4]])`. It's a *list of lists* because
sklearn always expects a 2-D array of shape (n_samples, n_features).

### Three ways the course serves the model
1. **FastAPI** (`DOCKER Setup/california_app.py`): `GET /` returns an HTML form,
   `GET /predict?MedInc=…` returns `{"prediction": …}` as JSON, and `POST /predict_file` takes a CSV upload.
   Run with `uvicorn california_app:app --host 0.0.0.0 --port 8000` and open `http://127.0.0.1:8000`.
2. **Streamlit** (`ML Python/streamlit_app.py`): loads `california.joblib`, which holds a dict
   `{'Model': …, 'Columns': […]}`, builds one `st.number_input` per column, and predicts on a button press.
   Run with `streamlit run streamlit_app.py`.
3. **Flask** (`ML Python/flask_ui.zip`, `Flask/`): same idea, older framework. Day 9.

### Docker: why and how
"It works on my machine" → ship the machine. The Dockerfile reads top to bottom:

```dockerfile
FROM python:3.11-slim            # base image with Python
WORKDIR /app                     # working dir inside container
COPY requirements.txt .          # copy deps list first (lets Docker cache this layer)
RUN pip install --no-cache-dir -r requirements.txt
COPY . .                         # copy app code + model file
EXPOSE 8000                      # document the port
CMD ["uvicorn", "california_app:app", "--host", "0.0.0.0", "--port", "8000"]
```

```bash
docker build -t california-app .
```

```bash
docker run -p 8000:8000 california-app
```

`-p 8000:8000` maps your laptop's port to the container's. `--host 0.0.0.0` makes uvicorn
listen on every interface, which is needed inside a container.

---

## 11. Things in the course code to watch out for (I checked these by re-running the project)

These are the kind of thing an interviewer or a code reviewer will pick up on.

1. **Data leakage from scaling before splitting.** The notebook fits `StandardScaler` on all
   20,640 rows, *then* splits. The test set's mean and SD have leaked into training. The
   effect here is tiny, but the correct habit is: split first, `fit` the scaler on train only,
   then `transform` test. Easiest is a pipeline:
   ```python
   from sklearn.pipeline import make_pipeline
   model = make_pipeline(StandardScaler(), LinearRegression()).fit(X_train_raw, y_train)
   ```
2. **A mislabelled-columns cell.** One cell does
   `scaler.fit_transform(housing_df.drop(features_to_keep + target_feature, axis=1))`. That scales
   the four columns you *dropped* (AveRooms, AveBedrms, Latitude, Longitude) and then names them
   `MedInc, HouseAge, Population, AveOccup`. Some of the later `X_test` printouts show this
   (the "MedInc" values are really scaled Latitude/Longitude). The final metrics (R² 0.501)
   match the *correct* four features, so the cells were run out of order. Lesson: **restart the
   kernel and run all** before trusting a notebook.
3. **VIF selection cost a lot of accuracy.** I re-ran it (same split, same seed):

   | Features | Test R² | Test RMSE |
   |---|---|---|
   | All 8 | **0.607** | 0.730 |
   | 4 kept by raw-data VIF < 15 | 0.501 | 0.822 |
   | The 4 from the mislabelled cell | 0.376 | 0.919 |

   Dropping Latitude/Longitude (location!) because of an intercept artefact threw away real
   signal. Multicollinearity hurts **coefficient interpretation**, not **prediction**. If the goal
   is prediction, keep correlated features, or use Ridge.
4. **Raw inputs into a model trained on scaled data.** `model.predict([[100,200,300,400]])` gives
   −1113 because the model expects standardised inputs. Whatever preprocessing you trained
   with must be **saved and applied at prediction time**. Pickling the whole pipeline does that.
5. **Training features and app inputs must match exactly.** The notebook model uses 4 features,
   the FastAPI app asks for 6, and the Streamlit app reads the column list from the saved file.
   That last pattern is the safe one: save `{'model': pipeline, 'columns': list}` together.

---

## Self-check questions (answers below)

1. A dataset has a column `Churn` (Yes/No). What type of problem is this, and name two models and two metrics?
2. A feature has VIF = 5. What is $R_j^2$?
3. Train R² = 0.98, test R² = 0.41. Diagnosis? Two remedies?
4. Why is the scaler fitted on training data only?
5. Why does `model.predict([1,2,3,4])` fail but `model.predict([[1,2,3,4]])` work?
6. In the Dockerfile, why is `requirements.txt` copied before the rest of the code?
7. Durbin–Watson = 0.6. What does it suggest?
8. Your RMSE is 0.73 and the target is in $100k units. Explain that to a non-technical manager.

<details><summary>Answers</summary>

1. Binary classification. Logistic regression, random forest (or tree/NB/SVM). Accuracy, precision/recall/F1, ROC-AUC (Day 5).
2. $1/(1-R^2)=5 \Rightarrow R^2 = 0.8$.
3. Overfitting. Remedies: a simpler model or regularisation (L1/L2, limit tree depth), more data, cross-validation for tuning, fewer features.
4. Otherwise test-set information (its mean/SD) leaks into training and the test score is optimistic. The test set must simulate truly unseen data.
5. sklearn needs a 2-D array (n_samples × n_features). `[[…]]` is one sample with 4 features.
6. Layer caching: dependencies change rarely, so Docker reuses the installed-packages layer when only the code changes. Builds become much faster.
7. Strong positive autocorrelation of residuals ($\hat\rho\approx 0.7$): errors are not independent, often a sign of time/spatial ordering or a missing variable.
8. "A typical prediction is off by about $73,000, and a few big misses count more heavily in that number."
</details>

---

**Next (Day 2):** EDA properly: the eight EDA session notebooks on categorical vs numerical
analysis, missing values, encoding, scaling and transformations, with the telecom-churn
assignment as practice.
