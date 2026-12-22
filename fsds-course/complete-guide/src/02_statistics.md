# Part 2: Statistics

Statistics is the language of the whole course. **Descriptive statistics** (Statistics Part 1 in the course) summarises a dataset: it is the basis of EDA. **Inferential statistics** (Part 2 in the course) uses a sample to draw conclusions about a population: it is the basis of hypothesis tests, the p-values in regression output, and confidence intervals.


## 2.1 Population, sample, and types of data

::: terms
**Key terms for §2.1**

| Term | Meaning |
|---|---|
| **Population** | Every item you want to draw conclusions about (all NareshIT students). |
| **Sample** | A subset of the population that you actually measure. |
| **Parameter** | A number describing the *population*: $\mu$ (mean), $\sigma$ (SD), $p$ (proportion). Usually unknown. |
| **Descriptive / inferential statistics** | Summarising the data you have / using a sample to make claims about the population. |
| **Categorical / numerical** | Labels (qualitative) / numbers (quantitative). |
| **Discrete / continuous** | Countable whole numbers (number of backlogs) / any value in a range (height 152.5 cm). |
:::


- **Population vs sample.** To find the average package of NareshIT students, you don't survey everyone (it costs money, time and infrastructure). You take 10 students from each batch (a **sample**), compute their mean (a **statistic**), and **infer** the population mean (a **parameter**). *Compute the statistic, estimate the parameter* is the goal of inferential statistics.
- **Sampling methods:**
  - **Simple random:** every unit has an equal chance.
  - **Systematic:** number the units, pick every $k$-th one.
  - **Stratified:** split the population into groups (**strata**, e.g. age bands or gender), then sample randomly *within each* group, which keeps the proportions right.
  - **Cluster:** randomly choose whole areas (cities, schools) and survey everyone in them; cheaper, but less precise.

| Type | Sub-type | Level of measurement | Example | What you can compute |
|---|---|---|---|---|
| Categorical | – | **Nominal**: just names, no order | City, gender, colour | counts, mode |
| Categorical | – | **Ordinal**: ordered names | Flop < Average < Hit < Blockbuster | + median, percentiles |
| Numerical | Discrete / continuous | **Interval**: differences mean something, but there's no true zero | °C, IQ, calendar year | + mean, differences |
| Numerical | Discrete / continuous | **Ratio**: has a true zero (0 = none of it) | height, weight, marks, salary | + ratios ("twice as much") |

**Why temperature is interval, not ratio (the class example).** "Hyderabad at 50 °C is twice as hot as Bangalore at 25 °C"? Convert to Fahrenheit using $F = \tfrac95C + 32$:

- $50^\circ\text{C} = 90 + 32 = 122^\circ\text{F}$.
- $25^\circ\text{C} = 45 + 32 = 77^\circ\text{F}$.

Now compare the ratios: $\frac{50}{25} = 2$ but $\frac{122}{77} = 1.58$. The ratio changes with the unit, because 0 °C is an arbitrary point, not "no temperature". So ratios of temperatures are meaningless. Compare weight: $\frac{100\text{ kg}}{50\text{ kg}} = \frac{220\text{ lb}}{110\text{ lb}} = 2$ in any unit. That is a ratio scale. Likewise, IQ 200 is not "twice as intelligent" as IQ 100.

**Why the level matters in practice:** it decides the **encoding** (Part 4: nominal → one-hot, ordinal → ordinal encoding), the **averages** you're allowed to use (no mean for nominal data), and the **charts** (bar charts for categorical data, histograms for numerical data).

::: watch
**▶ Watch:** StatQuest, *"Population and Estimated Parameters, Clearly Explained!!!"* · Khan Academy, *"Statistics and probability"* unit on *types of data and sampling methods* · Prof. Leonard (recommended in class), *"Statistics Lecture 1.1: An Introduction to Statistics"*.
:::

## 2.2 Representing data

::: terms
**Key terms for §2.2**

| Term | Meaning |
|---|---|
| **Frequency / relative frequency** | How many times a value occurs / that count divided by the total. |
| **Histogram** | A bar chart of counts in numeric intervals (bins); it shows the shape of a distribution. |
:::


| Data type | Table | Chart |
|---|---|---|
| Categorical | Frequency table; relative frequency table | Bar chart (x = class names, y = counts); pie chart |
| Numerical | Frequency distribution table (class intervals) | Histogram → distribution (density) plot |

**Worked example: relative frequency.** A class has 20 girls and 30 boys.

- Girls: $20/50 = 0.4$ (40%).
- Boys: $30/50 = 0.6$ (60%).
- Relative frequencies always sum to 1.

**Worked example: frequency distribution.** Marks: 15, 10, 21, 35, 27, 12, 31, 24, 18, 33.

| Interval | 10–15 | 15–20 | 20–25 | 25–30 | 30–35 |
|---|---|---|---|---|---|
| Values | 10, 12 | 15, 18 | 21, 24 | 27 | 31, 33, 35 |
| Frequency | 2 | 2 | 2 | 1 | 3 |

Convention: each interval includes its left end and excludes its right end ($[10, 15)$), except the last, which includes both. A **histogram** draws these frequencies as touching bars. A **distribution plot (KDE)** is a smoothed version of the histogram: *distribution plot ← histogram ← class intervals ← raw data* (the class chain).

**How many intervals? (the $2^k$ rule).** Choose the smallest $k$ with $2^k > n$.

- For $n = 80$ car prices: $2^6 = 64 < 80 \le 128 = 2^7$, so $k = 7$ intervals.
- With min 15 and max 36, the interval width is $(36 - 15)/7 = 3$.

```python
import pandas as pd, matplotlib.pyplot as plt, seaborn as sns
gender = pd.Series(["Girl"]*20 + ["Boy"]*30)
print(gender.value_counts())                     # frequency table
print(gender.value_counts(normalize=True))       # relative frequency table
gender.value_counts().plot(kind="bar"); plt.show()

marks = pd.Series([15, 10, 21, 35, 27, 12, 31, 24, 18, 33])
print(pd.cut(marks, bins=[10, 15, 20, 25, 30, 35], right=False, include_lowest=True).value_counts(sort=False))
sns.histplot(marks, bins=5, kde=True); plt.show()
```

**Line by line**

- `pd.Series([...])`: a **Series** is pandas' 1-D labelled array (one column). `["Girl"]*20` repeats the list item 20 times.
- `.value_counts()` counts each unique value (Boy 30, Girl 20): the frequency table. With `normalize=True` it divides by the total, giving the relative frequency table (0.6, 0.4).
- `.plot(kind="bar")`: pandas draws a bar chart using matplotlib; `plt.show()` displays it.
- `pd.cut(marks, bins=[…], right=False)` assigns each mark to an interval. `right=False` makes the intervals $[a, b)$ (left end included). `value_counts(sort=False)` counts them in interval order rather than by size. Note that with `right=False`, 35 falls outside $[30, 35)$, so you would extend the last bin edge to 36 to include it. This is a common gotcha.
- `sns.histplot(marks, bins=5, kde=True)`: seaborn histogram with 5 bins, plus `kde=True`, which overlays the smooth density curve (the "distribution plot").

::: watch
**▶ Watch:** StatQuest, *"Histograms, Clearly Explained"* · StatQuest, *"The Main Ideas behind Probability Distributions"*.
:::

## 2.3 Central tendency: mean, median and mode

::: terms
**Key terms for §2.3**

| Term | Meaning |
|---|---|
| **Mean, median, mode** | Average / middle value when sorted / most frequent value. |
| **Skewness** | Asymmetry of a distribution. Right (positive) skew has a long tail to the right. |
| **Kurtosis** | Heaviness of a distribution's tails (how prone it is to outliers). Normal = 3. |
| **Normal distribution** | The symmetric bell curve, defined by $\mu$ and $\sigma$. Mean = median = mode. |
:::


$$\mu = \frac{1}{N}\sum_{i=1}^{N} x_i \ (\text{population}), \qquad \bar x = \frac{1}{n}\sum_{i=1}^{n} x_i \ (\text{sample}).$$

**Reading the notation:** $\sum_{i=1}^{N} x_i$ means "add $x_1 + x_2 + \cdots + x_N$". **Class example (SSC marks):**
$$\bar x = \frac{91 + 81 + 92 + 89 + 90 + 94}{6} = \frac{537}{6} = 89.5.$$

**Median.** Sort the data and take the middle value.

- Odd $n$: 1, 5, 20, 21, 16, 17, 3 sorts to 1, 3, 5, **16**, 17, 20, 21, so the median is 16.
- Even $n$: 1, 3, 5, **7, 16**, 17, 20, 21 has median $\tfrac{7 + 16}{2} = 11.5$.
- The median is the **50th percentile**.

**Why the median is robust (the income example).** Incomes 50k, 75k, 1L, 2L: the mean is $(0.5 + 0.75 + 1 + 2)/4 = 1.06$ L and the median is $(0.75 + 1)/2 = 0.875$ L. Add one person earning ₹1000 crore: the mean jumps to about ₹200 crore, while the median moves only to 1 L. **Outliers drag the mean; the median barely moves.** That is why house prices and salaries are reported as medians.

**Mode.** The most frequent value: in 1, 1, 1, 2, 2, 2, 2, 2, 3 (×7), 4, 5 (×4), the mode is 3. On a distribution plot, the mode is the **highest peak**. Distributions can be unimodal (one peak), bimodal or multimodal. The mode is the only average for nominal data.

**Skewness** (the order of the three averages):

| Shape | Cause | Order | Example |
|---|---|---|---|
| Right / positive skew | a few very large values | Mode < Median < Mean | income, house prices |
| Symmetric / normal | none | Mode = Median = Mean | heights |
| Left / negative skew | a few very small values | Mean < Median < Mode | exam with most students near full marks |

Memory trick: **the mean is pulled towards the tail.**

**Kurtosis** measures tail heaviness:
$$k = \frac{\frac{1}{n}\sum (x_i - \bar x)^4}{\left(\frac{1}{n}\sum (x_i - \bar x)^2\right)^2}.$$
$k = 3$ for a normal distribution (mesokurtic). $k > 3$ means heavy tails, more extreme outliers (leptokurtic). $k < 3$ means light tails (platykurtic). pandas `.kurt()` returns **excess** kurtosis, $k - 3$, so a normal distribution gives 0.

```python
import numpy as np, pandas as pd
x = pd.Series([1, 1, 1, 2, 2, 2, 2, 2] + [3]*7 + [4, 5, 5, 5, 5])
print(x.mean(), x.median(), x.mode()[0], x.skew(), x.kurt())
```

**Line by line**

- `[3]*7` builds seven 3s; `+` joins lists.
- `x.mean()`, `x.median()`: as defined above.
- `x.mode()[0]`: `.mode()` returns a Series (there can be several modes), so `[0]` takes the first one.
- `x.skew()`: sample skewness. Positive means a right tail, negative a left tail.
- `x.kurt()`: *excess* kurtosis (0 for normal).

::: watch
**▶ Watch:** Khan Academy, *"Mean, median, and mode"* and *"Shapes of distributions"* · StatQuest, *"Statistics Fundamentals"* playlist (the early videos).
:::

## 2.4 Dispersion: range, mean deviation, variance, standard deviation

::: terms
**Key terms for §2.4**

| Term | Meaning |
|---|---|
| **Outlier** | A value far from the rest (e.g. beyond $Q_3 + 1.5\,\text{IQR}$). |
| **Variance / standard deviation (SD)** | Average squared distance from the mean / its square root, in the original units. |
:::


Two datasets can have the same mean but very different spreads (for example 49, 50, 51 versus 0, 50, 100). **Dispersion** measures that spread.

Take the data 1, 2, 3, 4, 5, with $\bar x = 15/5 = 3$.

| $x_i$ | Deviation $x_i - \bar x$ | Absolute deviation $\lvert x_i - \bar x\rvert$ | Squared deviation $(x_i - \bar x)^2$ |
|---|---|---|---|
| 1 | −2 | 2 | 4 |
| 2 | −1 | 1 | 1 |
| 3 | 0 | 0 | 0 |
| 4 | 1 | 1 | 1 |
| 5 | 2 | 2 | 4 |
| **Sum** | **0** | **6** | **10** |

1. **Range** = max − min = $5 - 1 = 4$. Weakness: it uses only two points, and a single outlier (add 1000) makes it 999.
2. **Mean deviation** $= \frac{1}{n}\sum (x_i - \bar x) = 0/5 = 0$. It is **always** 0, because the positive and negative deviations cancel exactly. *Proof:* $\sum (x_i - \bar x) = \sum x_i - n\bar x = n\bar x - n\bar x = 0$.
3. **Mean absolute deviation (MAD)** $= \frac{1}{n}\sum \lvert x_i - \bar x\rvert = 6/5 = 1.2$. The absolute value stops the cancelling. Its weakness (the class's "V-shaped graph" of $y = \lvert x\rvert$): it has a sharp corner at 0, so it **isn't differentiable** there, which makes it awkward for calculus-based optimisation.
4. **Variance** squares the deviations instead. Squaring removes the signs, is smooth (differentiable), and punishes big deviations more:
$$\sigma^2 = \frac{1}{N}\sum (x_i - \mu)^2 = \frac{10}{5} = 2 \ (\text{population}), \qquad s^2 = \frac{1}{n-1}\sum (x_i - \bar x)^2 = \frac{10}{4} = 2.5 \ (\text{sample}).$$
5. **Standard deviation** = $\sqrt{\text{variance}}$, which brings the units back to the original (variance is in squared units, e.g. kg²). Here $\sigma = \sqrt 2 = 1.414$ and $s = \sqrt{2.5} = 1.581$. Meaning: a typical value is about 1.4–1.6 units from the mean.

> **Why $n - 1$ for a sample (Bessel's correction)?** The deviations are measured from $\bar x$, which was fitted to these same data points. The sample mean is, by construction, the point that makes $\sum (x_i - c)^2$ as *small* as possible, so $\sum (x_i - \bar x)^2 \le \sum (x_i - \mu)^2$. Dividing by $n$ would therefore **underestimate** $\sigma^2$ on average. Dividing by $n - 1$ corrects this exactly: $E[s^2] = \sigma^2$. Equivalently, once $\bar x$ is fixed, only $n - 1$ deviations are free (the last one is forced, because they sum to 0). That is "1 degree of freedom used up".

```python
import numpy as np
d = np.array([1, 2, 3, 4, 5])
print(d.max() - d.min())                       # range = 4
print(np.mean(np.abs(d - d.mean())))           # MAD = 1.2
print(d.var(), d.var(ddof=1))                  # 2.0 (population), 2.5 (sample)
print(d.std(), d.std(ddof=1))                  # 1.414, 1.581
```

**Line by line**

- `d - d.mean()`: broadcasting subtracts 3 from every element, giving the deviations [−2, −1, 0, 1, 2].
- `np.abs(…)` takes absolute values; `np.mean(…)` averages them to give the MAD.
- `d.var()` divides by $n$ (NumPy's default `ddof=0`). `d.var(ddof=1)` divides by $n - 1$: the sample variance you normally want.
- `.std` works the same way. Always say which divisor you used.

::: watch
**▶ Watch:** StatQuest, *"Why Dividing By N Underestimates the Variance"* (explains $n-1$ visually) · Khan Academy, *"Sample variance"* and *"Review and intuition why we divide by n-1 for the unbiased sample variance"*.
:::

## 2.5 The empirical rule and Chebyshev's inequality

**Empirical rule (68–95–99.7).** For **normal** data only, about 68% of values lie within $\mu \pm 1\sigma$, 95% within $\mu \pm 2\sigma$, and 99.7% within $\mu \pm 3\sigma$.

*Example:* exam scores are normal with $\mu = 60$ and $\sigma = 10$. Then 68% score 50–70, 95% score 40–80, and 99.7% score 30–90. A score of 95 is $3.5\sigma$ above the mean: very rare.

**Chebyshev's inequality.** For **any** distribution, at least $1 - \frac{1}{k^2}$ of the data lies within $k$ standard deviations of the mean:
$$P(\lvert X - \mu\rvert < k\sigma) \ge 1 - \frac{1}{k^2}.$$

| $k$ | Chebyshev (any shape, a *minimum*) | Normal (exact) |
|---|---|---|
| 2 | $1 - \tfrac14 = 75\%$ | 95% |
| 3 | $1 - \tfrac19 = 88.9\%$ | 99.7% |

**When to use which:** if you *know* the data is normal, use the empirical rule. If you don't know the shape (customer spend is usually right-skewed), Chebyshev still **guarantees** a minimum. For example, at least 75% of customers spend within $\mu \pm 2\sigma$.

::: watch
**▶ Watch:** StatQuest, *"The Normal Distribution, Clearly Explained!!!"* · Khan Academy, *"68–95–99.7 rule"* · search *"Chebyshev's theorem explained"* (Khan Academy or Prof. Leonard).
:::

## 2.6 Percentiles, quartiles, IQR and outliers

::: terms
**Key terms for §2.6**

| Term | Meaning |
|---|---|
| **Percentile / quartile / IQR** | Value below which p% of the data falls / the 25th, 50th, 75th percentiles / $Q_3 - Q_1$. |
:::


- **Percentile** $p$: the value below which $p\%$ of the data falls. The 90th percentile of salaries is the salary that 90% of people earn less than.
- **Quartiles**: $Q_1$ (25th), $Q_2$ (50th = the median), $Q_3$ (75th). The **IQR** $= Q_3 - Q_1$ is the spread of the middle 50%, and it is robust to outliers.

**Worked example.** Sorted marks: 10, 12, 15, 18, 21, 24, 27, 31, 33, 35 ($n = 10$). Using linear interpolation (NumPy/pandas default), the position of the $p$-th quantile is $(n-1)p$, counting from 0:

- $Q_1$: position $9 \times 0.25 = 2.25$, between the values at positions 2 (15) and 3 (18). $Q_1 = 15 + 0.25 \times (18 - 15) = 15.75$.
- $Q_2$: position 4.5, between 21 and 24. $Q_2 = 22.5$.
- $Q_3$: position 6.75, between 27 and 31. $Q_3 = 27 + 0.75 \times 4 = 30$.
- $\text{IQR} = 30 - 15.75 = 14.25$.

**Outlier fences (Tukey's rule):**

- Lower fence: $Q_1 - 1.5 \times \text{IQR} = 15.75 - 21.375 = -5.625$.
- Upper fence: $Q_3 + 1.5 \times \text{IQR} = 30 + 21.375 = 51.375$.
- Every mark lies inside the fences, so there are **no outliers**.

(Textbooks use slightly different quartile methods, so hand answers can differ by a little. State your method.)

**Box plot** (box-and-whisker): a box from $Q_1$ to $Q_3$, a line at the median, whiskers out to the furthest points still inside the fences, and individual dots for outliers.

**Dealing with outliers:** first ask whether it's an error (fix or remove it) or genuine (keep it). Options: cap at the fences (**winsorise**), transform (log), use robust methods (median, MAE, tree models), or analyse separately.

```python
import pandas as pd
s = pd.Series([15, 10, 21, 35, 27, 12, 31, 24, 18, 33])
q1, q3 = s.quantile([0.25, 0.75]); iqr = q3 - q1
lower, upper = q1 - 1.5*iqr, q3 + 1.5*iqr
outliers = s[(s < lower) | (s > upper)]
capped = s.clip(lower, upper)
print(s.describe())
```

**Line by line**

- `s.quantile([0.25, 0.75])` returns both quartiles. Tuple unpacking (`q1, q3 = …`) stores them in two variables.
- `s[(s < lower) | (s > upper)]`: a boolean mask combining two conditions with `|` (OR; use `&` for AND). **Brackets around each condition are required**, because `|` binds more tightly than `<`.
- `s.clip(lower, upper)` replaces any value below `lower` with `lower` and any above `upper` with `upper` (capping/winsorising).
- `s.describe()` prints count, mean, std (sample, $n-1$), min, 25%, 50%, 75% and max: the five-number summary plus extras, in one line.

::: watch
**▶ Watch:** StatQuest, *"Quantiles and Percentiles, Clearly Explained!!!"* · Khan Academy, *"Box and whisker plots"* and *"Judging outliers in a dataset"*.
:::

## 2.7 Covariance and correlation

::: terms
**Key terms for §2.7**

| Term | Meaning |
|---|---|
| **Covariance / correlation** | Whether two variables move together (direction) / the same, scaled to $[-1, 1]$ (direction and strength). |
| **Degrees of freedom (df)** | The number of independent pieces of information left after estimating parameters (e.g. $n - 1$). |
:::


$$\operatorname{cov}(x, y) = \frac{1}{n-1}\sum (x_i - \bar x)(y_i - \bar y), \qquad r = \frac{\operatorname{cov}(x, y)}{s_x s_y} \in [-1, 1].$$

**Meaning of each piece:** $(x_i - \bar x)(y_i - \bar y)$ is positive when $x$ and $y$ are *both* above or *both* below their means (they move together), and negative when one is above and the other below. Averaging gives the covariance. Its **sign** shows the direction, but its **size** depends on the units (cm versus m changes it by 100×). Dividing by both SDs removes the units, giving Pearson's **correlation** $r$.

| $r$ | Interpretation |
|---|---|
| +1 / −1 | perfect positive / negative straight line |
| ±0.7 to ±1 | strong |
| ±0.3 to ±0.7 | moderate |
| 0 to ±0.3 | weak, or no *linear* relation (there may still be a curve!) |

**Worked example (the Hours–Grade data, reused in §6.2).**

1. $\sum (x_i - \bar x)(y_i - \bar y) = 320.6$, with $n = 10$.
2. $\operatorname{cov} = 320.6/9 = 35.62$.
3. $s_x = \sqrt{67.6/9} = 2.741$ and $s_y = \sqrt{1599.6/9} = 13.332$.
4. $r = \dfrac{35.62}{2.741 \times 13.332} = \dfrac{35.62}{36.54} = 0.975$: a very strong positive linear relationship.

**Spearman's $\rho$** is Pearson's $r$ computed on the *ranks*. It captures any **monotonic** relationship (one that always increases, even if curved) and is robust to outliers.

> **Correlation ≠ causation.** Ice-cream sales and drownings are correlated because a **confounder** (hot weather) drives both. Only experiments (A/B tests) or careful causal methods show cause.

```python
import numpy as np, pandas as pd
x = np.array([2, 9, 5, 5, 3, 7, 1, 8, 6, 2]); y = np.array([69, 98, 82, 77, 71, 84, 55, 94, 84, 64])
print(np.cov(x, y))                 # 2x2 matrix: var(x), cov(x,y); cov(y,x), var(y)
print(np.corrcoef(x, y)[0, 1])      # 0.975
df = pd.DataFrame({"hours": x, "grade": y})
print(df.corr(method="pearson"), df.corr(method="spearman"))
```

**Line by line**

- `np.cov(x, y)` returns the **covariance matrix**. The diagonal holds the variances (7.51, 177.73) and the off-diagonal holds the covariance (35.62). It divides by $n-1$ by default.
- `np.corrcoef(x, y)[0, 1]`: the correlation matrix has 1s on the diagonal; `[0, 1]` picks row 0, column 1, which is $r$.
- `pd.DataFrame({...})` builds a table from a dict of columns. `df.corr()` gives the correlation of every pair of columns; `method="spearman"` uses ranks.

::: watch
**▶ Watch:** StatQuest, *"Covariance, Clearly Explained!!!"* then *"Pearson's Correlation, Clearly Explained!!!"* · StatQuest, *"R-squared, Clearly Explained!!!"* (links correlation to regression).
:::

## 2.8 Standardisation, normalisation and transformations

::: terms
**Key terms for §2.8**

| Term | Meaning |
|---|---|
| **Variable (feature, column)** | One measured characteristic (age, salary, city). |
| **z-score** | How many SDs a value lies from the mean: $(x - \mu)/\sigma$. |
| **Standard normal** | The normal distribution with $\mu = 0$, $\sigma = 1$; the z-table gives its areas. |
| **Power** | $1 - \beta$: the probability of detecting an effect that really exists. |
:::


**Why scale at all?** Features measured in different units (age 20–60, salary 20,000–200,000) give distance- and gradient-based models a biased view: salary dominates just because its numbers are bigger. Scaling puts every feature on a comparable footing.

| Method | Formula | Result | Use for |
|---|---|---|---|
| **Standardisation (z-score)** | $z = \dfrac{x - \mu}{\sigma}$ | mean 0, SD 1 | linear/logistic regression, SVM, KNN, PCA, neural nets |
| **Normalisation (min–max)** | $x' = \dfrac{x - \min}{\max - \min}$ | range [0, 1] | image pixels, neural nets, bounded features |
| **Robust scaling** | $\dfrac{x - \text{median}}{\text{IQR}}$ | outlier-resistant | data with outliers |

*Worked example (marks: mean 22.6, $s$ = 8.859, min 10, max 35):*

- z-score of 35: $(35 - 22.6)/8.859 = 1.40$, so it is 1.4 SDs above average.
- Min–max of 35: $(35 - 10)/(35 - 10) = 1$ (the maximum always maps to 1).
- Min–max of 21: $(21 - 10)/25 = 0.44$.

**Transformations for skewed data.** Many methods assume roughly normal data, so a skewed variable can be **transformed** (its values changed so the shape becomes more symmetric):

| Transformation | Formula | Use |
|---|---|---|
| Log | $\ln x$ (or $\ln(1+x)$ = `log1p` if there are zeros) | strong right skew (income, prices); needs $x > 0$ |
| Square root | $\sqrt x$ | moderate right skew, counts |
| Reciprocal | $1/x$ | very strong right skew |
| Square / exponential | $x^2$, $e^x$ | left skew |
| **Box–Cox** | $\dfrac{x^\lambda - 1}{\lambda}$ ($\ln x$ if $\lambda = 0$) | estimates the best power $\lambda$; needs $x > 0$ |
| **Yeo–Johnson** | Box–Cox extended to zero and negative values | any data |

```python
from sklearn.preprocessing import StandardScaler, MinMaxScaler, RobustScaler, PowerTransformer
import numpy as np
X = np.array([[1.0], [10.0], [100.0], [1000.0]])
print(StandardScaler().fit_transform(X).ravel())
print(MinMaxScaler().fit_transform(X).ravel())
print(PowerTransformer(method="yeo-johnson").fit_transform(X).ravel())
print(np.log1p(X).ravel())
```

**Line by line**

- `X = np.array([[1.0], [10.0], …])`: scikit-learn expects **2-D** input (rows × columns), hence the inner brackets: 4 rows, 1 column.
- `StandardScaler()` creates the scaler object. `.fit_transform(X)` does two things: **fit** learns $\mu$ and $\sigma$ from X, then **transform** applies $(x - \mu)/\sigma$.
- `.ravel()` flattens the (4, 1) result to 1-D for neat printing.
- `MinMaxScaler` learns the min and max, then rescales to [0, 1].
- `PowerTransformer(method="yeo-johnson")` estimates the best $\lambda$, transforms the data, then standardises it by default.
- `np.log1p(X)` computes $\ln(1 + x)$, which is safe for zeros.

> **Leakage rule (very important).** Call `fit` (or `fit_transform`) on the **training set only**, then call `.transform()` on the test set with the *same* learned $\mu$ and $\sigma$. Fitting on all the data lets test-set information leak into training and makes the scores look better than they really are. (The course's California notebook scales *before* splitting, which leaks.)

::: watch
**▶ Watch:** search *"Standardization vs Normalization"* (Krish Naik has a clear one) · StatQuest, *"Log Transformations"* (in the *"Statistics Fundamentals"* playlist).
:::

## 2.9 Sampling distribution and the Central Limit Theorem

::: terms
**Key terms for §2.9**

| Term | Meaning |
|---|---|
| **Distribution** | How the values of a variable are spread out: which values occur and how often. |
| **Sampling distribution** | The distribution of a statistic (e.g. $\bar x$) across many repeated samples. |
| **Standard error (SE)** | The SD of a sampling distribution. For the mean, $SE = \sigma/\sqrt n$. |
| **Central Limit Theorem (CLT)** | Sample means are approximately normal for large $n$, whatever the population's shape. |
:::


**Setting the scene (the class version).** Take 1,500 observations that are **not** normal. Split them into 50 samples of 30 observations each. Compute each sample's mean, giving 50 numbers $\bar S_1, \dots, \bar S_{50}$. Draw a histogram of these 50 means. It looks **normal**, even though the raw data wasn't. This is the **Central Limit Theorem (CLT)**.

**Formal statement.** If samples of size $n$ (rule of thumb: $n \ge 30$) are drawn from *any* population with mean $\mu$ and SD $\sigma$, then
$$\bar X \;\approx\; N\!\left(\mu,\ \frac{\sigma^2}{n}\right), \qquad \text{standard error } SE = \frac{\sigma}{\sqrt n}.$$

**Class rules:**

1. If the population is normal, the sample means are normal for *any* $n$.
2. If it isn't, use samples of at least 30.
3. The more sample means you collect, the clearer the normal shape becomes.

**Check that the mean of the sample means equals $\mu$.** Split 1, …, 12 into [1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12].

- The sample means are 2.5, 6.5 and 10.5.
- Their mean is $(2.5 + 6.5 + 10.5)/3 = 19.5/3 = 6.5$.
- The population mean is $(1 + 2 + \cdots + 12)/12 = 78/12 = 6.5$. ✓

**Standard deviation vs standard error:**

| | Raw observations $x_1, x_2, \ldots$ | Sample means $\bar S_1, \bar S_2, \ldots$ |
|---|---|---|
| Centre | $\mu$ | $\mu$ |
| Spread | **standard deviation** $\sigma$: how far one *observation* typically is from $\mu$ | **standard error** $\sigma/\sqrt n$: how far one *sample mean* typically is from $\mu$ |
| z-score | $\dfrac{x - \mu}{\sigma}$ | $\dfrac{\bar x - \mu}{\sigma/\sqrt n}$ |

**Why $\sqrt n$?** Averaging $n$ independent values cancels out noise: $\operatorname{Var}(\bar X) = \operatorname{Var}\!\left(\frac1n\sum X_i\right) = \frac{1}{n^2} \cdot n\sigma^2 = \frac{\sigma^2}{n}$. To halve the SE, you need **4×** the data.

**Why it matters:** z-tests, t-tests and confidence intervals are all about *means*. The CLT is what makes their normal-based maths valid even for skewed raw data. (The class question was: transformations already make data normal, so why the CLT? Answer: transformations change the *raw values*, while the CLT is about the distribution of *sample means*.)

```python
import numpy as np
rng = np.random.default_rng(0)
pop = rng.exponential(scale=2, size=100_000)
means = [rng.choice(pop, 30).mean() for _ in range(2000)]
print(pop.mean(), np.mean(means))
print(pop.std() / np.sqrt(30), np.std(means))
```

**Line by line**

- `np.random.default_rng(0)` is NumPy's modern random generator, seeded with 0 for reproducibility.
- `rng.exponential(scale=2, size=100_000)` generates 100,000 values from an exponential distribution (strongly right-skewed, mean 2, SD 2). This is our non-normal "population". `100_000` is just 100000; underscores make long numbers readable.
- `rng.choice(pop, 30)` draws a random sample of 30, and `.mean()` takes its mean. The list comprehension repeats this 2,000 times.
- The first `print` shows both values are about 2.0: the mean of the sample means equals $\mu$.
- The second `print` compares the theoretical SE ($2/\sqrt{30} = 0.365$) with the observed SD of the 2,000 means, also about 0.365. A histogram of `means` is bell-shaped.

::: watch
**▶ Watch:** 3Blue1Brown, *"But what is the Central Limit Theorem?"* (beautiful visual intuition) · StatQuest, *"The Central Limit Theorem, Clearly Explained!!!"* · StatQuest, *"Standard Deviation vs Standard Error, Clearly Explained!!!"*.
:::

## 2.10 Point and interval estimates (confidence intervals)

::: terms
**Key terms for §2.10**

| Term | Meaning |
|---|---|
| **Nominal / ordinal / interval / ratio** | Levels of measurement: names / ordered names / numbers with no true zero / numbers with a true zero. |
| **Point / interval estimate** | A single best guess ($\bar x$) / a range ($\bar x \pm$ margin). |
| **Confidence interval (CI)** | An interval built by a method that captures the true parameter in (say) 95% of repeated samples. |
:::


- **Point estimate (PE):** a single number, such as $\bar x = 4.156$. It is almost never *exactly* $\mu$.
- **Interval estimate (IE):** $\text{PE} \pm z^* \times SE$, a range that is likely to contain $\mu$. Increasing $z^*$ widens the interval, which captures $\mu$ more often (more **confidence**) but says less precisely where it is.

| Confidence | $\alpha$ (the area left over) | Area in each tail | $z^*$ | Reading the z-table (cumulative area to the left) |
|---|---|---|---|---|
| 90% | 0.10 | 0.05 | 1.645 | find 0.95: between 1.64 and 1.65 |
| 95% | 0.05 | 0.025 | 1.96 | find 0.975: row 1.9, column 0.06 |
| 99% | 0.01 | 0.005 | 2.576 | find 0.995: between 2.57 and 2.58 |

**Worked example.** Customer-service ratings with $n = 32$, $\bar x = 4.156$ and (known) $\sigma = 0.574$.

1. Standard error: $SE = \dfrac{0.574}{\sqrt{32}} = \dfrac{0.574}{5.657} = 0.1015$.
2. Margin of error (95%): $1.96 \times 0.1015 = 0.199$.
3. CI: $4.156 \pm 0.199 = (3.957,\ 4.355)$.
4. Interpretation: we are 95% confident that the population mean rating lies between 3.96 and 4.36. Since 4.30 is *inside* the interval, the data is consistent with $\mu = 4.30$ (this matches the hypothesis test in §2.11).

> **What "95% confidence" really means.** If we repeated the sampling 100 times and built 100 intervals, about 95 of them would contain $\mu$ (the class example: 19 out of 20 intervals capture $\mu$, which is 95%). A *single* computed interval either contains $\mu$ or it doesn't. The "95%" describes the **method**, not this one interval.

If $\sigma$ is unknown (the usual case) and $n$ is small, replace $z^*$ with $t^*$ from the t-distribution with $n - 1$ degrees of freedom, and $\sigma$ with $s$. The t-distribution has fatter tails, giving wider intervals that reflect the extra uncertainty.

```python
from scipy import stats
import numpy as np
xbar, sigma, n = 4.156, 0.574, 32
se = sigma / np.sqrt(n)
z = stats.norm.ppf(0.975)
print(z, xbar - z*se, xbar + z*se)
print(stats.t.ppf(0.975, df=n-1))
```

**Line by line**

- `from scipy import stats`: SciPy's statistics module holds the distributions and tests.
- `stats.norm.ppf(0.975)`: the **ppf** (percent-point function, the inverse of the CDF) finds the z with 97.5% of the area to its left. That gives 1.95996, i.e. 1.96. It replaces the paper z-table.
- The `print` computes the lower and upper limits, giving (3.957, 4.355).
- `stats.t.ppf(0.975, df=31)` gives 2.040, slightly bigger than 1.96: the t-distribution is a little more conservative.

::: watch
**▶ Watch:** StatQuest, *"Confidence Intervals, Clearly Explained!!!"* · Khan Academy, *"Confidence intervals and margin of error"* · StatQuest, *"The Standard Error, Clearly Explained!!!"*.
:::

## 2.11 Hypothesis testing: the seven steps

::: terms
**Key terms for §2.11**

| Term | Meaning |
|---|---|
| **Statistic** | A number computed from a *sample*: $\bar x$, $s$, $\hat p$. Used to *estimate* parameters. |
| **Hypothesis ($H_0$, $H_a$)** | Null: the status quo, which contains "=". Alternative: what you suspect instead. |
| **Significance level ($\alpha$)** | The Type I error rate you accept (usually 0.05). |
| **Critical value** | The test-statistic boundary of the rejection region (±1.96 for $\alpha = 0.05$, two-sided). |
| **Test statistic** | The number computed from the data that is compared with the critical value (z, t, $\chi^2$, F). |
| **p-value** | Assuming $H_0$ is true, the probability of a result at least as extreme as the one observed. |
| **Type I / Type II error** | Rejecting a true $H_0$ (false alarm) / failing to reject a false $H_0$ (a miss). |
:::


**The idea.** Assume the boring explanation ($H_0$) is true. If the data would be **very unlikely** under that assumption, reject it. It works like a court case: the defendant is presumed innocent ($H_0$), and is convicted only if the evidence is overwhelming.

**The class's seven steps:**

1. **Form the hypotheses** in words. $H_0$ is the given claim (the status quo); $H_a$ is that the claim is *not* true. For example, $H_0$: Virat Kohli's ODI batting average is 50.
2. **Write them mathematically:** $H_0: \mu = 50$ versus $H_a: \mu \ne 50$ (**two-sided**). A one-sided test uses $>$ or $<$ instead.
3. **Set the significance level** $\alpha$, usually 0.05. This is the risk you accept of rejecting $H_0$ when it is actually true (a Type I error): "5 times in 100 I would wrongly reject a true null." $\alpha$ is chosen by you, a little like a hyperparameter.
4. **Find the critical values** from the z-table: $\alpha = 0.05$ two-sided gives $\pm 1.96$. These are the borders between rejection and non-rejection.
5. **Draw the regions:** the *rejection region* is the tails beyond ±1.96; the *non-rejection region* is the middle.
6. **Run the test:** compute the test statistic (the **observed value**) from your sample.
7. **Conclude:** if the observed value falls in the rejection region, **reject $H_0$**; otherwise, **fail to reject $H_0$**. Never say "accept $H_0$": not finding evidence against something doesn't prove it (in statistics there is no 100% certainty, and the normal curve's tails never touch zero).

**Which test?**

| Situation | Test | Statistic |
|---|---|---|
| One mean, $\sigma$ known (or $n \ge 30$) | **z-test** | $z = \dfrac{\bar x - \mu_0}{\sigma/\sqrt n}$ |
| One mean, $\sigma$ unknown and $n < 30$ | **t-test** | $t = \dfrac{\bar x - \mu_0}{s/\sqrt n}$, with $n - 1$ df |
| Two group means | two-sample t-test (Welch's if the variances differ); paired t-test for before/after | $t$ |
| 3+ group means | **ANOVA** | $F$ = between-group variance / within-group variance |
| Comparing variances | F-test | $F = s_1^2/s_2^2$ |
| Two categorical variables | **$\chi^2$ test of independence** | $\chi^2 = \sum \frac{(O - E)^2}{E}$ |

**Worked example 1 (the class's Question 1).** UK managers rate "customer service retains customers" at $\mu = 4.30$ on a 1–5 scale. US researchers believe US managers rate it differently. A sample of $n = 32$ ratings sums to 133; $\sigma = 0.574$; $\alpha = 0.05$.

1. $H_0$: the mean US rating is 4.30. $H_a$: it is not 4.30.
2. $H_0: \mu = 4.30$ and $H_a: \mu \ne 4.30$ (two-sided).
3. $\alpha = 0.05$.
4. Critical values: $\pm 1.96$.
5. Reject if $z < -1.96$ or $z > 1.96$.
6. The test:
   - $\bar x = 133/32 = 4.156$.
   - $SE = 0.574/\sqrt{32} = 0.1015$.
   - $z = \dfrac{4.156 - 4.30}{0.1015} = \dfrac{-0.144}{0.1015} = -1.42$.
7. $-1.96 < -1.42 < 1.96$, so the value is in the non-rejection region. **Fail to reject $H_0$**: there isn't enough evidence that US managers rate it differently. (The class notes round $\bar x$ to 4.15 and get $z = -1.48$; the conclusion is the same.)

**The p-value approach.** The **p-value** is the probability, *assuming $H_0$ is true*, of getting a result at least as extreme as the observed one. It is the "evidence against $H_0$": the smaller it is, the stronger the evidence.

- Here, $p = 2 \times P(Z < -1.42) = 2 \times 0.078 = 0.157$. (Look up 1.42 in the z-table: the area to the left is 0.9222, so the tail is 0.0778; double it for a two-sided test.)
- **Decision rule:** $p < \alpha$ means reject $H_0$; $p \ge \alpha$ means don't reject. Since $0.157 > 0.05$, we don't reject.
- What a p-value is **not**: it is not the probability that $H_0$ is true, and it doesn't measure how *big* or important the effect is.

**Worked example 2.** $H_0: \mu = 25$ versus $H_a: \mu \ne 25$, with $\alpha = 0.01$ (critical value 2.576), $\sigma = 8.46$, $n = 57$, $\bar x = 28.1$.

1. $SE = 8.46/\sqrt{57} = 8.46/7.550 = 1.1206$.
2. $z = (28.1 - 25)/1.1206 = 3.1/1.1206 = 2.77$.
3. $2.77 > 2.576$, so **reject $H_0$**. Equivalently, $p = 0.0057 < 0.01$.

**Type I and Type II errors:**

| | $H_0$ actually true | $H_0$ actually false |
|---|---|---|
| Reject $H_0$ | **Type I error** (false positive); probability $\alpha$ | correct (**power** $= 1 - \beta$) |
| Don't reject $H_0$ | correct | **Type II error** (false negative); probability $\beta$ |

Lowering $\alpha$ (to be stricter) reduces Type I errors but increases Type II errors. A larger $n$ reduces both.

**Link to regression (Session 8).** In regression output, every coefficient has a p-value testing $H_0$: "this coefficient is 0, so the feature is useless." A small p (< 0.05) means keep the feature. That is the course's backward-elimination rule.

```python
from scipy import stats
import numpy as np
ratings = np.array([3,4,5,5,4,5, 5,4,4,4,4,4, 4,4,4,5,4,4, 4,3,4,4,4,3, 5,4,4,5,4,4, 4,5])
z = (ratings.mean() - 4.30) / (0.574 / np.sqrt(len(ratings)))
p = 2 * stats.norm.sf(abs(z))
print(round(z, 3), round(p, 3))                 # -1.417 0.157
print(stats.ttest_1samp(ratings, 4.30))         # t-test using the sample's own s
print(stats.chi2_contingency([[30, 10], [20, 40]]))
```

**Line by line**

- `ratings.mean()` gives 4.156 and `len(ratings)` gives 32. The `z` line is exactly the formula above.
- `stats.norm.sf(abs(z))`: **sf** is the *survival function* $P(Z > z) = 1 - \text{CDF}$. Using `abs(z)` and doubling gives the two-sided p-value.
- `stats.ttest_1samp(ratings, 4.30)` runs a one-sample t-test, which estimates the SD from the data (no $\sigma$ needed). It returns the t statistic and the p-value.
- `stats.chi2_contingency(table)`: a $\chi^2$ test on a 2×2 table of counts (e.g. rows = gender, columns = purchased yes/no). It returns $\chi^2$, the p-value, the degrees of freedom, and the expected counts under independence.

::: watch
**▶ Watch:** StatQuest, *"Hypothesis Testing and The Null Hypothesis, Clearly Explained!!!"* · StatQuest, *"p-values: What they are and how to interpret them"* and *"How to calculate p-values"* · StatQuest, *"Using Linear Models for t-tests and ANOVA"* (bridges to regression) · Prof. Leonard, *"Hypothesis testing"* lectures (long but thorough).
:::
