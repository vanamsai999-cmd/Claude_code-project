# Part 2: Statistics

Statistics is the language of the whole course. Part 1 of the course's statistics is **descriptive** (understanding a dataset: the basis of EDA). Part 2 is **inferential** (using a sample to make claims about a population: the basis of hypothesis tests, p-values in regression, and confidence intervals).

## 2.1 Population, sample, and types of data

- **Population**: every item of interest (all NareshIT students). **Sample**: a subset of it (10 students from each batch).
- **Descriptive statistics** summarises the data you have. **Inferential statistics** analyses a sample to draw conclusions about the population.
- **Statistic vs parameter.** A *statistic* describes a sample ($\bar x, s$). A *parameter* describes a population ($\mu, \sigma$). The goal is: *compute the statistic, estimate the parameter.*

| Type | Sub-type | Level of measurement | Example | Allowed operations |
|---|---|---|---|---|
| Categorical (qualitative) | – | **Nominal**: names, no order | City, gender | count, mode |
| Categorical | – | **Ordinal**: ordered | Flop < Hit < Blockbuster; Bronze < Silver < Gold | + median, percentiles |
| Numerical (quantitative) | Discrete (int), Continuous (float) | **Interval**: no true zero | Temperature in °C, IQ | + differences, mean |
| Numerical | | **Ratio**: true zero | Height, weight, marks | + ratios ("twice as") |

**Why temperature is interval, not ratio (the class example).** Is Hyderabad at 50 °C "twice as hot" as Bangalore at 25 °C? Convert to Fahrenheit: $50^\circ\text{C} = 122^\circ\text{F}$ and $25^\circ\text{C} = 77^\circ\text{F}$. Then
$$\frac{50}{25} = 2 \neq \frac{122}{77} = 1.58.$$
The ratio changes when the unit changes, so ratios are meaningless. Compare weight: $\tfrac{100\text{ kg}}{50\text{ kg}} = \tfrac{220\text{ lb}}{110\text{ lb}} = 2$. That is a ratio scale.

**Sampling methods.** *Simple random* (equal chance for each unit), *systematic* (every $k$-th unit), *stratified* (split into groups, or strata, such as age bands, then sample within each; keeps the proportions), *cluster* (randomly pick whole geographic areas).

## 2.2 Representing data

| Data | Table | Chart |
|---|---|---|
| Categorical | Frequency table; relative frequency table | Bar chart; pie chart |
| Numerical | Frequency distribution table (class intervals) | Histogram → distribution (density) plot |

**Worked example: relative frequency.** A class has 20 girls and 30 boys. The relative frequencies are $20/50 = 0.4$ and $30/50 = 0.6$, which sum to 1.

**Worked example: frequency distribution.** Marks: 15, 10, 21, 35, 27, 12, 31, 24, 18, 33.

| Interval | 10–15 | 15–20 | 20–25 | 25–30 | 30–35 |
|---|---|---|---|---|---|
| Frequency | 2 (10, 12) | 2 (15, 18) | 2 (21, 24) | 1 (27) | 3 (31, 33, 35) |

Here intervals include their left end, except the last, which includes both ends. (The class notes put 15 in the first interval; either convention is fine if you state it.)

**How many intervals? (the $2^k$ rule).** Choose the smallest $k$ with $2^k > n$. For $n = 80$ car prices, $2^6 = 64 < 80 < 128 = 2^7$, so $k = 7$ intervals. With min 15 and max 36:
$$\text{width} = \frac{\max - \min}{k} = \frac{36 - 15}{7} = 3.$$

## 2.3 Central tendency: mean, median, mode

$$\mu = \frac{1}{N}\sum_{i=1}^{N} x_i \ (\text{population}), \qquad \bar x = \frac{1}{n}\sum_{i=1}^{n} x_i \ (\text{sample}).$$

**Median**: sort the data and take the middle value. With an even $n$, average the two middle values.
For 1, 5, 20, 21, 16, 17, 3, 7: sorted it is 1, 3, 5, **7, 16**, 17, 20, 21, so the median is $\tfrac{7+16}{2} = 11.5$.

**Why the median is robust (the income example).** Incomes 50k, 75k, 1L, 2L: mean = 1.06 L, median = 87.5k. Add one billionaire earning ₹1000 crore. The mean jumps to about ₹200 crore, while the median moves only to 1 L. Outliers drag the mean; they barely move the median.

**Mode**: the most frequent value, or the highest peak of a distribution. Distributions can be unimodal, bimodal or multimodal.

**Skewness** (the order of the three averages):

| Shape | Cause | Order |
|---|---|---|
| Right / positive skew | large positive outliers (income) | Mode < Median < Mean |
| Symmetric / normal | none | Mode = Median = Mean |
| Left / negative skew | large negative outliers | Mean < Median < Mode |

**Kurtosis** measures tail heaviness:
$$k = \frac{\frac{1}{n}\sum (x_i-\bar x)^4}{\left(\frac{1}{n}\sum (x_i-\bar x)^2\right)^2}.$$
$k = 3$ for a normal distribution. $k > 3$ means heavy tails (more outliers); $k < 3$ means light tails. pandas reports *excess* kurtosis, $k - 3$.

## 2.4 Dispersion: range, mean deviation, variance, standard deviation

Take the data 1, 2, 3, 4, 5, with $\bar x = 3$.

| $x_i$ | $x_i - \bar x$ | $\lvert x_i - \bar x\rvert$ | $(x_i - \bar x)^2$ |
|---|---|---|---|
| 1 | −2 | 2 | 4 |
| 2 | −1 | 1 | 1 |
| 3 | 0 | 0 | 0 |
| 4 | 1 | 1 | 1 |
| 5 | 2 | 2 | 4 |
| **Sum** | **0** | **6** | **10** |

- **Range** = max − min = 4. Weakness: it uses only two points, and one outlier (add 1000) makes it 999.
- **Mean deviation** $= \frac{1}{n}\sum (x_i - \bar x) = 0$ *always*, because positives and negatives cancel. Useless.
- **Mean absolute deviation** $= \frac{1}{n}\sum \lvert x_i-\bar x\rvert = 6/5 = 1.2$. It works, but $\lvert x\rvert$ is not differentiable at 0 (the "V" graph from class), which makes it awkward for calculus and optimisation.
- **Variance** squares the deviations instead (smooth and differentiable):
$$\sigma^2 = \frac{1}{N}\sum (x_i-\mu)^2 = \frac{10}{5} = 2, \qquad s^2 = \frac{1}{n-1}\sum (x_i-\bar x)^2 = \frac{10}{4} = 2.5.$$
- **Standard deviation** is the square root, giving back the original units: $\sigma = \sqrt{2} = 1.414$ and $s = \sqrt{2.5} = 1.581$.

> **Why $n-1$ (Bessel's correction)?** The deviations are measured from $\bar x$, which was itself fitted to the same data. That makes $\sum(x_i-\bar x)^2$ systematically *smaller* than $\sum(x_i-\mu)^2$. Dividing by $n-1$ instead of $n$ exactly removes this bias: $E[s^2] = \sigma^2$. One "degree of freedom" is used up estimating the mean.

## 2.5 The empirical rule and Chebyshev's inequality

**Empirical rule (68–95–99.7)**, for **normal** data only: about 68% of the data lies within $\mu \pm \sigma$, 95% within $\mu \pm 2\sigma$, and 99.7% within $\mu \pm 3\sigma$.

**Chebyshev's inequality**, for **any** distribution: at least $1 - \tfrac{1}{k^2}$ of the data lies within $k$ standard deviations of the mean.

| $k$ | Chebyshev (any shape) | Normal (empirical) |
|---|---|---|
| 2 | $1 - 1/4 = 75\%$ | 95% |
| 3 | $1 - 1/9 = 88.9\%$ | 99.7% |

*Use:* if you don't know the shape of the data, Chebyshev still guarantees a minimum. For example, at least 75% of customers' spend is within 2 SD of the mean, *whatever* the distribution.

## 2.6 Percentiles, quartiles, IQR and outliers

With the marks data sorted (10, 12, 15, 18, 21, 24, 27, 31, 33, 35), using linear interpolation (NumPy/pandas default, position $= (n-1)p$):

- $Q_1$: position $9 \times 0.25 = 2.25$, so $15 + 0.25(18-15) = 15.75$.
- $Q_2$ (the median): position 4.5, so $\tfrac{21+24}{2} = 22.5$.
- $Q_3$: position 6.75, so $27 + 0.75(31-27) = 30$.
- $\text{IQR} = Q_3 - Q_1 = 14.25$.
- **Outlier fences:** $Q_1 - 1.5\,\text{IQR} = -5.625$ and $Q_3 + 1.5\,\text{IQR} = 51.375$. No mark lies outside, so there are no outliers.

The **box plot** draws exactly this: a box from $Q_1$ to $Q_3$, a line at the median, whiskers out to the furthest points inside the fences, and dots for outliers.

```python
import pandas as pd
s = pd.Series([15, 10, 21, 35, 27, 12, 31, 24, 18, 33])
q1, q3 = s.quantile([0.25, 0.75]); iqr = q3 - q1
outliers = s[(s < q1 - 1.5*iqr) | (s > q3 + 1.5*iqr)]
s.describe()            # count, mean, std, min, 25%, 50%, 75%, max
```

## 2.7 Covariance and correlation

$$\operatorname{cov}(x,y) = \frac{1}{n-1}\sum (x_i-\bar x)(y_i-\bar y), \qquad r = \frac{\operatorname{cov}(x,y)}{s_x s_y} \in [-1, 1].$$

Covariance gives the *direction* only, and its size depends on the units. Correlation is unit-free and gives *direction and strength*. Pearson's $r$ measures **linear** association only.

**Worked example (the Hours–Grade data, reused in §6.2).** $\sum (x_i-\bar x)(y_i-\bar y) = 320.6$ with $n = 10$, so
$$\operatorname{cov} = 320.6/9 = 35.62, \quad s_x = 2.741, \quad s_y = 13.332, \quad r = \frac{35.62}{2.741 \times 13.332} = 0.975.$$
That is a very strong positive linear relationship.

**Spearman's $\rho$** is Pearson's $r$ applied to the *ranks*. It is robust to outliers and captures any monotonic relationship.

> **Correlation ≠ causation.** Ice-cream sales and drownings are correlated through a confounder: hot weather.

## 2.8 Standardisation, normalisation, transformations

| Method | Formula | Result | Use |
|---|---|---|---|
| Standardisation (z-score) | $z = \dfrac{x-\mu}{\sigma}$ | mean 0, SD 1 | Linear/logistic regression, SVM, KNN, PCA, neural nets |
| Normalisation (min–max) | $x' = \dfrac{x - \min}{\max - \min}$ | range [0, 1] | Images, neural nets, bounded features |
| Robust scaling | $\dfrac{x - \text{median}}{\text{IQR}}$ | outlier-resistant | Data with outliers |

*Example:* for the mark 35, $z = (35 - 22.6)/8.859 = 1.40$, so it is 1.4 SD above the mean. The min–max value is $(35-10)/(35-10) = 1$.

**Transformations for skewed data** (the course's list): $\log x$ (right skew, needs $x > 0$; use `log1p` for zeros), $\sqrt{x}$ (milder), $1/x$ (strong), $x^2$ or $e^x$ (left skew), and the **Box–Cox** ($x > 0$) or **Yeo–Johnson** (any sign) power transforms, which *estimate* the best power $\lambda$:
$$\text{Box–Cox: } x^{(\lambda)} = \begin{cases} \dfrac{x^\lambda - 1}{\lambda}, & \lambda \neq 0 \\[4pt] \ln x, & \lambda = 0.\end{cases}$$

```python
from sklearn.preprocessing import StandardScaler, MinMaxScaler, PowerTransformer
import numpy as np
X = np.array([[1.0], [10.0], [100.0], [1000.0]])
StandardScaler().fit_transform(X).ravel()
MinMaxScaler().fit_transform(X).ravel()
PowerTransformer(method="yeo-johnson").fit_transform(X).ravel()
```

> **Leakage rule.** Fit the scaler on the **training set only**, then `.transform()` the test set. (The course's California notebook scales *before* splitting, which leaks test information into training.)

## 2.9 Sampling distribution and the Central Limit Theorem

**CLT.** Take many samples of size $n$ (rule of thumb: $n \ge 30$) from *any* population with mean $\mu$ and SD $\sigma$. The sample means $\bar x$ are approximately normal:
$$\bar X \sim N\!\left(\mu,\ \frac{\sigma^2}{n}\right), \qquad \text{standard error } SE = \frac{\sigma}{\sqrt n}.$$

**Class check that the mean of means equals $\mu$.** Split 1, …, 12 into [1–4], [5–8], [9–12]. The sample means are 2.5, 6.5 and 10.5, and their average is $19.5/3 = 6.5$, which equals $(1+\cdots+12)/12 = 78/12 = 6.5$. ✓

| | Raw observations | Sample means |
|---|---|---|
| Centre | $\mu$ | $\mu$ |
| Spread | SD, $\sigma$ | Standard error, $\sigma/\sqrt n$ |
| z-score | $\dfrac{x-\mu}{\sigma}$ | $\dfrac{\bar x-\mu}{\sigma/\sqrt n}$ |

Why it matters: z-tests, t-tests and confidence intervals all work on *means*. The CLT is what makes their normal-based maths valid even when the raw data is skewed.

```python
import numpy as np
rng = np.random.default_rng(0)
pop = rng.exponential(scale=2, size=100_000)          # very right-skewed
means = [rng.choice(pop, 30).mean() for _ in range(2000)]
print(pop.mean(), np.mean(means))                      # both about 2.0
print(pop.std() / np.sqrt(30), np.std(means))          # both about 0.365
```

## 2.10 Point and interval estimates (confidence intervals)

A **point estimate** is one number ($\bar x$). An **interval estimate** is $\text{PE} \pm z^* \times SE$.

| Confidence | $\alpha$ | $z^*$ (two-sided) | How it is read from the z-table |
|---|---|---|---|
| 90% | 0.10 | 1.645 | area 0.95 to the left (between 1.64 and 1.65) |
| 95% | 0.05 | 1.96 | area 0.975 to the left |
| 99% | 0.01 | 2.576 (≈ 2.58) | area 0.995 to the left |

**Worked example.** Customer-service ratings: $n = 32$, $\bar x = 4.156$, $\sigma = 0.574$.

1. Standard error: $SE = 0.574/\sqrt{32} = 0.574/5.657 = 0.1015$.
2. Margin of error: $1.96 \times 0.1015 = 0.199$.
3. 95% CI: $4.156 \pm 0.199 = (3.957,\ 4.355)$.

> **What "95% confidence" means.** If we repeated the sampling 100 times and built 100 intervals, about 95 of them would contain $\mu$. A *single* computed interval either contains $\mu$ or it doesn't; never say "there is a 95% chance $\mu$ is in this interval."

## 2.11 Hypothesis testing: the seven steps

The class procedure:

1. State $H_0$ (the claim, the status quo, always containing "=") and $H_a$ (what we suspect).
2. Write them mathematically, for example $H_0: \mu = 50$ and $H_a: \mu \ne 50$.
3. Choose the significance level $\alpha$ (usually 0.05): the probability of rejecting $H_0$ when it is actually true (a **Type I error**).
4. Find the critical values from the z-table ($\pm 1.96$ for a two-sided test at 5%).
5. Draw the rejection and non-rejection regions.
6. Compute the test statistic (the *observed value*).
7. Conclude: **reject $H_0$** or **fail to reject $H_0$**. Never say "accept"; absence of evidence is not proof.

**Which test?**

| Situation | Test |
|---|---|
| Mean, $\sigma$ known or $n \ge 30$ | z-test: $z = \dfrac{\bar x - \mu_0}{\sigma/\sqrt n}$ |
| Mean, $\sigma$ unknown and $n < 30$ | t-test: $t = \dfrac{\bar x - \mu_0}{s/\sqrt n}$, with $n-1$ df |
| Two group means | two-sample t-test (or Welch's test) |
| 3+ group means | ANOVA (F-test) |
| Variances | F-test |
| Two categorical variables | $\chi^2$ test of independence |

**Worked example 1 (the class's Question 1).** UK managers rate "customer service retains customers" at $\mu = 4.30$. US researchers think US managers rate it differently. Sample: $n = 32$, $\sum x = 133$, $\sigma = 0.574$, $\alpha = 0.05$.

1. $H_0: \mu = 4.30$ and $H_a: \mu \ne 4.30$ (two-sided).
2. Critical values $\pm 1.96$.
3. $\bar x = 133/32 = 4.156$.
4. $SE = 0.574/\sqrt{32} = 0.1015$.
5. $z = \dfrac{4.156 - 4.30}{0.1015} = \dfrac{-0.144}{0.1015} = -1.42$.
6. $-1.96 < -1.42 < 1.96$, so the value falls in the non-rejection region. **Fail to reject $H_0$.**

(The class notes round $\bar x$ to 4.15 and get $z = -1.48$. The conclusion is the same.)

**p-value.** The p-value is the probability, *assuming $H_0$ is true*, of a result at least as extreme as the one observed. Here
$$p = 2\,P(Z < -1.42) = 2 \times 0.078 = 0.157 > 0.05,$$
so again we do not reject. **Rule:** $p < \alpha$ means reject $H_0$; $p \ge \alpha$ means don't reject.

**Worked example 2.** $H_0: \mu = 25$ and $H_a: \mu \ne 25$, with $\alpha = 0.01$ (critical value 2.576), $\sigma = 8.46$, $n = 57$, $\bar x = 28.1$.

1. $SE = 8.46/\sqrt{57} = 8.46/7.550 = 1.1206$.
2. $z = (28.1 - 25)/1.1206 = 2.77$.
3. $2.77 > 2.576$, so **reject $H_0$**. Equivalently, $p = 0.0057 < 0.01$.

```python
from scipy import stats
import numpy as np
ratings = np.array([3,4,5,5,4,5, 5,4,4,4,4,4, 4,4,4,5,4,4, 4,3,4,4,4,3, 5,4,4,5,4,4, 4,5])
z = (ratings.mean() - 4.30) / (0.574 / np.sqrt(len(ratings)))
p = 2 * stats.norm.sf(abs(z))
print(round(z, 3), round(p, 3))                      # -1.417 0.157
stats.ttest_1samp(ratings, 4.30)                     # t-test version (sigma unknown)
stats.chi2_contingency([[30, 10], [20, 40]])         # chi-square independence
```

**Type I and Type II errors.**

| | $H_0$ true | $H_0$ false |
|---|---|---|
| Reject $H_0$ | Type I error ($\alpha$) | Correct (power $= 1-\beta$) |
| Don't reject | Correct | Type II error ($\beta$) |


