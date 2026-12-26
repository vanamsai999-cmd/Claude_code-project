# MATH6310 Metric Spaces and Topology: Mock Paper 3

*A practice paper written from the MATH6310 lecture notes (Sections 0–6) and their exercises.
It is **not** a real past paper. Treat the length and mark split as a guide.*

**Time allowed: 2 hours.** Answer **all four** questions. Each question is worth 25 marks.

Notation follows the notes:

- $B_r(p)$ is the open ball, $\overline A$ the closure, $\operatorname{Int} A$ the interior and $A^\complement$ the complement.
- $d(x, A) := \inf_{a \in A} d(x, a)$ and $\operatorname{diam} A := \sup_{a, b \in A} d(a, b)$.
- $C[0,1]$ is the set of continuous real functions on $[0,1]$, with $d_{\sup}(f,g) = \sup_{x}\lvert f(x) - g(x)\rvert$.

---

## Question 1 (Metrics, balls and Cauchy sequences) [25 marks]

(a) Let $(S_1, d_1)$ and $(S_2, d_2)$ be metric spaces. On $S = S_1 \times S_2$ define
$$d_\infty\big((x_1, x_2), (y_1, y_2)\big) := \max\{d_1(x_1, y_1),\ d_2(x_2, y_2)\}.$$
Prove that $d_\infty$ is a metric on $S$. **[5]**

(b) With $d_\infty$ as in (a), prove that a sequence $\big(x^{(n)}\big) = \big((x^{(n)}_1, x^{(n)}_2)\big)$ converges to $(y_1, y_2)$ if and only if $x^{(n)}_1 \to y_1$ in $S_1$ and $x^{(n)}_2 \to y_2$ in $S_2$. **[5]**

(c) (Balls in an intersection of balls.) Let $E$ be a metric space, and let $p \in B_r(a) \cap B_s(b)$. Find $t > 0$ such that $B_t(p) \subset B_r(a) \cap B_s(b)$, and prove your claim. **[5]**

(d) Let $A, B$ be non-empty bounded subsets of a metric space, and let $a \in A$, $b \in B$. Prove that
$$\operatorname{diam}(A \cup B) \le \operatorname{diam} A + \operatorname{diam} B + d(a, b).$$
Give an example in $\mathbb R$ showing that $\operatorname{diam}(A \cup B)$ can be much larger than $\operatorname{diam} A + \operatorname{diam} B$. **[5]**

(e) Let $f : E \to E'$ be Lipschitz. Prove that $f$ maps Cauchy sequences to Cauchy sequences. Show, by an example, that this fails for the continuous map $g(x) = 1/x$ on $]0, 1]$. **[5]**

---

## Question 2 (Sets, sequences and the real line) [25 marks]

(a) Let $A_1, A_2, \dots$ be countable sets. Prove that $\bigcup_{n=1}^\infty A_n$ is countable. You may use that $\mathbb N \times \mathbb N$ is countable. **[5]**

(b) Prove that the set $\mathcal F$ of all **finite** subsets of $\mathbb N$ is countable. Why does this not contradict the uncountability of $\mathcal P(\mathbb N)$? **[4]**

(c) Using the completeness axiom (every non-empty subset of $\mathbb R$ that is bounded above has a supremum), prove that every increasing sequence in $\mathbb R$ that is bounded above converges, with limit equal to its supremum. **[5]**

(d) Prove that every Cauchy sequence in a metric space is bounded. **[4]**

(e) Let $x_n = \sin(n\pi/2) + \dfrac{(-1)^n}{n}$.
  (i) Explain why $(x_n)$ has a convergent subsequence. **[1]**
  (ii) Find the set of all subsequential limits of $(x_n)$. **[3]**

(f) State the theorem from the notes describing the open subsets of $\mathbb R$ in terms of intervals. Illustrate it for $U = \mathbb R \setminus \mathbb Z$. **[3]**

---

## Question 3 (Topology of metric spaces) [25 marks]

(a) Let $E$ be a metric space and $A \subset E$.
  (i) Prove that $d(x, A) = 0$ if and only if $x \in \overline A$. **[4]**
  (ii) Prove that $\big(\overline A\big)^\complement = \operatorname{Int}\big(A^\complement\big)$. **[4]**

(b) Let $A = [0, 1]$, viewed as a metric subspace of $\mathbb R$.
  (i) Show that $[0, \tfrac12[$ is open in $A$, although it is not open in $\mathbb R$. **[3]**
  (ii) State the theorem describing the open sets of a metric subspace, and check it for this example. **[2]**
  (iii) Show that $\mathbb Z$, as a metric subspace of $\mathbb R$, has the discrete topology: every subset is open. **[2]**

(c) Let $f, g : E \to \mathbb R$ be continuous. Prove that $\{x \in E : f(x) < g(x)\}$ is open, and that $\{x \in E : f(x) = g(x)\}$ is closed. **[5]**

(d) Let $S$ be a set with at least two points and the discrete metric $d_{disc}$. Find the open ball $B_1(p)$, its closure, and the closed ball $\{x : d_{disc}(x, p) \le 1\}$. Deduce that the closure of an open ball need not equal the corresponding closed ball. **[5]**

---

## Question 4 (Completeness and compactness) [25 marks]

(a) Let $(E, d)$ be a metric space and $F \subset E$.
  (i) Prove that if $E$ is complete and $F$ is closed, then $F$ (with the restricted metric) is complete. **[3]**
  (ii) Prove that if $F$ is complete, then $F$ is closed in $E$. **[3]**

(b) In $(C[0,1], d_{\sup})$, let $f_n(x) = x^n$.
  (i) Compute $d_{\sup}(f_n, f_{2n})$. **[3]**
  (ii) Deduce that $(f_n)$ is not Cauchy, and hence has no convergent subsequence. What does this say about the closed unit ball of $C[0,1]$? **[2]**

(c) Let $K$ be a sequentially compact metric space, $E'$ a metric space, and $f : K \to E'$ a continuous bijection.
  (i) Prove that $f^{-1}$ is continuous, so $f$ is a homeomorphism. You may use that closed subsets of sequentially compact spaces are sequentially compact. **[4]**
  (ii) Show that $\varphi : [0, 2\pi[ \ \to \{z \in \mathbb C : |z| = 1\}$, $\varphi(t) = e^{it}$, is a continuous bijection but not a homeomorphism. Which hypothesis of (i) fails? **[2]**

(d) Let $K$ be a non-empty sequentially compact subset of a metric space $E$, and $x \in E$. Prove that there is $k_0 \in K$ with $d(x, k_0) = d(x, K)$. Show by an example that "sequentially compact" cannot be replaced by "closed and bounded". **[5]**

(e) Use the Heine–Borel Theorem to decide which of these subsets of $\mathbb R^2$ are sequentially compact: $\{(x, y) : x^2 + y^4 \le 1\}$; $\{(x, y) : xy = 1\}$; $\{(x,y) : 0 < x^2 + y^2 \le 1\}$. **[3]**
