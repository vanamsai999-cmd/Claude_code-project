import pandas as pd, numpy as np, warnings; warnings.filterwarnings('ignore')
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.metrics import classification_report, roc_auc_score, confusion_matrix, recall_score, precision_score
df = pd.read_csv("fsds/DATA FILES/Visadataset.csv")
df["no_of_employees"] = df["no_of_employees"].abs()
df["company_age"] = 2016 - df["yr_of_estab"]
y = (df["case_status"] == "Denied").astype(int)          # 1 = at risk (the class we want to catch)
X = df.drop(columns=["case_id", "case_status", "yr_of_estab"])
num = X.select_dtypes("number").columns.tolist(); cat = [c for c in X.columns if c not in num]
print(num, cat)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
pre = ColumnTransformer([("num", "passthrough", num), ("cat", OneHotEncoder(handle_unknown="ignore"), cat)])
pipe = Pipeline([("pre", pre), ("model", HistGradientBoostingClassifier(random_state=42))])
grid = GridSearchCV(pipe, {"model__learning_rate": [0.05, 0.1], "model__max_depth": [3, 6], "model__max_iter": [200]}, cv=5, scoring="roc_auc", n_jobs=-1)
grid.fit(Xtr, ytr); print(grid.best_params_, round(grid.best_score_, 3))
best = grid.best_estimator_
p = best.predict_proba(Xte)[:, 1]
print("test auc", round(roc_auc_score(yte, p), 3))
for t in [0.5, 0.35, 0.3]:
    pr = (p >= t).astype(int)
    print(t, confusion_matrix(yte, pr).ravel(), "recall", round(recall_score(yte, pr), 3), "precision", round(precision_score(yte, pr), 3), "acc", round((pr == yte).mean(), 3))
print(classification_report(yte, (p>=0.5).astype(int), digits=3))
