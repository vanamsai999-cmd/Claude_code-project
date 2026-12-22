# Study schedule: Tuesday 22 to Sunday 27 December 2026

Every day has two parts:

- **Data Science & Gen AI:** two 2-hour blocks working through the expanded guide.
  After **every subsection** there is a ✎ **Practice** box with coding or maths tasks. Do them before moving on, then
  check them against the separate **answers** PDF (`complete-guide/DS_GenAI_Practice_Answers.pdf`).
- **Maths:** one mock paper per module per day (MATH6310, MATH6321, MATH6342), so three papers a day.
  Each paper is in `maths-modules/mock-papers/`.

Tuesday starts at **10:00**. Wednesday to Sunday start at **9:30**.

## How each block works

| Block | What to do |
|---|---|
| **DS block (2 h)** | For each subsection: read the Key terms → read the section and type out its code in Colab → do the ✎ Practice tasks *without looking back* → mark them with the answers PDF → watch the ▶ video if anything was unclear (in the evening, not during the block). |
| **Mock paper (90 min)** | Exam conditions: no notes, calculator allowed, phone away. The papers are written for 2 hours, so 90 minutes trains speed. Anything unfinished: carry on for up to 15 extra minutes **in a different colour pen**, so you can see what you'd have lost under time pressure. |
| **Marking (30 min)** | Mark against the solutions file. Write a one-line "why I lost marks" note next to each lost mark, and add any definition or theorem you got wrong to a flashcard list. |
| **Recap (30 min)** | Redo every Practice task you got wrong today, then read your flashcards. |

## The daily timetable

The slots are the same every day. Only the start time on Tuesday is shifted 30 minutes later.

| Wed–Sun | Tue 22 | Activity |
|---|---|---|
| 09:30–11:30 | 10:00–12:00 | **DS block 1** |
| 11:30–11:45 | 12:00–12:15 | Break |
| 11:45–13:15 | 12:15–13:45 | **Mock paper A** (90 min) |
| 13:15–14:00 | 13:45–14:30 | Lunch |
| 14:00–14:30 | 14:30–15:00 | Mark paper A |
| 14:30–16:30 | 15:00–17:00 | **DS block 2** |
| 16:30–16:45 | 17:00–17:15 | Break |
| 16:45–18:15 | 17:15–18:45 | **Mock paper B** (90 min) |
| 18:15–18:45 | 18:45–19:15 | Mark paper B |
| 18:45–19:30 | 19:15–20:00 | Dinner |
| 19:30–21:00 | 20:00–21:30 | **Mock paper C** (90 min) |
| 21:00–21:30 | 21:30–22:00 | Mark paper C |
| 21:30–22:00 | 22:00–22:30 | Recap: redo wrong Practice tasks, flashcards, ▶ one video |

The papers rotate order each day, so no module is always last when you're tired.

## Day by day

### Tuesday 22 December (start 10:00): Python and descriptive statistics

| Slot | Content |
|---|---|
| DS block 1 | **Part 1: Python foundations.** §1.1 Variables and types → §1.2 Operators and loops → §1.3 Functions → §1.4 Strings, lists and dicts → §1.5 Errors → §1.6 OOP → §1.7 NumPy, with the Practice after each |
| Paper A | **MATH6310 Mock 1** (metrics, countability, topology, completeness) |
| DS block 2 | **Part 2: Statistics.** §2.1 Data types → §2.2 Representing data → §2.3 Central tendency → §2.4 Dispersion → §2.5 Empirical rule and Chebyshev → §2.6 Percentiles, IQR and outliers |
| Paper B | **MATH6321 Mock 1** |
| Paper C | **MATH6342 Mock 1** |

### Wednesday 23 December: inferential statistics and SQL

| Slot | Content |
|---|---|
| DS block 1 | §2.7 Covariance and correlation → §2.8 Standardisation → §2.9 CLT → §2.10 Confidence intervals → §2.11 Hypothesis testing → **§2.12 Probability distributions** (new) → **§2.13 t, χ² and ANOVA tests** (new) |
| Paper A | **MATH6321 Mock 2** |
| DS block 2 | **Part 3: SQL.** §3.1–§3.9 (SELECT, GROUP BY/HAVING, JOINs, CTEs, window functions, SQL from Python). Run every query in the sqlite notebook. |
| Paper B | **MATH6342 Mock 2** |
| Paper C | **MATH6310 Mock 2** |

### Thursday 24 December: data analysis (EDA) and visualisation

| Slot | Content |
|---|---|
| DS block 1 | **Part 4: EDA.** §4.1 Audit → §4.2 Univariate → §4.3 Bivariate → §4.4 Missing values → §4.5 Encoding → §4.6 Scaling and transforms → §4.7 Leak-free pipeline → **§4.8 pandas power tools** (merge, groupby, pivot, dates; new) |
| Paper A | **MATH6342 Mock 3** |
| DS block 2 | **Part 5: Visualisation.** §5.1 Choosing charts → §5.2 matplotlib/seaborn → §5.3 Power BI and DAX → §5.4 Tableau |
| Paper B | **MATH6310 Mock 3** |
| Paper C | **MATH6321 Mock 3** |

### Friday 25 December (Christmas Day): machine learning I

If you take the afternoon off for Christmas, keep DS block 1 and Paper A, and move Papers B and C to Sunday evening or after the 27th.

| Slot | Content |
|---|---|
| DS block 1 | **Part 6:** §6.1 Overview → §6.2 Linear regression (derivation, assumptions, VIF, regularisation) → §6.3 Bias–variance |
| Paper A | **MATH6310 Mock 4** |
| DS block 2 | §6.4 Logistic regression → §6.5 Classification metrics → §6.6 KNN → §6.7 Naive Bayes |
| Paper B | **MATH6321 Mock 4** |
| Paper C | **MATH6342 Mock 4** |

### Saturday 26 December: machine learning II and deployment

| Slot | Content |
|---|---|
| DS block 1 | §6.8 Decision trees → §6.9 Ensembles → §6.10 SVM → §6.11 Tuning → §6.12 Clustering → §6.13 PCA → **§6.14 Imbalanced data and interpretability** (new) |
| Paper A | **MATH6321 Mock 5** |
| DS block 2 | **Part 7: Deployment.** §7.1 joblib → §7.2 Flask → §7.3 FastAPI → §7.4 Streamlit → §7.5 Docker → §7.6 Git → §7.7 MLOps |
| Paper B | **MATH6342 Mock 5** |
| Paper C | **MATH6310 Mock 5** |

### Sunday 27 December: deep learning, Gen AI, and the full review

| Slot | Content |
|---|---|
| DS block 1 | **Part 8: Deep learning.** §8.1 ANN and backprop → §8.2 Activations → §8.3 Optimisers → §8.4 Softmax and CE → §8.5 CNN → §8.6 RNN/LSTM |
| Paper A | **MATH6342 Mock 6** |
| DS block 2 | **Part 9: Gen AI.** §9.1 Transformers → §9.2 Embeddings → §9.3 Vector DBs → §9.4 LLM APIs and LangChain → §9.5 RAG → §9.6 Text-to-SQL → §9.7 Agents. Then **Part 10**: answer the 20 interview questions out loud. |
| Paper B | **MATH6310 Mock 6** |
| Paper C | **MATH6321 Mock 6** |

## Progress tracker

Tick each item off as you go. Write your score for each mock paper.

| Day | DS sections done | 6310 | 6321 | 6342 |
|---|---|---|---|---|
| Tue 22 | Part 1 ☐ §2.1–2.6 ☐ | Mock 1: __/100 | Mock 1: __/100 | Mock 1: __/100 |
| Wed 23 | §2.7–2.13 ☐ Part 3 ☐ | Mock 2: __/100 | Mock 2: __/100 | Mock 2: __/100 |
| Thu 24 | Part 4 ☐ Part 5 ☐ | Mock 3: __/100 | Mock 3: __/100 | Mock 3: __/100 |
| Fri 25 | §6.1–6.7 ☐ | Mock 4: __/100 | Mock 4: __/100 | Mock 4: __/100 |
| Sat 26 | §6.8–6.14 ☐ Part 7 ☐ | Mock 5: __/100 | Mock 5: __/100 | Mock 5: __/100 |
| Sun 27 | Part 8 ☐ Part 9 ☐ Part 10 ☐ | Mock 6: __/100 | Mock 6: __/100 | Mock 6: __/100 |
