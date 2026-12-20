# Data Science & Gen AI: complete course guide

`DS_GenAI_Complete_Course_Guide.pdf` (58 pages): everything in the FSDS + Gen AI course files, plus a full
SQL module and Power BI / Tableau, with worked maths (every number checked in Python) and code.

Rebuild from `src/`:

    pandoc 00_intro_python.md 02_statistics.md 03_sql_eda_viz.md 06_ml.md 07_deploy.md 09_genai.md \
      -s --mathml --toc --toc-depth=2 --highlight-style=pygments -c style.css --embed-resources -o guide.html
    node topdf.js $PWD/guide.html $PWD/guide.pdf     # needs playwright
