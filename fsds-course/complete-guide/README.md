# Data Science & Gen AI: complete course guide (expanded edition)

`DS_GenAI_Complete_Course_Guide.pdf` (117 pages) covers everything in the FSDS + Gen AI course files, plus a full
SQL module and Power BI / Tableau. Each part has:

- a **Key terms** box defining every new word;
- worked maths, step by step (every number checked in Python);
- code followed by a **Line by line** explanation;
- **▶ Watch** boxes recommending videos for each section.

It ends with a project checklist, an algorithm chooser, a formula sheet, 20 interview questions, a
ten-video viewing order and an A–Z glossary.

Rebuild from `src/`:

    pandoc 00_intro.md 01_python.md 02_statistics.md 03_sql.md 04_eda.md 05_viz.md 06_ml.md 07_deploy.md 08_dl.md 09_genai.md \
      -s --mathml --toc --toc-depth=2 --highlight-style=pygments -c style.css --embed-resources --metadata lang=en -o guide.html
    node topdf.js $PWD/guide.html $PWD/guide.pdf     # needs playwright
