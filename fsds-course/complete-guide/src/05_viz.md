# Part 5: Data visualisation: Python, Power BI and Tableau

*Your course covers matplotlib/seaborn inside the EDA notebooks. Power BI and Tableau are not in the files, so they are covered in full here.*


## 5.1 Choosing the right chart

::: terms
**Key terms for §5.1**

| Term | Meaning |
|---|---|
| **Relationship / cardinality** | A link between two tables on a key; "one-to-many" (1:\*) means one dimension row matches many fact rows. |
:::


| Question you're answering | Chart |
|---|---|
| Compare categories | bar (horizontal if the labels are long); sort it |
| Change over time | line; area for cumulative totals |
| Distribution of one variable | histogram, KDE, box or violin plot |
| Relationship between two numbers | scatter (+ trend line); bubble for a third variable |
| Part of a whole | stacked bar, or a pie/donut only for ≤ 5 slices |
| Correlation matrix | heatmap |
| Geography | filled map (choropleth), point map |
| One headline number | card / big number, with a comparison to target or to last year |

**Design rules** (from Cole Nussbaumer Knaflic's *Storytelling with Data*):

1. Have **one message per chart**.
2. Use a title that **states the insight** ("Sales fell 12% in Q3 after the price rise"), not just the topic ("Sales by quarter").
3. Remove **chart junk**: 3D effects, heavy gridlines, borders, unnecessary legends.
4. Use **colour only to highlight** what matters; make everything else grey.
5. **Start bar axes at zero**; truncated bars exaggerate differences.
6. **Label directly** on the lines or bars instead of using a legend where possible.

::: practice
**✎ Practice 5.1: choosing charts** (answers: A5.1)

1. Name the best chart for:
   - **(a)** monthly revenue over 3 years;
   - **(b)** the share of 3 payment methods;
   - **(c)** the distribution of house prices;
   - **(d)** the relationship between engine size and fuel efficiency, by fuel type;
   - **(e)** sales by 25 product categories;
   - **(f)** one KPI for the board.
2. Rewrite these topic titles as insight titles: "Revenue by month", "Certification rate by education".
3. A bar chart of profits starts its y-axis at £900k, so that £950k looks twice as big as £925k. What is wrong, and how do you fix it?
4. List four things you would remove or change in a 3-D exploded pie chart with 9 slices and a legend.
:::

## 5.2 matplotlib and seaborn

::: terms
**Key terms for §5.2**

| Term | Meaning |
|---|---|
| **Figure / axes (matplotlib)** | The figure is the whole canvas; an axes is one plot panel inside it (with its own x and y axis). |
:::


```python
import matplotlib.pyplot as plt, seaborn as sns
df = sns.load_dataset("tips")

fig, axes = plt.subplots(2, 2, figsize=(11, 8))
sns.histplot(df["total_bill"], kde=True, ax=axes[0, 0]).set_title("Distribution of bill")
sns.boxplot(data=df, x="day", y="total_bill", ax=axes[0, 1]).set_title("Bill by day")
sns.scatterplot(data=df, x="total_bill", y="tip", hue="time", ax=axes[1, 0])
sns.barplot(data=df, x="day", y="tip", estimator="mean", errorbar=None, ax=axes[1, 1])
plt.tight_layout(); plt.savefig("eda.png", dpi=150)

fig, ax = plt.subplots()
ax.plot([1, 2, 3], [2, 4, 3], marker="o", label="sales")
ax.set(xlabel="Quarter", ylabel="£m", title="Sales peaked in Q2"); ax.legend()
```

**Line by line**

- `sns.load_dataset("tips")` loads a small built-in example dataset (restaurant bills and tips).
- `plt.subplots(2, 2, figsize=(11, 8))` creates a 2×2 grid of panels. `axes[0, 0]` is the top-left panel and `axes[1, 1]` the bottom-right.
- `sns.histplot(…, kde=True, ax=…)`: a histogram plus a smooth density curve. `.set_title(…)` sets the panel's title (seaborn returns the axes, so methods can be chained).
- `sns.boxplot(data=df, x="day", y="total_bill")`: one box per day, to compare distributions across a category.
- `sns.scatterplot(…, hue="time")`: points coloured by Lunch/Dinner. `hue` adds a third (categorical) variable through colour.
- `sns.barplot(…, estimator="mean", errorbar=None)`: bar height is the mean tip per day. `errorbar=None` hides the confidence-interval whiskers.
- `plt.tight_layout()` stops titles and labels overlapping. `plt.savefig("eda.png", dpi=150)` saves the figure at 150 dots per inch, which is fine for reports.
- In the **object-oriented API**, `fig, ax = plt.subplots()` gives one panel. `ax.plot(x, y, marker="o", label="sales")` draws a line with dot markers. `ax.set(...)` sets several properties at once. `ax.legend()` shows the labels.

Interactive charts: `import plotly.express as px; px.scatter(df, x="total_bill", y="tip", color="time")` gives hover, zoom and pan for free, and works inside Streamlit dashboards (Part 7).

::: practice
**✎ Practice 5.2: matplotlib and seaborn** (answers: A5.2)

Use `tips = sns.load_dataset("tips")`.

1. Add `tip_pct = tip / total_bill * 100`. What are its mean and median? Plot its histogram with a KDE, plus a vertical line at the median (`ax.axvline`).
2. Compute the mean tip by day, and plot it as a bar chart with the values written on the bars (`ax.bar_label`). Which day has the highest mean tip?
3. Draw a scatter plot of `total_bill` against `tip`, coloured by `time`, with a regression line (`sns.regplot` or `sns.lmplot`). What is the correlation?
4. Make a 1×2 figure: on the left, the count of meals by `time`; on the right, a box plot of `tip_pct` by `smoker`. Give each panel an insight title. Save it at 150 dpi.
5. Using the shop data, draw a line chart of monthly revenue with markers, and label the peak month directly with `ax.annotate`.
:::

## 5.3 Power BI

::: terms
**Key terms for §5.3**

| Term | Meaning |
|---|---|
| **BI (Business Intelligence)** | The tools and practice of turning data into reports and dashboards for decisions (Power BI, Tableau, Looker). |
| **Power Query / M** | Power BI's data-cleaning tool and the language it records each step in. |
| **Data model** | The tables in a BI file and the relationships between them. |
| **Fact table** | A table of events or transactions, with numeric measures (sales lines). Many rows. |
| **Dimension table** | A table of descriptive attributes used to slice the facts (date, product, customer). Fewer rows. |
| **Star schema** | One fact table in the centre, linked to dimension tables around it by keys. |
| **DAX** | Data Analysis Expressions: Power BI's formula language for columns and measures. |
| **Calculated column** | A DAX column computed row by row and stored in the table. |
| **Measure** | A DAX formula evaluated on the fly, for whatever filters are active in the visual. |
| **Filter context** | The set of filters (slicers, the rows and columns of a visual, page filters) active when a measure is computed. |
| **Row context** | "The current row", which exists in calculated columns and iterator functions (SUMX). |
| **Slicer** | An on-canvas filter control. |
:::


Power BI Desktop (free, Windows) has three views: **Report** (the canvas), **Data** (the tables) and **Model** (the relationships). The workflow is:

**Get data → Transform (Power Query) → Model (relationships) → DAX measures → Visuals → Publish to the Power BI Service → Share and schedule refresh.**

**Step 1: Get data.** Sources include Excel/CSV, SQL Server, web, SharePoint and many more. With SQL you choose between **Import** (copy the data into Power BI: fast, but refreshed on a schedule) and **DirectQuery** (query the database live: always current, but slower).

**Step 2: Power Query (cleaning).** Typical steps:

- Remove columns, change types (text → date), split columns ("Hyderabad, India" → City | Country), trim and clean text.
- Replace values, fill down (fill blanks from the row above).
- **Unpivot** (wide month columns → long Month | Value rows; analysis needs long data).
- **Merge queries** (= SQL JOIN) and **Append queries** (= UNION: stack tables).
- Group by.

Each click is recorded as an **Applied Step** in the M language. On refresh, every step re-runs automatically, so the cleaning is **repeatable**.

**Step 3: Data modelling (the star schema).**

- A central **fact table**, e.g. `Sales[OrderID, DateKey, ProductKey, CustomerKey, Qty, Amount]`.
- Surrounding **dimension tables**: `Date[Date, Year, Quarter, Month]`, `Product[ProductKey, Name, Category]`, `Customer[CustomerKey, Name, Country]`.
- Relationships run **one-to-many** from each dimension to the fact table, with a single filter direction (dimension filters fact).
- A dedicated **Date table** (`CALENDAR(MIN(...), MAX(...))`), *marked as a date table*, is needed for time-intelligence functions.

Why a star? Slicing by any dimension works through simple relationships, the DAX stays simple, and performance is good.

**Step 4: DAX.**

| | Calculated column | Measure |
|---|---|---|
| Computed | row by row at refresh, then stored | at query time, inside the visual's filter context |
| Example | `Profit = Sales[Amount] - Sales[Cost]` | `Total Sales = SUM(Sales[Amount])` |
| Use for | slicing and grouping (bands, categories) | numbers in visuals (prefer measures) |

```dax
Total Sales   = SUM ( Sales[Amount] )
Total Orders  = DISTINCTCOUNT ( Sales[OrderID] )
Avg Order Val = DIVIDE ( [Total Sales], [Total Orders] )
Sales UK      = CALCULATE ( [Total Sales], Customer[Country] = "UK" )
Sales YTD     = TOTALYTD ( [Total Sales], 'Date'[Date] )
Sales LY      = CALCULATE ( [Total Sales], SAMEPERIODLASTYEAR ( 'Date'[Date] ) )
YoY %         = DIVIDE ( [Total Sales] - [Sales LY], [Sales LY] )
% of All      = DIVIDE ( [Total Sales], CALCULATE ( [Total Sales], ALL ( Product ) ) )
Big Orders    = SUMX ( FILTER ( Sales, Sales[Amount] > 1000 ), Sales[Amount] )
```

**Line by line**

- `Total Sales = SUM(Sales[Amount])`: `Table[Column]` is the DAX way to reference a column. A measure is the name, `=`, then the expression. The base measures should be built first and reused.
- `DISTINCTCOUNT(Sales[OrderID])` counts unique orders (an order can have several lines).
- `DIVIDE(a, b)` is safe division: it returns BLANK instead of an error when `b` is 0. `[Total Sales]` (with no table name) refers to a **measure**.
- `CALCULATE(expression, filter1, …)` is **the most important DAX function**. It evaluates the expression in a *modified* filter context. Here it adds "Country = UK", so the result is UK sales whatever the slicers say about country.
- `TOTALYTD([Total Sales], 'Date'[Date])` is year-to-date: from 1 January to the current date in the context. It needs the marked Date table.
- `SAMEPERIODLASTYEAR('Date'[Date])` shifts the current date filter back one year. Inside CALCULATE, that gives last year's sales for the same period.
- `YoY %` reuses the measures: (this year − last year)/last year.
- `ALL(Product)` **removes** every filter on the Product table. So `CALCULATE([Total Sales], ALL(Product))` is the total across all products, and dividing by it gives each product's share of the total.
- `SUMX(table, expression)` is an **iterator**: for each row of the table, it evaluates the expression (in **row context**), then sums. `FILTER(Sales, Sales[Amount] > 1000)` returns only the big rows, so the result is the total of orders above £1000.

**Worked example (filter context).** Suppose Sales holds 2025 orders worth £400k (UK £150k, India £250k) and 2026 orders worth £500k (UK £200k, India £300k). In a table visual with Year on the rows and a Country slicer set to UK:

| Year | Total Sales | Sales LY | YoY % |
|---|---|---|---|
| 2025 | 150k | (blank) | (blank) |
| 2026 | 200k | 150k | $\frac{200 - 150}{150} = 33.3\%$ |

*How Power BI evaluates the 2026 row:* the filter context is {Year = 2026, Country = UK}.

1. `[Total Sales]` sums the UK 2026 rows, giving 200k.
2. For `[Sales LY]`, CALCULATE replaces the year filter with 2025 but keeps Country = UK, giving 150k.
3. `DIVIDE(200 - 150, 150) = 0.333`.

If UK laptops are £80k of UK 2026 sales, `% of All` on the Laptop row is $80/200 = 40\%$. The `ALL(Product)` in the denominator removes the Laptop filter but keeps UK and 2026.

**Key ideas:** **row context** means "the current row" (in calculated columns and X-functions). **Filter context** means the active filters. `CALCULATE` is the only function that changes filter context, and it converts row context into filter context (**context transition**).

**Step 5: Visuals and interactivity.**

- Cards (KPIs), line charts (trends), clustered bars, the **matrix** (a pivot table), maps.
- **Slicers**; **drill-down** hierarchies (Year → Quarter → Month); tooltips.
- **Bookmarks** (saved views for storytelling).
- **Row-level security (RLS)**: users see only their own region's rows, via a DAX filter role.

**Step 6: Publish.** Publish to the Power BI Service. Pin visuals to a **dashboard**, schedule refresh (on-premises SQL needs a **gateway**), and share via workspaces or apps.

::: practice
**✎ Practice 5.3: Power BI and DAX** (answers: A5.3)

A `Sales` table (amounts in £k), with `Product[Category]`: Laptop and Phone = Tech; Desk and Chair = Home.

| Year | Country | Product | Amount |
|---|---|---|---|
| 2025 | UK | Laptop | 50 |
| 2025 | UK | Desk | 30 |
| 2025 | India | Phone | 60 |
| 2025 | India | Chair | 20 |
| 2026 | UK | Laptop | 70 |
| 2026 | UK | Phone | 40 |
| 2026 | UK | Chair | 10 |
| 2026 | India | Desk | 25 |
| 2026 | India | Laptop | 55 |

Measures: `Total Sales = SUM(Sales[Amount])`; `Sales LY`, `YoY %` and `% of All` as in §5.3.

1. In a table with Year on the rows and **no slicer**, what do Total Sales and YoY % show for 2026?
2. With the Country slicer set to **India**, what is YoY % for 2026? And with **UK**?
3. In the UK 2026 context, what is `% of All` for the Laptop row?
4. Write a measure `Tech Share` for the share of Tech in total sales, ignoring any Product filter. What is it for 2026 (all countries)?
5. What does `Big Sales = SUMX(FILTER(Sales, Sales[Amount] > 40), Sales[Amount])` return for 2026?
6. `Sales UK = CALCULATE([Total Sales], Sales[Country] = "UK")` is placed in a visual whose row is **India, 2026**. What value appears, and why?
7. Identify the fact table and the dimension tables you would build for this model, and draw the star schema in words.
8. Calculated column or measure? (a) Profit band per order (Low/Med/High); (b) average order value; (c) customer age group.
:::

## 5.4 Tableau

::: terms
**Key terms for §5.4**

| Term | Meaning |
|---|---|
| **Dimension / measure (Tableau)** | Categorical fields that slice the data (blue) / numeric fields that are aggregated (green). |
| **Discrete / continuous (Tableau)** | Creates headers (blue pills) / creates axes (green pills). |
| **LOD expression** | Tableau's Level of Detail calculation (`FIXED`, `INCLUDE`, `EXCLUDE`) at a different granularity from the view. |
| **Table calculation** | A Tableau calculation computed on the results in the view (running total, rank, % of total). |
| **Granularity** | The level of detail of a row (one row per order, or per day, or per customer). |
:::


**Core concepts:**

- **Dimensions** (blue, discrete) categorise and create headers. **Measures** (green, continuous) are aggregated (SUM, AVG) and create axes.
- The **Marks card** sets Colour, Size, Label, Detail and Tooltip. The **shelves** are Columns, Rows, Filters and Pages.
- Data can be **Live** (queries the source) or an **Extract** (a .hyper snapshot: faster, refreshed on a schedule). Tables are combined with **Relationships** (the default, flexible "noodles"), Joins, Unions or Blending.
- Worksheet (one chart) → **Dashboard** (several sheets with filters and actions) → **Story** (a sequence of dashboards with captions).

**Calculated fields:**

```text
Profit Ratio  = SUM([Profit]) / SUM([Sales])
Order Size    = IF [Sales] > 1000 THEN "Large" ELSE "Small" END
Days to Ship  = DATEDIFF('day', [Order Date], [Ship Date])
Running Total = RUNNING_SUM(SUM([Sales]))
YoY Growth    = (ZN(SUM([Sales])) - LOOKUP(ZN(SUM([Sales])), -1)) / ABS(LOOKUP(ZN(SUM([Sales])), -1))
```

**Line by line**

- `SUM([Profit]) / SUM([Sales])` is an **aggregate** calculation: it divides the totals. Writing `[Profit]/[Sales]` instead would compute the ratio for each row and then sum the ratios, which is wrong.
- `IF … THEN … ELSE … END` is a **row-level** calculation: each order is labelled Large or Small, and the result can be used as a dimension.
- `DATEDIFF('day', start, end)` gives the number of days between two dates (the shipping delay).
- `RUNNING_SUM(SUM([Sales]))` is a **table calculation**: computed on the aggregated results shown in the view (e.g. month by month). "Compute using" controls the direction.
- `LOOKUP(expr, -1)` gets the value from the *previous* mark (the prior year). `ZN()` turns NULL into zero. `ABS` handles a negative base. The result is year-on-year growth.

**LOD expressions** compute at a granularity different from the view:

```text
{ FIXED [Customer ID] : MIN([Order Date]) }
{ FIXED [Region] : SUM([Sales]) }
{ INCLUDE [Customer ID] : SUM([Sales]) }
{ EXCLUDE [Sub-Category] : SUM([Sales]) }
```

**Line by line**

- `{ FIXED [Customer ID] : MIN([Order Date]) }`: for each customer, their *first order date*, whatever is in the view. It is the basis of **cohort analysis** (group customers by acquisition month).
- `{ FIXED [Region] : SUM([Sales]) }`: the region's total, attached to every row. You can divide by it to get shares.
- `INCLUDE [Customer ID]` computes at a *finer* level (per customer), then re-aggregates up to the view. `AVG` of it gives the average sales per customer in each region.
- `EXCLUDE [Sub-Category]` computes at a *coarser* level, ignoring Sub-Category even though it's in the view. It is used for "difference from the category average".

*Worked example.* The view shows Sub-Category sales in the West region: Phones £100k, Chairs £60k, Tables £40k (region total £200k). Then `SUM([Sales]) / SUM({FIXED [Region] : SUM([Sales])})` gives Phones $100/200 = 50\%$, Chairs 30% and Tables 20%: each sub-category's share of its region.

**Building a dashboard, step by step:**

1. Connect to the data. Check the types: dates as dates, State given a geographic role.
2. **KPI sheet:** drag SUM(Sales) onto Text; format it as currency; add Profit Ratio.
3. **Trend sheet:** Order Date (continuous MONTH) on Columns, SUM(Sales) on Rows. You get a line chart. Add a trend line from the Analytics pane.
4. **Map sheet:** double-click State; put Profit Ratio on Colour (a diverging red–blue palette).
5. **Bar sheet:** Sub-Category on Rows, SUM(Sales) on Columns, sorted descending; Profit on Colour, so loss-makers show red.
6. **Dashboard:** drag in the four sheets. Add a Region filter and choose "Apply to all worksheets". Add a **filter action** (clicking a state filters the other sheets). Give it a title that states the insight.
7. Publish to Tableau Public or Tableau Server/Cloud.

**Power BI vs Tableau:** Power BI is cheaper and integrates with Excel, Teams and Azure, with DAX giving powerful modelling. Tableau is more flexible for visual exploration and design, with very strong LOD expressions. The ideas transfer directly: star schema, measures vs dimensions, filter context vs LODs.

::: practice
**✎ Practice 5.4: Tableau** (answers: A5.4)

1. Two orders: (Sales £100, Profit £10) and (Sales £10, Profit £5). Compute:
   - **(a)** `SUM([Profit])/SUM([Sales])`;
   - **(b)** the average of the row-level ratios;
   - **(c)** the sum of the row-level ratios.

   Which is the correct "profit ratio", and why?
2. Write a calculated field labelling orders as "Next-day", "Standard" (2–5 days) or "Slow" (over 5 days) from `[Order Date]` and `[Ship Date]`.
3. Using the cleaned shop data, apply `{FIXED [Customer] : MIN([Date])}` by hand: give each customer's first-order month, and the cohort sizes by month.
4. Write an LOD expression for each sub-category's **difference from its category's average sales**.
5. Explain the difference between a **filter action** and a **quick filter** on a dashboard.
:::

## 5.5 From EDA to a dashboard people actually use

::: terms
**Key terms for §5.5**

| Term | Meaning |
|---|---|
| **KPI** | Key Performance Indicator: a headline number tracked against a target (revenue, churn rate). |
| **Dashboard** | A single screen of related visuals and filters that monitors a topic. |
:::


A dashboard is a **decision tool**, not a collection of charts. Before building anything, agree three things with the stakeholder:

1. **The decision** it supports.
2. **The KPIs and their definitions** (what exactly counts as "revenue" or an "active customer").
3. **The refresh frequency**.

**Layout rules:**

- **Z-pattern:** people read top-left first. Put the KPI cards along the top, the main trend chart next, and the breakdowns and detail tables at the bottom.
- **5–7 visuals at most** per page. If you need more, make a second page or a drill-through.
- **Every KPI needs context:** vs target, vs last period, or vs average ("£2.3k, ▲ 13% vs Feb").
- **Consistent colour meaning:** one highlight colour; red only for bad; the same colour for the same category on every chart.
- **Filters** go in one place (the top or the left). Say clearly which visuals they affect.
- **Titles state insights.** A subtitle gives the definition and the data period.
- **Accessibility:** colour-blind-safe palettes (avoid red/green as the only difference), readable font sizes, and alt text for visuals.

**The EDA report structure** (what to hand in after Parts 4–5):

1. **Executive summary:** 3–5 findings in plain English, each with a number.
2. **Data:** source, period, rows/columns, and the cleaning done (duplicates removed, types fixed, missing values handled and how).
3. **Univariate findings:** key distributions, skew, outliers and what you did about them.
4. **Bivariate findings:** the drivers of the target (crosstabs, group comparisons, correlations, tests).
5. **Data-quality risks and next steps:** leakage suspects, bias, features to engineer, and the modelling plan.

**Common dashboard mistakes:**

- Too many visuals.
- Pie charts with many slices.
- Inconsistent date ranges between visuals.
- Totals that don't match each other because one visual filters out blanks (like the missing city in Practice 4.8).
- Measures defined differently on different pages.
- No "last refreshed" date.

::: practice
**✎ Practice 5.5: dashboard design** (answers: A5.5)

1. Design (on paper) a one-page dashboard for the visa dataset aimed at an immigration-policy manager. Give its KPIs, 4 visuals, its filters, and the insight title of each visual.
2. Write the 5-sentence "EDA findings" summary you would put at the top of a report on the shop data.
3. Give three questions to ask the stakeholder before building any dashboard.
:::

::: watch
**▶ Watch for Part 5 (visualisation)**

1. **Corey Schafer: "Matplotlib Tutorial"** series (line plots, bar charts, histograms, scatter plots, subplots). §5.2.
2. **Cole Nussbaumer Knaflic: "Storytelling with Data | Talks at Google"**. The design rules of §5.1.
3. **Alex The Analyst: "Power BI Tutorial for Beginners"** series (Power Query, data modelling, DAX basics, visuals). §5.3.
4. **SQLBI (Alberto Ferrari and Marco Russo)**: their introductory videos on **CALCULATE, row context and filter context**. The best explanations of DAX anywhere.
5. **Guy in a Cube** (YouTube channel): short Power BI how-tos for when you're stuck on something specific.
6. **Alex The Analyst: "Tableau for Beginners"** videos, or **freeCodeCamp: "Tableau for Data Science and Data Visualization – Crash Course"**. §5.4.
7. Search **"Tableau LOD expressions explained"** (Tableau's official channel and Andy Kriebel have good ones).
:::
