import pandas as pd, numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, roc_auc_score
from sklearn.dummy import DummyClassifier
df=pd.read_csv('fsds/DATA FILES/Visadataset.csv')
print(df.isna().sum().sum(), df.duplicated().sum())
print(df.case_status.value_counts(), df.case_status.value_counts(normalize=True).round(3))
print((df.no_of_employees<0).sum(), df.no_of_employees.describe().round(0))
print(df.unit_of_wage.value_counts())
print(pd.crosstab(df.education_of_employee, df.case_status, normalize='index').round(3))
print(pd.crosstab(df.has_job_experience, df.case_status, normalize='index').round(3))
mult={'Hour':2080,'Week':52,'Month':12,'Year':1}
df['annual_wage']=df.prevailing_wage
df['company_age']=2016-df.yr_of_estab
df['no_of_employees']=df.no_of_employees.abs()
print(df.annual_wage.median().round(0), df.groupby('case_status').annual_wage.median().round(0))
y=(df.case_status=='Certified').astype(int)
X=df.drop(columns=['case_id','case_status','annual_wage','yr_of_estab'])
cat=X.select_dtypes('object').columns.tolist() if X.select_dtypes('object').shape[1] else X.select_dtypes(['str','object']).columns.tolist()
cat=[c for c in X.columns if X[c].dtype==object or str(X[c].dtype) in ('str','string')]
num=[c for c in X.columns if c not in cat]; print(cat,num)
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=0.2,stratify=y,random_state=42)
pre=ColumnTransformer([('num',StandardScaler(),num),('cat',OneHotEncoder(handle_unknown='ignore'),cat)])
for name,m in [('dummy',DummyClassifier()),('logreg',LogisticRegression(max_iter=1000)),('rf',RandomForestClassifier(n_estimators=300,min_samples_leaf=5,random_state=42,n_jobs=-1))]:
    p=Pipeline([('pre',pre),('model',m)]).fit(Xtr,ytr); pr=p.predict(Xte)
    auc=roc_auc_score(yte,p.predict_proba(Xte)[:,1])
    print(name, round(accuracy_score(yte,pr),3), round(auc,3)); print(confusion_matrix(yte,pr)); print(classification_report(yte,pr,digits=3))
    if name=='rf':
        cv=cross_val_score(Pipeline([('pre',pre),('model',m)]),Xtr,ytr,cv=5,scoring='roc_auc'); print('cv',cv.round(3),cv.mean().round(3))
        imp=pd.Series(p.named_steps['model'].feature_importances_, index=p.named_steps['pre'].get_feature_names_out()).sort_values(ascending=False).head(8).round(3); print(imp)
