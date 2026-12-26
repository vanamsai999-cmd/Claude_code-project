---
title: "Data Science & Gen AI, Made Simple"
subtitle: "A six-day guide from zero to doing a full data science project: plain English first, then the maths, then the code, with practice after every section"
author: "Study guide for Sai Vanam · FSDS + Gen AI course (Mr Omkar, NareshIT), with extra material from the sources listed at the end"
date: "26 to 31 December 2026"
---

# Start here {.unnumbered}

This guide is a fresh start. It assumes nothing. Every section is written in the same order:

1. **Key terms**: the new words for that section, defined before you meet them.
2. **In plain English**: a green box that says what the idea *is* in one or two sentences, usually with an everyday comparison.
3. **The details**: the explanation, then a small worked example with every step of the maths shown, then the code with a line-by-line explanation.
4. **✎ Practice**: a purple box of questions to answer before you move on. Some are coding tasks (do them in Google Colab) and some are pen-and-paper maths. Mark them with the separate **answers PDF**: the answer to Practice 3.2 is labelled **A3.2**.
5. **▶ Watch / read**: an orange box with one or two of the best free resources if you want the idea explained a second way.

::: idea
**In plain English.** Data science is answering questions with data. You take a question ("which visa applications get approved?"), find data that can answer it, clean it, look at it, build a model if you need to predict something, and then explain what you found to someone who has to make a decision.
:::

## The six-day plan {.unnumbered}

| Day | Date | What you learn | Why it matters for a project |
|---|---|---|---|
| **1** | Sat 26 Dec | How a project works, your tools (including SQL set-up), Python, NumPy, pandas | You can load any dataset and ask it questions |
| **2** | Sun 27 Dec | The statistics you actually use, and SQL | You can summarise data, test whether a difference is real, and pull data from a database |
| **3** | Mon 28 Dec | Cleaning, EDA, preparing data for models, charts, dashboards, **reporting** | You can turn messy data into findings and present them |
| **4** | Tue 29 Dec | Machine learning: regression, classification, metrics, trees and forests, tuning, clustering | You can build and fairly judge a predictive model |
| **5** | Wed 30 Dec | Neural networks, how LLMs work, embeddings, prompting, RAG, agents, deployment | You can build a Gen AI app and put a model online |
| **6** | Thu 31 Dec | A complete project from question to report, and a playbook for any new project | You can do a project on your own |

**How to study a section (about 30–45 minutes each).** Read the key terms, then the plain-English box. Work the example *with a pen* before reading the answer. Type the code into Colab yourself (don't copy-paste: typing is how you learn it). Do the Practice without looking back, then mark it.

**Setting up Colab once.** Go to `colab.research.google.com`, click **New notebook**, and you have Python with pandas, NumPy, scikit-learn, matplotlib and seaborn already installed. To use a course file (for example `Visadataset.csv`), click the folder icon on the left, then the upload icon, and upload it. Uploaded files disappear when the session ends, so keep your copies in Google Drive.

**One running example.** Most of the guide uses the course's **visa dataset** (`DATA FILES/Visadataset.csv`, 25,480 US work-visa applications). The question is: *can we predict whether an application will be Certified or Denied, and what drives the decision?* By Day 6 you will have answered it completely.
