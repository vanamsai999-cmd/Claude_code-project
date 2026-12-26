import pandas as pd, numpy as np, warnings; warnings.filterwarnings('ignore')
from scipy import stats
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.dummy import DummyClassifier
df=pd.read_csv('fsds/DATA FILES/Visadataset.csv')
ct=pd.crosstab(df.has_job_experience, df.case_status); print(ct); print(stats.chi2_contingency(ct)[:2])
print(df[['no_of_employees','yr_of_estab','prevailing_wage']].corr().round(3))
for c in ['requires_job_training','full_time_position']: print(df.groupby(c).case_status.apply(lambda s:((s=='Certified').mean().round(3), len(s))))
print(df.groupby('education_of_employee').prevailing_wage.median().round(0))
df["no_of_employees"]=df["no_of_employees"].abs(); df["company_age"]=2016-df["yr_of_estab"]
y=(df.case_status=='Denied').astype(int); X=df.drop(columns=['case_id','case_status','yr_of_estab'])
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=0.2,stratify=y,random_state=42)
num=X.select_dtypes('number').columns.tolist(); cat=[c for c in X.columns if c not in num]
pre=ColumnTransformer([("num",Pipeline([("i",SimpleImputer(strategy="median")),("s",StandardScaler())]),num),("cat",Pipeline([("i",SimpleImputer(strategy="most_frequent")),("o",OneHotEncoder(handle_unknown="ignore"))]),cat)])
m=Pipeline([("prep",pre),("clf",LogisticRegression(max_iter=1000))]).fit(Xtr,ytr); print('template logreg',round(m.score(Xte,yte),4))
pre2=ColumnTransformer([("num",SimpleImputer(strategy="median"),num),("cat",Pipeline([("i",SimpleImputer(strategy="most_frequent")),("o",OneHotEncoder(handle_unknown="ignore"))]),cat)])
r=Pipeline([("prep",pre2),("clf",RandomForestClassifier(random_state=42,n_jobs=-1))]).fit(Xtr,ytr); print('template rf default',round(r.score(Xte,yte),4))
pl=ColumnTransformer([("num",StandardScaler(),num),("cat",OneHotEncoder(handle_unknown="ignore"),cat)])
pt=ColumnTransformer([("num","passthrough",num),("cat",OneHotEncoder(handle_unknown="ignore"),cat)])
models={"baseline":Pipeline([("prep",pt),("clf",DummyClassifier())]),"logistic":Pipeline([("prep",pl),("clf",LogisticRegression(max_iter=1000))]),
"forest":Pipeline([("prep",pt),("clf",RandomForestClassifier(n_estimators=300,min_samples_leaf=5,random_state=42,n_jobs=-1))]),
"boosting":Pipeline([("prep",pt),("clf",HistGradientBoostingClassifier(random_state=42))])}
for n,mm in models.items(): print(n, round(cross_val_score(mm,Xtr,ytr,cv=5,scoring='roc_auc').mean(),3))
X2=X.copy(); X2['train_exp']=X2.requires_job_training+'_'+X2.has_job_experience
X2tr=X2.loc[Xtr.index]; cat2=cat+['train_exp']
pt2=ColumnTransformer([("num","passthrough",num),("cat",OneHotEncoder(handle_unknown="ignore"),cat2)])
print('combined', round(cross_val_score(Pipeline([("prep",pt2),("clf",HistGradientBoostingClassifier(random_state=42))]),X2tr,ytr,cv=5,scoring='roc_auc').mean(),3))
rf=models['forest'].fit(Xtr,ytr); print(pd.Series(rf.named_steps['clf'].feature_importances_,index=rf.named_steps['prep'].get_feature_names_out()).sort_values(ascending=False).head(5).round(3))
c=pd.read_csv('fsds/DATA FILES/Churn_data_cleaned_Classification.csv'); print(c.shape); print(c.columns.tolist()); print(c.dtypes.value_counts()); print(c.isna().sum().sum())
