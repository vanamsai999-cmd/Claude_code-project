# MATH6310 Metric Spaces and Topology: Mock Paper 1

*A practice paper written from the MATH6310 lecture notes (Sections 0–6) and their exercises.
It is **not** a real past paper, and I don't have the official exam format for this module, so
treat the length and mark split as a guide.*

**Time allowed: 2 hours.** Answer **all four** questions. Each question is worth 25 marks.
Notation follows the notes: $B_r^E(p)$ is the open ball, $F(S;T)$ is the set of functions $S \to T$, $\mathbb N = \{1,2,3,\dots\}$,
and $\|\cdot\|_2$ is the Euclidean norm.

---

## Question 1 (Metrics, balls and convergence) [25 marks]

(a) State the axioms (MS1), (MS2), (MS3) for a function $d : S \times S \to \mathbb R$ to be a metric on a set $S$. **[3]**

(b) Let $d$ be a metric on $S$, and define $d'(x,y) := \dfrac{d(x,y)}{1 + d(x,y)}$.
  (i) Show that the function $\alpha(t) = \dfrac{t}{1+t}$ is increasing on $[0,\infty)$ and satisfies $\alpha(s+t) \le \alpha(s) + \alpha(t)$ for $s, t \ge 0$. **[4]**
  (ii) Deduce that $d'$ is a metric on $S$, and that $(S, d')$ is bounded. **[4]**

(c) On $\mathbb R^2$ consider the metric
$$d_{TGV}(u,v) := \begin{cases} \|u\|_2 + \|v\|_2 & u \ne v,\\ 0 & u = v.\end{cases}$$
  (i) Describe the open ball $B_r(u)$ for $u \ne 0$, distinguishing the cases $r \le \|u\|_2$ and $r > \|u\|_2$. **[4]**
  (ii) Write down $B_1((2,0))$ and $B_3((2,0))$ explicitly. **[2]**
  (iii) Show that the singleton $\{u\}$ is open in $(\mathbb R^2, d_{TGV})$ for every $u \ne 0$, but $\{0\}$ is not open. **[3]**

(d) In $(\mathbb R^2, d_{TGV})$, decide (with proof) whether each sequence converges:
  (i) $x_n = (1/n, 0)$; (ii) $y_n = (1 + 1/n, 0)$. **[5]**

---

## Question 2 (Sets, functions and the real line) [25 marks]

(a) Define what it means for a set to be *countable*. Write down an explicit bijection $\mathbb N \to \mathbb Z$ and prove that it is a bijection. **[6]**

(b) (Cantor) Let $S$ be any set. Prove that there is no surjection $S \to \mathcal P(S)$. Deduce that $\mathcal P(\mathbb N)$ is uncountable. **[7]**

(c) Let $x_n = (-1)^n + \dfrac1n$ for $n \in \mathbb N$, and $A = \{x_n : n \in \mathbb N\}$.
  (i) Find $\sup A$ and $\inf A$, proving your answers. State whether each is attained. **[5]**
  (ii) Find $\limsup_{n\to\infty} x_n$ and $\liminf_{n\to\infty} x_n$. Does $(x_n)$ converge? **[3]**

(d) Let $f \in F(S;T)$ and $g \in F(T;U)$. Prove that if $g \circ f$ is injective then $f$ is injective. Give an example
showing that $g$ need not be injective. **[4]**

---

## Question 3 (Topology of metric spaces) [25 marks]

(a) Let $E$ be a metric space and $A \subset E$. Define: $A$ is *open*; $A$ is *closed*; the *closure* $\overline A$; the *interior* $A^\circ$;
the *boundary* $\partial A$. **[4]**

(b) In $\mathbb R$ with the standard metric, let $A = [0,1[ \ \cup\ \{2\}\ \cup\ (\mathbb Q \cap\, ]3,4[)$. Find $A^\circ$, $\overline A$ and $\partial A$. Brief justification is enough. **[6]**

(c) Let $f : E \to E'$ be a map between metric spaces that is continuous (in the $\varepsilon$–$\delta$ sense) at every point.
Prove that $f^{-1}(U)$ is open in $E$ for every open set $U \subset E'$. **[6]**

(d) On $\mathbb R$ define $d_{NS}(x,y) := |\tan^{-1} y - \tan^{-1} x|$.
  (i) Show that $d_{NS}$ is a metric. **[2]**
  (ii) Show that $d_{NS}$ is topologically equivalent to the standard metric. You may use the fact that $\tan : ]-\pi/2, \pi/2[ \to \mathbb R$ is a homeomorphism. **[3]**
  (iii) Show that $d_{NS}$ is **not** Lipschitz equivalent to the standard metric. **[2]**
  (iv) Show that $(\mathbb R, d_{NS})$ is not complete. Why does this not contradict (ii)? **[2]**

---

## Question 4 (Completeness and sequential compactness) [25 marks]

(a) State Banach's Contraction Mapping Theorem, including the definition of a strict contraction. **[3]**

(b) Let $E = [1, \infty[$ with the standard metric and $\varphi(x) = \dfrac12\left(x + \dfrac2x\right)$.
  (i) Show that $E$ is complete. **[2]**
  (ii) Show that $\varphi(E) \subset E$ and that $\varphi$ is a strict contraction on $E$. **[5]**
  (iii) Deduce that $\varphi$ has a unique fixed point in $E$, identify it, and compute the first three iterates $\varphi^{\circ n}(1)$, $n = 1,2,3$. **[3]**
  (iv) Explain why $\varphi$ is *not* a strict contraction on $]0,\infty[$. **[2]**

(c) Define what it means for $K \subset E$ to be *sequentially compact*, and prove that a sequentially compact subset of a metric space is closed and bounded. **[6]**

(d) Let $S = \mathbb N$ with the discrete metric. Show that $S$ is closed and bounded in itself but not sequentially compact. What does this say about the Heine–Borel Theorem? **[4]**
