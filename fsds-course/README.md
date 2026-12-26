# FSDS + Gen AI: 5-day plan to handle any data science / AI project

Sai's study guides for the FSDS + Gen AI course (Mr Omkar), built from
`FSDS_Complete_Course_Materials.zip` (250 files; raw files not committed), **plus the extra
skills the course doesn't cover but real projects need** (marked ➕).

Each day also includes **one mock paper per maths module** (MATH6310, MATH6321, MATH6342):
see `maths-modules/mock-papers/`.

## ★ Start here (26–31 December 2026)

- **[easy-guide/DS-GenAI-Made-Simple-Guide.pdf](easy-guide/DS-GenAI-Made-Simple-Guide.pdf)**: the new, easier six-day guide
  (plain-English boxes, worked maths, explained code, ✎ Practice after every section, SQL set-up in §1.2).
  Answers: [easy-guide/DS-GenAI-Made-Simple-Answers.pdf](easy-guide/DS-GenAI-Made-Simple-Answers.pdf). Sources in `easy-guide/src/`.
- **[SCHEDULE_26-31_Dec_2026.pdf](SCHEDULE_26-31_Dec_2026.pdf)**: the daily timetable: 5 study days (take Sat 26 or Sun 27 off), with Mocks 1–3 for each maths module.
- The older material below (`complete-guide/`, `day01-*`) is still useful as a deeper reference.

## The pipeline every project follows

```
Frame → Get data → Clean → EDA → Features → Model → Validate/tune → Evaluate → Ship → Monitor
```

If you can say what you'd do at each arrow for a new dataset, you can handle the project.
That's what the five days build.

## Daily routine (about 8–9 hours)

| Block | Time | What |
|---|---|---|
| Morning | 2 h | Maths mock paper 1 of the day (exam conditions) + 30 min marking with the solutions |
| Late morning | 2.5 h | Data science guide for the day: read, then run the course notebooks it points to |
| Afternoon | 2 h | Maths mock paper 2 + marking |
| Late afternoon | 1.5 h | Data science: the day's mini-project / self-check questions |
| Evening | 2 h | Maths mock paper 3 + marking (or split across the day if three papers is too much) |

Rotate the order of the modules each day so no module is always done tired.

## The five days

### Day 1: The project skeleton, data and EDA
- [day01-project-anatomy.md](day01-project-anatomy.md): one full project, California housing, data → Docker
- [day01b-data-eda-statistics.md](day01b-data-eda-statistics.md): pandas, cleaning, EDA, encoding,
  scaling, transformations, missing values, the statistics behind them; ➕ SQL, leakage, pipelines
- Course files: `EDA/`, `STATISTICS/`, `Numpy/`, `EDA Assignments/`, Python notes as reference

### Day 2: Supervised machine learning
- Regression: OLS by hand, cost function, assumptions, R²/adj-R²/AIC/BIC, Lasso/Ridge
- Classification: logistic regression, Naive Bayes, decision trees (Gini/entropy), SVM, random
  forest, AdaBoost/gradient boosting; confusion matrix, precision/recall/F1, ROC-AUC
- Bias–variance, hyperparameter tuning; ➕ cross-validation done right, imbalanced classes,
  feature engineering, XGBoost/LightGBM, SHAP/feature importance, a baseline-first habit
- Course files: `Machine Learning Class Notes/`, `ML Python/` notebooks, churn and visa datasets

### Day 3: Unsupervised learning and deep learning
- K-means, WCSS/elbow, silhouette, hierarchical clustering, PCA (eigenvalues)
- ANN, activations, vanishing gradients, loss functions (cross-entropy, softmax), gradient
  descent variants, optimisers, batch norm, parameter counting
- CNN, transfer learning, RNN/LSTM, OpenCV, YOLO; ➕ regularisation (dropout, early stopping),
  ➕ time-series basics
- Course files: `Deep Learning Class Notes/`, `Deep Learning Python Notes/`, cluster/PCA notebooks

### Day 4: Generative AI and LLM applications
- Transformers ("Attention is all you need"), tokens, embeddings
- Calling LLMs (Groq, Gemini), prompt templates, output parsers, memory, document loaders,
  chunking, vector stores (FAISS flat vs HNSW, Pinecone, Redis), RAG end to end, Text-to-SQL app
- ➕ RAG evaluation, hallucination control, agents and tool use, cost/latency, guardrails
- Course files: `GenAI-LangChain-RAG/`, `Gen AI Assignments/`

### Day 5: Shipping and the full-project playbook
- Flask, FastAPI, Streamlit, Docker, Git/GitHub Actions
- ➕ SQL for analysts, experiment tracking, model monitoring/drift, A/B testing, ethics/fairness
- **The playbook:** a one-page checklist for any new DS/AI project + a capstone walk-through
- Course files: `Flask/`, `Streamlit/`, `DOCKER Setup/`, `GitHub/`, `RAG_Docker_Azure_Pipeline.zip`,
  `Mock Interview/`

## Status

| Day | DS guides | Mock papers |
|---|---|---|
| 1 | written | MATH6310, MATH6321, MATH6342 paper 1 |
| 2–5 | to write each day | papers 2–5 |
