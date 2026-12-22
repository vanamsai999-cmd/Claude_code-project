# MATH6310 Metric Spaces and Topology: Mock Paper 2

*A practice paper written from the MATH6310 lecture notes (Sections 0–6) and their exercises.
It is **not** a real past paper. Treat the length and mark split as a guide.*

**Time allowed: 2 hours.** Answer **all four** questions. Each question is worth 25 marks.

Notation follows the notes:

- $B_r(p)$ is the open ball; $d_1$, $d_2$, $d_\infty$ are the usual metrics on $\mathbb R^n$.
- $C[0,1]$ is the set of continuous real functions on $[0,1]$, with $d_{\sup}(f,g) = \sup_{x}\lvert f(x) - g(x)\rvert$.

---

## Question 1 (Metrics) [25 marks]

(a) Show that
$$d_{int}(f,g) := \int_0^1 \lvert f(x) - g(x)\rvert\,dx$$
is a metric on $C[0,1]$. Explain where continuity is used, and give an example showing that $d_{int}$ fails to be a metric on the set of all bounded Riemann-integrable functions. **[7]**

(b) For $u \in \mathbb R^2$, prove that
$$\lVert u\rVert_\infty \le \lVert u\rVert_2 \le \lVert u\rVert_1 \le 2\lVert u\rVert_\infty.$$
Sketch the three open unit balls centred at $0$ on one diagram, and deduce that $d_1$, $d_2$, $d_\infty$ are Lipschitz equivalent. **[7]**

(c) On $S = \{0,1\}^n$, the Hamming distance $d_H(x,y)$ is the number of positions where $x$ and $y$ differ.
  (i) Prove the triangle inequality for $d_H$. **[3]**
  (ii) Compute $d_H(10110, 01100)$, and find the number of points in the closed ball $\{y : d_H(x, y) \le 1\}$ in $\{0,1\}^n$. **[2]**

(d) For a non-empty set $A$ in a metric space $(S,d)$, define $d(x, A) := \inf_{a\in A} d(x,a)$.
  (i) Prove that $\lvert d(x,A) - d(y,A)\rvert \le d(x,y)$ for all $x, y \in S$. **[4]**
  (ii) In $(\mathbb R^2, d_2)$, find $d((3,4), A)$, where $A$ is the closed unit disc. **[2]**

---

## Question 2 (Sets, sequences and the real line) [25 marks]

(a) Prove that $\mathbb N \times \mathbb N$ is countable, using the map $(m, n) \mapsto 2^m3^n$. Deduce that $\mathbb Q$ is countable. **[6]**

(b) Use a diagonal argument to prove that the set $\{0,1\}^{\mathbb N}$ of all infinite binary sequences is uncountable. **[5]**

(c) Define $x_1 = 1$ and $x_{n+1} = \sqrt{6 + x_n}$ for $n \ge 1$.
Prove that $(x_n)$ is increasing and bounded above by 3. Deduce that it converges, and find its limit. **[7]**

(d) Prove that every convergent sequence in a metric space is Cauchy. Give an example of a Cauchy sequence in $\mathbb Q$ (with $d(x,y) = \lvert x - y\rvert$) that does not converge in $\mathbb Q$, with justification. **[4]**

(e) Define uniform continuity. Show that $f(x) = x^2$ is uniformly continuous on $[0,1]$ but not on $\mathbb R$. **[3]**

---

## Question 3 (Open and closed sets, continuity) [25 marks]

(a) Let $E$ be a metric space. Prove that:
  (i) any union of open sets is open;
  (ii) the intersection of finitely many open sets is open.

Give an example showing that an infinite intersection of open sets need not be open. **[6]**

(b) Find the interior, the closure and the boundary of each set. Brief justification is enough.
  (i) $A = \{(x,y) : x^2 + y^2 < 1\} \cup \{(2,0)\}$ in $(\mathbb R^2, d_2)$.
  (ii) $B = \{1/n : n \in \mathbb N\}$ in $\mathbb R$. **[6]**

(c) Let $S$ have the discrete metric. Show that every subset of $S$ is both open and closed, and that every function from $(S, d_{disc})$ to any metric space is continuous. **[4]**

(d) Define what it means for a subset $D$ to be *dense* in $E$, and for $E$ to be *separable*. Prove that $\mathbb Q$ is dense in $\mathbb R$, and hence that $\mathbb R$ is separable. **[4]**

(e) Let $\iota$ denote the identity map. Show that $\iota : (\mathbb R, d_{disc}) \to (\mathbb R, \lvert\cdot\rvert)$ is continuous, but $\iota : (\mathbb R, \lvert\cdot\rvert) \to (\mathbb R, d_{disc})$ is not. What does this say about the two metrics? **[5]**

---

## Question 4 (Completeness and compactness) [25 marks]

(a) State Cantor's Intersection Theorem. Show, with the examples $F_n = [n, \infty)$ and $F_n = \,]0, 1/n[$ in $\mathbb R$, that neither the
closedness hypothesis nor the diameter hypothesis can be dropped. **[6]**

(b) You may assume that $(C[0,1], d_{\sup})$ is complete. Define $T : C[0,1] \to C[0,1]$ by
$$(Tf)(x) = 1 + \int_0^x \frac{t\,f(t)}{2}\,dt.$$
  (i) Show that $T$ is a strict contraction with constant $\frac14$. **[3]**
  (ii) Deduce that $T$ has a unique fixed point $f^*$. By differentiating the fixed-point equation, identify $f^*$ explicitly. **[3]**
  (iii) Starting from $f_0 \equiv 1$, compute $f_1 = Tf_0$ and $f_2 = Tf_1$. Compare them with the Taylor series of $f^*$, and give a bound for $d_{\sup}(f_2, f^*)$ in terms of $d_{\sup}(f_0, f_1)$. **[2]**

(c) Prove that if $K \subset E$ is sequentially compact and $f : E \to E'$ is continuous, then $f(K)$ is sequentially compact.
Deduce that a continuous $f : K \to \mathbb R$ on a non-empty sequentially compact $K$ attains its maximum. **[6]**

(d) Let $C$ be the Cantor middle-thirds set.
  (i) Explain why $C$ is sequentially compact. **[2]**
  (ii) Show that $\frac14 \in C$, by finding its ternary expansion. **[3]**
