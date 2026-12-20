# FSDS (Full Stack Data Science) – Mr Omkar: study plan

Sai's notes for working through the FSDS + Gen AI course materials
(`FSDS_Complete_Course_Materials.zip`, 250 files). The raw course files are **not**
committed here; these are study guides built from them.

## The one idea that ties the course together

Every module in the course is one stage of the same pipeline:

```
 Problem → Data → Clean → EDA → Features → Model → Tune → Evaluate → Save → Deploy
           Python  Pandas  Stats  Encoding  ML/DL   CV     Metrics   pickle  Flask/FastAPI
           Numpy           EDA    Scaling                            joblib  Streamlit, Docker
```

The course's own seven steps (from *ML Overview.docx*): 1 read data, 2 clean,
3 EDA (analysis, feature engineering: scaling, transformations, encoding; feature selection),
4 model development, 5 tuning, 6 evaluation, 7 deployment.

## Multi-day plan

| Day | Focus | Course files used | Guide |
|---|---|---|---|
| **1** | **Anatomy of a project**: the whole pipeline once, end to end, on California housing, through to a Docker-deployed API | `ML Python/Linear Regression California hosuing dataset End to End.ipynb`, `ML model development Process.docx`, `ML Overview.docx`, `DOCKER Setup/*`, `ML Python/streamlit_app.py` | [day01-project-anatomy.md](day01-project-anatomy.md) |
| 2 | Data + EDA in depth: categorical/numerical analysis, missing values, encoding, scaling, transformations | `EDA/EDA_Session_1–8`, `Pandas_Df_Analysis.ipynb`, `EDA Assignments/` (telecom churn, loan data) | – |
| 3 | Statistics the project relies on: dispersion, correlation, standardisation, CLT, intervals, hypothesis tests | `STATISTICS/Session 1–12` | – |
| 4 | Regression properly: OLS by hand, cost function, assumptions, R²/adj-R²/AIC/BIC, L1/L2 | `Machine Learning Class Notes/Session_1–9`, `L1 L2 Regularization_dataset.ipynb` | – |
| 5 | Classification project: logistic regression, trees, Gini/entropy, Naive Bayes, SVM, ensembles; classification metrics; hyperparameter tuning | ML notes + `Hyperparameter tuning…`, `Decision Tree`, `Random forest` notebooks, `Churn_data_cleaned_Classification.csv` | – |
| 6 | Unsupervised: K-means, WCSS/silhouette, hierarchical clustering, PCA | `Cluster analysis.ipynb`, `PCA.ipynb`, `Mall_Customers.csv` | – |
| 7 | Deep learning: ANN, activations, vanishing gradients, optimisers, CNN, RNN/LSTM, transfer learning, OpenCV/YOLO | `Deep Learning Class Notes/`, `Deep Learning Python Notes/` | – |
| 8 | Gen AI: LLM access (Groq/Gemini), LangChain prompts, memory, loaders, chunking, embeddings, vector DBs (FAISS/Pinecone/Redis), RAG end to end | `GenAI-LangChain-RAG/`, `Gen AI Assignments/` | – |
| 9 | Ship it: Flask, FastAPI, Streamlit, Docker, Git; then a capstone of your own | `Flask/`, `Streamlit/`, `DOCKER Setup/`, `GitHub/`, `RAG_Docker_Azure_Pipeline.zip` | – |

Python fundamentals (basics, core, OOP, Numpy; 140 practice programs) are reference material:
dip into them when a day needs them rather than studying them on their own.
