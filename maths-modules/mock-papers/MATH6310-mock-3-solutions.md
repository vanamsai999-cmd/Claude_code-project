# MATH6310 Mock Paper 3: Solutions

Model answers in the notation of the lecture notes. Marks are shown in *[ ]*.

---

## Question 1

**(a)** Write $x = (x_1, x_2)$, $y = (y_1, y_2)$, $z = (z_1, z_2)$.

- **(MS1)** $d_\infty(x,y) \ge 0$ as a maximum of non-negative numbers. $d_\infty(x, y) = 0 \iff d_1(x_1,y_1) = 0 = d_2(x_2,y_2) \iff x_1 = y_1$ and $x_2 = y_2 \iff x = y$.
- **(MS2)** Symmetry follows from the symmetry of $d_1, d_2$.
- **(MS3)** For $i = 1, 2$: $d_i(x_i, z_i) \le d_i(x_i, y_i) + d_i(y_i, z_i) \le d_\infty(x, y) + d_\infty(y, z)$. Taking the maximum over $i$ gives $d_\infty(x,z) \le d_\infty(x,y) + d_\infty(y,z)$.

*[5]*

**(b)** For each $i$, $d_i(x^{(n)}_i, y_i) \le d_\infty(x^{(n)}, y) \le d_1(x^{(n)}_1, y_1) + d_2(x^{(n)}_2, y_2)$.

- ($\Rightarrow$) If $d_\infty(x^{(n)}, y) \to 0$, then each $d_i(x^{(n)}_i, y_i) \to 0$ by the left inequality (squeeze).
- ($\Leftarrow$) Given $\varepsilon > 0$, choose $N_i$ with $d_i(x^{(n)}_i, y_i) < \varepsilon$ for $n \ge N_i$. For $n \ge \max(N_1, N_2)$, $d_\infty(x^{(n)}, y) < \varepsilon$.

*[5]*

**(c)** Take $t := \min\{r - d(a,p),\ s - d(b,p)\}$. This is $> 0$ because $d(a,p) < r$ and $d(b,p) < s$.

If $x \in B_t(p)$, then $d(a, x) \le d(a, p) + d(p, x) < d(a,p) + t \le d(a,p) + r - d(a,p) = r$, so $x \in B_r(a)$. Similarly $d(b, x) < s$. Hence $B_t(p) \subset B_r(a) \cap B_s(b)$. (This shows that a finite intersection of open balls is open.) *[5]*

**(d)** Let $x, y \in A \cup B$.

- If both are in $A$, then $d(x,y) \le \operatorname{diam} A$; similarly if both are in $B$.
- If $x \in A$ and $y \in B$: $d(x,y) \le d(x,a) + d(a,b) + d(b,y) \le \operatorname{diam} A + d(a,b) + \operatorname{diam} B$.

In every case $d(x,y) \le \operatorname{diam} A + \operatorname{diam} B + d(a,b)$. Taking the supremum gives the result.

**Example:** $A = \{0\}$, $B = \{100\}$. Then $\operatorname{diam} A = \operatorname{diam} B = 0$, but $\operatorname{diam}(A \cup B) = 100$. (Equality holds in the estimate here, with $a = 0$, $b = 100$.) *[5]*

**(e)** Suppose $d'(f(x), f(y)) \le L\, d(x, y)$ for all $x, y$, with $L > 0$. Let $(x_n)$ be Cauchy and $\varepsilon > 0$. Choose $N$ with $d(x_m, x_n) < \varepsilon / L$ for $m, n \ge N$. Then $d'(f(x_m), f(x_n)) \le L\,d(x_m,x_n) < \varepsilon$, so $(f(x_n))$ is Cauchy.

**Counterexample:** $x_n = 1/n$ is Cauchy in $]0,1]$ (it converges in $\mathbb R$), but $g(x_n) = n$ is unbounded, so it is not Cauchy (Cauchy sequences are bounded, Q2(d)). So $g$ is continuous but not Lipschitz (not even uniformly continuous) on $]0,1]$. *[5]*

---

## Question 2

**(a)** If some $A_n$ is empty, drop it. If all are empty, the union is empty, hence countable. Each non-empty $A_n$ is countable, so there is a surjection $f_n : \mathbb N \to A_n$. Define
$$F : \mathbb N \times \mathbb N \to \bigcup_n A_n, \qquad F(n, m) = f_n(m).$$
$F$ is surjective: any $x$ in the union lies in some $A_n$, so $x = f_n(m)$ for some $m$. Composing with a bijection $\mathbb N \to \mathbb N \times \mathbb N$ gives a surjection from $\mathbb N$ onto the union, which is therefore countable. (This uses countably many choices of the $f_n$.) *[5]*

**(b)** Let $\mathcal F_n$ be the set of subsets of $\{1, \dots, n\}$. Each $\mathcal F_n$ is finite (it has $2^n$ elements), and $\mathcal F = \bigcup_n \mathcal F_n$, since a finite subset of $\mathbb N$ lies inside $\{1, \dots, \max F\}$ (or is empty). By (a), $\mathcal F$ is countable.

(Alternatively, $F \mapsto \sum_{k \in F} 2^{k-1}$ is a bijection $\mathcal F \to \mathbb N_0$, by uniqueness of binary expansions.)

There is no contradiction: $\mathcal P(\mathbb N)$ also contains all the *infinite* subsets, and those form an uncountable set. *[4]*

**(c)** Let $(x_n)$ be increasing and bounded above. The set $\{x_n\}$ is non-empty and bounded above, so $L = \sup_n x_n$ exists. Given $\varepsilon > 0$, $L - \varepsilon$ is not an upper bound, so $x_N > L - \varepsilon$ for some $N$. For $n \ge N$, $L - \varepsilon < x_N \le x_n \le L$, so $|x_n - L| < \varepsilon$. Hence $x_n \to L$. *[5]*

**(d)** Let $(x_n)$ be Cauchy. Take $\varepsilon = 1$: there is $N$ with $d(x_n, x_N) < 1$ for all $n \ge N$. Let $R = \max\{d(x_1, x_N), \dots, d(x_{N-1}, x_N), 1\}$. Then $d(x_n, x_N) \le R$ for all $n$, so $\{x_n\} \subset \overline{B}_R(x_N)$ is bounded. *[4]*

**(e)**

- (i) $|x_n| \le 1 + 1 \le 2$, so $(x_n)$ is a bounded real sequence. By Bolzano–Weierstrass it has a convergent subsequence. *[1]*
- (ii) $\sin(n\pi/2)$ cycles through $1, 0, -1, 0$ for $n \equiv 1, 2, 3, 0 \pmod 4$, and $(-1)^n/n \to 0$. So along the four residue classes mod 4, $x_n$ tends to $1, 0, -1, 0$ respectively. Every subsequence has infinitely many terms in at least one residue class, so any subsequential limit is one of these. The set of subsequential limits is **$\{-1, 0, 1\}$**. Hence $\limsup x_n = 1$ and $\liminf x_n = -1$, and $(x_n)$ diverges. *[3]*

**(f)** **Theorem (In $\mathbb R$, Open ≡ Countable union of intervals):** a subset $U \subset \mathbb R$ is open if and only if it is a countable union of pairwise disjoint open intervals (possibly unbounded). The intervals are the "components" of $U$.

For $U = \mathbb R \setminus \mathbb Z$: $U = \bigcup_{n \in \mathbb Z}\, ]n, n+1[$, a countable disjoint union of open intervals, so $U$ is open. (Equivalently, its complement $\mathbb Z$ is closed.) *[3]*

---

## Question 3

**(a)**

- (i) Recall: $x \in \overline A \iff B_r(x) \cap A \ne \emptyset$ for every $r > 0$ (equivalently, there is a sequence in $A$ converging to $x$).
  - ($\Leftarrow$) If $x \in \overline A$, then for each $n$ there is $a_n \in A$ with $d(x, a_n) < 1/n$. So $0 \le d(x, A) < 1/n$ for all $n$, giving $d(x,A) = 0$.
  - ($\Rightarrow$) If $d(x, A) = 0$, then for every $r > 0$, $r$ is not a lower bound of $\{d(x,a) : a \in A\}$. So some $a$ has $d(x,a) < r$, i.e. $B_r(x) \cap A \ne \emptyset$. Hence $x \in \overline A$.

  *[4]*
- (ii) Using $\overline A = \bigcap\{F : F \supset A,\ F \text{ closed}\}$ and De Morgan:
  $$\big(\overline A\big)^\complement = \bigcup\{F^\complement : F \supset A,\ F \text{ closed}\} = \bigcup\{U : U \subset A^\complement,\ U \text{ open}\} = \operatorname{Int}(A^\complement).$$
  This uses: $F$ is closed iff $U = F^\complement$ is open, and $F \supset A \iff F^\complement \subset A^\complement$. *[4]*

**(b)**

- (i) Let $x \in [0, \tfrac12[$ and $r = \tfrac12 - x > 0$. The ball in the subspace is $B^A_r(x) = \{y \in [0,1] : |y - x| < r\} = [0,1] \cap\, ]x - r, \tfrac12[ \ \subset [0, \tfrac12[$, since $y \ge 0$ automatically. So the set is open in $A$. It is not open in $\mathbb R$: every ball $]-r, r[$ about $0$ contains negative numbers. *[3]*
- (ii) **Theorem (Open sets of a metric subspace):** $V \subset A$ is open in $A$ if and only if $V = U \cap A$ for some open $U \subset E$. Here $[0, \tfrac12[ \ = \ ]-1, \tfrac12[ \ \cap [0,1]$ ✓. *[2]*
- (iii) For $n \in \mathbb Z$, $B^{\mathbb Z}_{1/2}(n) = \{m \in \mathbb Z : |m - n| < \tfrac12\} = \{n\}$. So singletons are open in $\mathbb Z$, and every subset, being a union of singletons, is open. *[2]*

**(c)** $h = g - f : E \to \mathbb R$ is continuous (a difference of continuous functions).

- $\{f < g\} = h^{-1}(]0, \infty[)$ is the preimage of an open set under a continuous map, so it is open (global continuity via open sets).
- $\{f = g\} = h^{-1}(\{0\})$, and $\{0\}$ is closed in $\mathbb R$. Preimages of closed sets under continuous maps are closed (global continuity via closed sets).

*[5]*

**(d)** $d_{disc}(x, p) = 1$ for $x \ne p$. So:

- $B_1(p) = \{x : d(x,p) < 1\} = \{p\}$.
- In a discrete space every set is closed, so $\overline{B_1(p)} = \{p\}$.
- The closed ball is $\{x : d(x,p) \le 1\} = S$.

Since $S$ has a point other than $p$, $\overline{B_1(p)} = \{p\} \ne S$. So in general the closure of an open ball is only *contained in* the closed ball. (In normed spaces they are equal.) *[5]*

---

## Question 4

**(a)**

- (i) Let $(x_n)$ be Cauchy in $F$. It is Cauchy in $E$, which is complete, so $x_n \to x \in E$. Then $x \in \overline F = F$ ($F$ closed). So $x_n \to x$ in $F$, and $F$ is complete. *[3]*
- (ii) Let $x \in \overline F$; choose $x_n \in F$ with $x_n \to x$. Convergent sequences are Cauchy, so $(x_n)$ is Cauchy in $F$. By completeness it converges to some $y \in F$. Limits in a metric space are unique, so $x = y \in F$. Hence $\overline F = F$, and $F$ is closed. *[3]*

**(b)**

- (i) $d_{\sup}(f_n, f_{2n}) = \sup_{x\in[0,1]} (x^n - x^{2n})$. Put $u = x^n \in [0,1]$: $\max_u (u - u^2) = \tfrac14$, attained at $u = \tfrac12$. So **$d_{\sup}(f_n, f_{2n}) = \tfrac14$** for every $n$. *[3]*
- (ii) Cauchy would need $d_{\sup}(f_m, f_n) < \tfrac14$ for all large $m, n$; taking $m = 2n$ contradicts (i). The same argument works for any subsequence $(f_{n_k})$. Given $k$, choose $k' > k$ with $n_{k'} \ge 2n_k$. On $[0,1]$, $x^{n_{k'}} \le x^{2n_k}$, so
  $$d_{\sup}(f_{n_k}, f_{n_{k'}}) \ge \sup_x \big(x^{n_k} - x^{2n_k}\big) = \tfrac14.$$
  So no subsequence is Cauchy, and hence no subsequence converges. (Alternatively: the pointwise limit is the discontinuous function $\mathbf 1_{\{1\}}$, so no subsequence converges uniformly to a continuous function.)

  Each $f_n$ lies in the closed unit ball $\{f : d_{\sup}(f, 0) \le 1\}$. So this ball is closed and bounded but **not sequentially compact**: Heine–Borel fails in infinite dimensions. *[2]*

**(c)**

- (i) Let $g = f^{-1}$. By global continuity via closed sets, it suffices to show $g^{-1}(F) = f(F)$ is closed in $E'$ for each closed $F \subset K$. $F$ is closed in a sequentially compact space, so it is sequentially compact. Its continuous image $f(F)$ is sequentially compact, hence closed (sequentially compact ⇒ closed and bounded). So $g$ is continuous, and $f$ is a homeomorphism. *[4]*
- (ii) $\varphi$ is continuous (cos and sin are continuous) and bijective (each point of the circle is $e^{it}$ for exactly one $t \in [0, 2\pi[$). But $\varphi^{-1}$ is not continuous at $1$: $z_n = e^{-i/n} \to 1 = \varphi(0)$, while $\varphi^{-1}(z_n) = 2\pi - 1/n \to 2\pi \ne 0$. The hypothesis that fails is that the domain $[0, 2\pi[$ is **not sequentially compact** (not closed in $\mathbb R$). *[2]*

**(d)** Let $\delta = d(x, K)$. For each $n$, choose $k_n \in K$ with $d(x, k_n) < \delta + 1/n$. By sequential compactness, a subsequence $k_{n_j} \to k_0 \in K$. The function $y \mapsto d(x, y)$ is continuous (indeed 1-Lipschitz), so $d(x, k_0) = \lim_j d(x, k_{n_j})$. Since $\delta \le d(x, k_{n_j}) < \delta + 1/n_j$, this limit is $\delta$. So $d(x, k_0) = d(x, K)$.

**Counterexample:** in $\mathbb N$ with the metric $d(m, n) = 1 + \lvert 1/m - 1/n\rvert$ for $m \ne n$ (and $0$ for $m = n$), let $K = \mathbb N \setminus \{1\}$ and $x = 1$.

- $K$ is closed and bounded: all distances are $\le 2$, and every point is isolated, so all sets are closed.
- $d(1, n) = 2 - 1/n$ for $n \ge 2$, so $d(1, K) = \inf_n (2 - 1/n) = 1$, but this is never attained.

(Closed and bounded is enough in $\mathbb R^n$, by Heine–Borel, so a counterexample must be in a non-Euclidean space.) *[5]*

**(e)** By Heine–Borel, a subset of $\mathbb R^2$ is sequentially compact if and only if it is closed and bounded.

- $\{x^2 + y^4 \le 1\}$ is closed (the preimage of $]-\infty, 1]$ under a continuous map) and bounded ($|x|, |y| \le 1$). **Sequentially compact.**
- $\{xy = 1\}$ is closed but unbounded (it contains $(n, 1/n)$). **Not sequentially compact.**
- The punctured disc is bounded but not closed: $(1/n, 0) \to (0,0) \notin$ the set. **Not sequentially compact.**

*[3]*
