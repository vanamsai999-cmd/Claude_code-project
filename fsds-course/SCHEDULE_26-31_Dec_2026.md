---
title: "Study Schedule: Saturday 26 to Thursday 31 December 2026"
subtitle: "Data Science & Gen AI, Made Simple (one guide day per day) + 9 mock papers (Mocks 1–3 for MATH6310, MATH6321, MATH6342)"
---

This replaces the 22–27 December schedule. It starts again from the beginning, so nothing from the old plan is assumed.

**What you need open each day**

- `fsds-course/easy-guide/DS-GenAI-Made-Simple-Guide.pdf`: the guide. Do every ✎ Practice box.
- `fsds-course/easy-guide/DS-GenAI-Made-Simple-Answers.pdf`: mark each Practice box straight after you do it (answer **A3.2** goes with Practice 3.2).
- `maths-modules/mock-papers/`: the papers. Do each one under exam conditions (closed book, timed), *then* open its `-solutions` PDF.
- Google Colab (colab.research.google.com) for all the code, and the course data files (`Visadataset.csv` etc.) uploaded to Colab.

## The daily template

| Time | Block | What to do |
|---|---|---|
| 09:30–11:30 | **DS block 1** | The first half of the day's guide sections, with their Practice boxes |
| 11:30–11:45 | Break | |
| 11:45–13:15 | **Paper A** | A mock paper, timed (the real exams are 2 hours; these 90 minutes are a push, so leave unfinished parts and come back to them) |
| 13:15–13:45 | Mark Paper A | Mark with the solutions. Write down **every** mark you dropped and why |
| 13:45–14:30 | Lunch | |
| 14:30–16:30 | **DS block 2** | The second half of the day's guide sections |
| 16:30–16:45 | Break | |
| 16:45–18:15 | **Paper B** | Second paper, timed |
| 18:15–18:45 | Mark Paper B | Mark it, and add your weak topics to the tracker at the end |

If a paper runs over, finish the last question the next morning instead of cutting a DS block. The papers that matter most are the ones you mark properly.

---

## Day 1: Saturday 26 December (guide Day 1)

| Time | Task |
|---|---|
| 09:30–11:30 | **Start here** (set up Colab) · **§1.1** What a data science project is · **§1.2** Your toolkit, and **set up SQL** (see the SQL box below) |
| 11:45–13:15 | **MATH6310 Mock 1** (metrics $d/(1+d)$, $d_{TGV}$, countability, sup/inf, open sets, contraction mapping, sequential compactness) |
| 13:15–13:45 | Mark MATH6310 Mock 1 |
| 14:30–16:30 | **§1.3** Python basics · **§1.4** NumPy · **§1.5** pandas (load `Visadataset.csv` and answer the Practice questions) |
| 16:45–18:15 | *No second paper today.* Re-do any MATH6310 Mock 1 question you scored under half on, without looking. Then skim the Sections 0–2 notes. |
| 18:15–18:45 | Fill in the tracker |

::: terms
**SQL: what to download (do this in the §1.2 slot)**

1. **Nothing (start here):** SQLite is built into Python, so it works in Colab straight away. `import sqlite3` and go. This is what the course's `Sqlite_Session` notebook uses.
2. **DB Browser for SQLite (recommended desktop app, free):** download from **sqlitebrowser.org/dl/**. Windows: the "Standard installer for 64-bit Windows". Mac: the `.dmg`. Use it to open `.db` files, look at tables and run queries in the "Execute SQL" tab.
3. **Microsoft SQL Server (only if the course or a job asks for it; Windows):** install **SQL Server 2022 Express** (or Developer) from Microsoft's SQL Server downloads page, then **SQL Server Management Studio (SSMS)** from learn.microsoft.com. Connect to `localhost\SQLEXPRESS` with Windows Authentication. This is what the course's `SQL_Server_Installation.docx` sheet describes.
4. **Practice site (no install):** SQLBolt (sqlbolt.com), lessons 1–4.
:::

## Day 2: Sunday 27 December (guide Day 2)

| Time | Task |
|---|---|
| 09:30–11:30 | **§2.1** Centre and spread · **§2.2** Normal curve and z-scores · **§2.3** CLT and confidence intervals |
| 11:45–13:15 | **MATH6321 Mock 1** (Vigenère, IoC, Enigma count, LFSR, DH, RSA, El-Gamal, Fermat, BSGS, knapsack, noisy scheme) |
| 13:15–13:45 | Mark MATH6321 Mock 1 |
| 14:30–16:30 | **§2.4** Hypothesis tests · **§2.5** Correlation · **§2.6–2.7** SQL: build the shop database and run every query |
| 16:45–18:15 | **MATH6342 Mock 1** (companion matrix, $\exp(tA)$, Cayley–Hamilton, Laplace, convolution, realisation, BIBO, Youla) |
| 18:15–18:45 | Mark MATH6342 Mock 1 |

## Day 3: Monday 28 December (guide Day 3)

| Time | Task |
|---|---|
| 09:30–11:30 | **§3.1** The data audit · **§3.2** Cleaning · **§3.3** Exploring (EDA) on the visa data |
| 11:45–13:15 | **MATH6310 Mock 2** (norms, Hamming, $d(x,A)$, countability of $\mathbb Q$, diagonal argument, open/closed sets, Cantor intersection, Cantor set) |
| 13:15–13:45 | Mark MATH6310 Mock 2 |
| 14:30–16:30 | **§3.4** Preparing data (pipelines, leakage) · **§3.5** Charts · **§3.6** Power BI · **§3.7** Reporting |
| 16:45–18:15 | **MATH6321 Mock 2** (Caesar, substitution, RSA 247, knapsack, noisy scheme $p = 211$) |
| 18:15–18:45 | Mark MATH6321 Mock 2 |

## Day 4: Tuesday 29 December (guide Day 4)

| Time | Task |
|---|---|
| 09:30–11:30 | **§4.1** What ML is · **§4.2** Linear regression · **§4.3** Overfitting and cross-validation · **§4.4** Logistic regression |
| 11:45–13:15 | **MATH6342 Mock 2** (Jordan form, Lyapunov, Heaviside, cubic stability, PI control, Youla for $1/(s-2)$) |
| 13:15–13:45 | Mark MATH6342 Mock 2 |
| 14:30–16:30 | **§4.5** Confusion matrix and metrics · **§4.6** Trees, forests, boosting · **§4.7** Tuning · **§4.8** Clustering and PCA |
| 16:45–18:15 | **MATH6310 Mock 3** (product metric, balls, diameter, Lipschitz/Cauchy, countable unions, closure and $d(x,A)$, subspaces, completeness, compactness) |
| 18:15–18:45 | Mark MATH6310 Mock 3 |

## Day 5: Wednesday 30 December (guide Day 5)

| Time | Task |
|---|---|
| 09:30–11:30 | **§5.1** Neural networks · **§5.2** How LLMs work · **§5.3** Embeddings · **§5.4** Prompting (set up your Groq key in Colab Secrets) |
| 11:45–13:15 | **MATH6321 Mock 3** (Kasiski, OTP reuse, LFSR taps, El-Gamal signature, shared-prime RSA, Pollard rho, Dixon, index calculus, knapsack, Gauss reduction) |
| 13:15–13:45 | Mark MATH6321 Mock 3 |
| 14:30–16:30 | **§5.5** RAG · **§5.6** Agents and text-to-SQL · **§5.7** Deployment (Streamlit/FastAPI) |
| 16:45–18:15 | **MATH6342 Mock 3** (resolvent, Jordan exponential, variation of constants, Lyapunov equation, resonance, delay, Nyquist, PID, internal stability, Youla) |
| 18:15–18:45 | Mark MATH6342 Mock 3 |

## Day 6: Thursday 31 December (guide Day 6, the project day)

| Time | Task |
|---|---|
| 09:30–11:30 | **§6.1** The 12-step playbook · **§6.2** The visa project, start to finish: type every cell yourself in Colab |
| 11:45–13:45 | **§6.3** Write the one-page report for the visa project |
| 13:45–14:30 | Lunch |
| 14:30–15:30 | **§6.4** Self-test (20 questions), then mark it |
| 15:30–17:30 | **Maths repair:** use the tracker to pick your three weakest topics (one per module). Redo those questions from the mocks with the solutions closed, then check |
| 17:30–18:00 | **§6.5** Next steps; plan January |

No new papers today: the aim is to finish the project and fix weak spots.

---

## Progress tracker

Tick each item when done, and give each paper a score out of 100.

| Day | Guide sections done | Paper A (score) | Paper B (score) | Weak topics to revisit |
|---|---|---|---|---|
| Sat 26 | §1.1 ☐ §1.2 ☐ §1.3 ☐ §1.4 ☐ §1.5 ☐ | 6310 M1: ___ | (redo) | |
| Sun 27 | §2.1 ☐ §2.2 ☐ §2.3 ☐ §2.4 ☐ §2.5 ☐ §2.6 ☐ §2.7 ☐ | 6321 M1: ___ | 6342 M1: ___ | |
| Mon 28 | §3.1 ☐ §3.2 ☐ §3.3 ☐ §3.4 ☐ §3.5 ☐ §3.6 ☐ §3.7 ☐ | 6310 M2: ___ | 6321 M2: ___ | |
| Tue 29 | §4.1 ☐ §4.2 ☐ §4.3 ☐ §4.4 ☐ §4.5 ☐ §4.6 ☐ §4.7 ☐ §4.8 ☐ | 6342 M2: ___ | 6310 M3: ___ | |
| Wed 30 | §5.1 ☐ §5.2 ☐ §5.3 ☐ §5.4 ☐ §5.5 ☐ §5.6 ☐ §5.7 ☐ | 6321 M3: ___ | 6342 M3: ___ | |
| Thu 31 | §6.1 ☐ §6.2 ☐ §6.3 ☐ §6.4 ☐ §6.5 ☐ | (project) | (repair) | |

**Tips**

- Do the Practice boxes *before* reading on. If you get one wrong, re-read the green "In plain English" box first: that's usually where the misunderstanding is.
- In the papers, show all working. For MATH6321, a correct method with an arithmetic slip still earns most of the marks.
- If you fall behind, drop the second half of a DS block rather than a paper. Each guide day's first half covers the core ideas.
