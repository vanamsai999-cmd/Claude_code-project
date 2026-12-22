---
title: "Data Science & Generative AI: The Complete Course Guide"
subtitle: "Expanded edition: every formula worked by hand, every piece of code explained line by line, every term defined, and videos to watch for each section"
author: "Study guide for Sai Vanam · FSDS + Gen AI course (Mr Omkar, NareshIT), plus SQL, Power BI and Tableau"
date: "December 2026"
---

# How to use this guide {.unnumbered}

This is the **expanded edition**. Every section now has five parts:

1. **Key terms**: a box at the start of each subsection that defines its new words *before* you meet them.
2. **Idea**: what the method is, why it exists, and when to use it.
3. **Maths**: every formula with a small example worked **by hand, step by step**. Every number was checked by running it in Python.
4. **Code + "Line by line"**: the Python (or SQL / DAX) you would write, followed by an explanation of **what every line does and why**.
5. **▶ Watch**: a short list of videos for that section, in the order to watch them.

> **About the videos.** All recommendations are well-known, free resources: StatQuest (Josh Starmer), 3Blue1Brown, Andrew Ng / DeepLearning.AI, Harvard CS50, Corey Schafer, Keith Galli, Alex The Analyst, freeCodeCamp, Andrej Karpathy, TechWorld with Nana and others. Search the **exact title** on YouTube, or on the named site. I couldn't open YouTube to check links from where this guide was made, so titles are given instead of URLs. If a title has changed slightly, searching the channel name plus the topic will find it.

> **How to study each section (about 45–60 minutes).** (1) Read the key terms. (2) Watch the first video at 1.25×. (3) Work through the hand calculation *with a pen* before reading the answer. (4) Type the code into Colab yourself and read the line-by-line notes as you go. (5) Close the guide and explain the idea out loud in three sentences.

> **Where an example comes from.** Wherever possible the worked examples are the *same ones used in class*: the Hours–Grade OLS table, the "buys a computer" Gini table, the illness AdaBoost table, the salary gradient-boost table, the 4.30 customer-service z-test, and so on. Where the class notes had an arithmetic slip, this guide gives the corrected value and says so.

## Checklist: is everything covered? {.unnumbered}

| Area | In your course files? | In this guide |
|---|---|---|
| **SQL**: collecting and managing data from databases | *Partly*: SQL Server installation, a SQLite session, and an LLM text-to-SQL app. No full SQL module. | **Part 3**: a full SQL course, every query run with its real output shown |
| **Data analysis**: cleaning, analysing, understanding data | **Yes**: Statistics sessions 1–12, EDA sessions 1–8 | **Parts 2 and 4** |
| **Data visualisation**: Power BI / Tableau | *Partly*: matplotlib/seaborn only. **No Power BI or Tableau.** | **Part 5**: matplotlib/seaborn, Power BI (Power Query, modelling, DAX), Tableau (calculations, LODs, dashboards) |
| **Machine learning, deep learning, LLMs** | **Yes** | **Parts 6–9** |

## The data science project life cycle (the course's six steps) {.unnumbered}

Mr Omkar starts almost every ML note with these six steps. Every part of this guide fits into one of them.

| Step | What happens | Guide part |
|---|---|---|
| 1. Read the data | CSV/Excel, SQL database, GitHub, APIs | 3, 4 |
| 2. Pre-process (EDA) | Clean, impute, encode, scale, transform, select features | 2, 4 |
| 3. Model development | Choose and train an algorithm | 6, 8, 9 |
| 4. Model evaluation | Regression and classification metrics | 6 |
| 5. Hyperparameter tuning | Grid/random search, cross-validation | 6 |
| 6. Deployment | Pickle → Flask/FastAPI → Streamlit → Docker → cloud | 7 |

::: watch
**▶ Watch first (the big picture, about 1.5 hours in total)**

- *"Machine Learning Fundamentals: Bias and Variance"* and *"A Gentle Introduction to Machine Learning"*, by StatQuest (Josh Starmer). Short, clear introductions to what ML is.
- *"How to Start a Data Science Project"* type talks by **Ken Jee** (search: Ken Jee data science project). How real projects are scoped.
- *"Intro to Large Language Models"* by **Andrej Karpathy** (1 hour). Where Gen AI fits.
:::
