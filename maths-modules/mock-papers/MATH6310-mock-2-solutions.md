# MATH6310 Mock Paper 2: Solutions

The proofs follow the arguments in the lecture notes. The computations (the contraction iterates, the sequence, the ternary digits) were checked by computer. Marks are shown in *[ ]*.

---

## Question 1

**(a)** Each axiom in turn:

- **(MS1)** $d_{int}(f,g) \ge 0$ because the integrand is non-negative. If $f = g$, the integral is 0.
- Conversely, suppose $d_{int}(f,g) = 0$, and suppose $h = \lvert f - g\rvert$ were not identically zero, say $h(x_0) = \eta > 0$. Because $h$ is **continuous**, there is $\delta > 0$ with $h > \eta/2$ on an interval $I \ni x_0$ of length at least $\delta$ inside $[0,1]$. Then $\int_0^1 h \ge \eta\delta/2 > 0$, a contradiction. So $f = g$. This is where continuity is needed.
- **(MS2)** Symmetry holds because $\lvert f - g\rvert = \lvert g - f\rvert$.
- **(MS3)** The triangle inequality holds because $\lvert f - h\rvert \le \lvert f - g\rvert + \lvert g - h\rvert$ pointwise, and integration is linear and monotone.

*Failure without continuity:* let $f = 0$, and let $g$ be 0 except $g(\tfrac12) = 1$. Then $g \ne f$, but $d_{int}(f,g) = 0$, so (MS1) fails. *[7]*

**(b)** Write $u = (a, b)$ and $M = \max(\lvert a\rvert, \lvert b\rvert)$.

- $M^2 \le a^2 + b^2$, so $\lVert u\rVert_\infty \le \lVert u\rVert_2$.
- $a^2 + b^2 \le (\lvert a\rvert + \lvert b\rvert)^2$, so $\lVert u\rVert_2 \le \lVert u\rVert_1$.
- $\lvert a\rvert + \lvert b\rvert \le 2M$, so $\lVert u\rVert_1 \le 2\lVert u\rVert_\infty$.

*Sketch:* the $d_1$ unit ball is the diamond with vertices $(\pm1, 0)$ and $(0, \pm1)$. It sits inside the $d_2$ ball (the unit disc), which sits inside the $d_\infty$ ball (the square $]-1,1[^2$). The square in turn sits inside the diamond scaled by 2.

Applying the inequalities to $u - v$ gives $d_\infty \le d_2 \le d_1 \le 2d_\infty$. So each metric is bounded above and below by constant multiples of the others, which is the definition of **Lipschitz equivalence**. *[7]*

**(c)**

- (i) Let $D(x,y)$ be the set of positions where $x$ and $y$ differ. If $x_i \ne z_i$, then $x_i \ne y_i$ or $y_i \ne z_i$ (otherwise $x_i = y_i = z_i$). So $D(x,z) \subseteq D(x,y) \cup D(y,z)$, and taking sizes gives $d_H(x,z) \le d_H(x,y) + d_H(y,z)$. *[3]*
- (ii) Comparing $10110$ with $01100$, the positions 1, 2 and 4 differ, so **$d_H = 3$**. The closed ball of radius 1 contains $x$ itself plus the $n$ strings obtained by flipping one bit: **$n + 1$ points**. *[2]*

**(d)**

- (i) For every $a \in A$: $d(x,A) \le d(x,a) \le d(x,y) + d(y,a)$. Taking the infimum over $a$ gives $d(x,A) \le d(x,y) + d(y,A)$, so $d(x,A) - d(y,A) \le d(x,y)$. Swapping $x$ and $y$ gives the other sign. Hence $\lvert d(x,A) - d(y,A)\rvert \le d(x,y)$: the map $x \mapsto d(x,A)$ is 1-Lipschitz, and in particular continuous. *[4]*
- (ii) $\lVert(3,4)\rVert_2 = 5$. The nearest point of the disc lies on the ray towards the origin, at $(3/5, 4/5)$, so $d((3,4), A) = 5 - 1 = \mathbf 4$.

  To justify this: for $\lVert a\rVert \le 1$, $\lVert(3,4) - a\rVert \ge 5 - \lVert a\rVert \ge 4$ (by the reverse triangle inequality), and equality holds at $a = (3/5, 4/5)$. *[2]*

---

## Question 2

**(a)**

- **Injective:** if $2^m3^n = 2^{m'}3^{n'}$, then by unique prime factorisation $m = m'$ and $n = n'$. So the map is an injection $\mathbb N\times\mathbb N \to \mathbb N$.
- An infinite subset of $\mathbb N$ is countable: list its elements in increasing order. So $\mathbb N\times\mathbb N$ is in bijection with its (infinite) image, and is **countable**.
- For $\mathbb Q$: the map $\mathbb Z \times \mathbb N \to \mathbb Q$, $(p, q) \mapsto p/q$, is a surjection, and $\mathbb Z \times \mathbb N$ is countable ($\mathbb Z \sim \mathbb N$, so $\mathbb Z\times\mathbb N \sim \mathbb N\times\mathbb N$). A surjective image of a countable set is countable (choose one preimage for each rational: this gives an injection into a countable set). $\mathbb Q$ is infinite, so it is countable. *[6]*

**(b)** Suppose $\{0,1\}^{\mathbb N}$ were countable, listed as $s^{(1)}, s^{(2)}, \dots$, where $s^{(k)} = (s^{(k)}_1, s^{(k)}_2, \dots)$.

Define $t_k = 1 - s^{(k)}_k$. Then the sequence $t$ differs from $s^{(k)}$ in its $k$-th entry, for every $k$, so $t$ is not in the list. This contradicts the assumption, so the set is **uncountable**. *[5]*

**(c)**

- **Bounded by 3 (induction):** $x_1 = 1 < 3$. If $x_n < 3$, then $x_{n+1} = \sqrt{6 + x_n} < \sqrt9 = 3$.
- **Increasing:**
$$x_{n+1} - x_n = \sqrt{6+x_n} - x_n = \frac{6 + x_n - x_n^2}{\sqrt{6+x_n} + x_n} = \frac{(3 - x_n)(2 + x_n)}{\sqrt{6+x_n} + x_n} > 0,$$
  because $0 < x_n < 3$ (positivity is also by induction).
- An increasing sequence that is bounded above converges, to its supremum (the completeness of $\mathbb R$). Let $L = \lim x_n$. By continuity of $\sqrt{\cdot}$, $L = \sqrt{6 + L}$, so $L^2 - L - 6 = 0$, i.e. $(L - 3)(L + 2) = 0$. Since $L \ge 1$, **$L = 3$**. (Numerically: $2.646, 2.940, 2.990, 2.998, \dots$) *[7]*

**(d)** Suppose $x_n \to x$. Given $\varepsilon > 0$, choose $N$ with $d(x_n, x) < \varepsilon/2$ for $n \ge N$. Then for $m, n \ge N$:
$$d(x_m, x_n) \le d(x_m, x) + d(x, x_n) < \varepsilon.$$
So $(x_n)$ is Cauchy.

*Example:* let $q_n$ be the decimal expansion of $\sqrt2$ truncated to $n$ places ($1, 1.4, 1.41, 1.414, \dots$). Then $\lvert q_m - q_n\rvert \le 10^{-\min(m,n)}$, so $(q_n)$ is Cauchy in $\mathbb Q$. In $\mathbb R$, $q_n \to \sqrt2$, and limits are unique, so if $(q_n)$ converged in $\mathbb Q$, its limit would be $\sqrt2 \notin \mathbb Q$. Hence $(q_n)$ does not converge in $\mathbb Q$. *[4]*

**(e)** $f$ is **uniformly continuous** on $X$ if for every $\varepsilon > 0$ there is a $\delta > 0$ such that, for all $x, y \in X$, $\lvert x - y\rvert < \delta$ implies $\lvert f(x) - f(y)\rvert < \varepsilon$. The point is that $\delta$ does not depend on $x$.

- On $[0,1]$: $\lvert x^2 - y^2\rvert = \lvert x + y\rvert\,\lvert x - y\rvert \le 2\lvert x - y\rvert$, so $\delta = \varepsilon/2$ works.
- On $\mathbb R$: take $\varepsilon = 1$. For any $\delta > 0$, let $x = 1/\delta$ and $y = x + \delta/2$. Then $\lvert x - y\rvert < \delta$, but $\lvert y^2 - x^2\rvert = \delta x + \delta^2/4 > 1$. So no single $\delta$ works. *[3]*

---

## Question 3

**(a)**

- (i) Let $U = \bigcup_\alpha U_\alpha$ and $x \in U$. Then $x \in U_\beta$ for some $\beta$, which is open, so $B_r(x) \subseteq U_\beta \subseteq U$ for some $r > 0$. Hence $U$ is open.
- (ii) Let $x \in U_1 \cap \dots \cap U_n$. For each $i$ there is $r_i > 0$ with $B_{r_i}(x) \subseteq U_i$. Let $r = \min_i r_i > 0$, which is positive because the minimum is over **finitely** many positive numbers. Then $B_r(x) \subseteq \bigcap U_i$.

*Example:* $\bigcap_{n\ge1}\,]-1/n, 1/n[\, = \{0\}$, which is not open in $\mathbb R$. In this case $\inf r_n = 0$. *[6]*

**(b)**

- (i) For $A$:
  - **Interior** = the open unit disc. It is open and contained in $A$. The point $(2,0)$ is not interior, since every ball around it contains points outside $A$.
  - **Closure** = the closed unit disc $\cup\, \{(2,0)\}$. Points on the unit circle are limits of interior points. $(2,0)$ is in $A$. Every other point has a ball missing $A$.
  - **Boundary** = closure minus interior = the unit circle $\cup\, \{(2,0)\}$.
- (ii) For $B$:
  - **Interior** $= \emptyset$. Every interval around $1/n$ contains irrational numbers, which are not in $B$.
  - **Closure** $= B \cup \{0\}$. We have $1/n \to 0$. Any other point $x \notin B$ has a neighbourhood missing $B$: for $x < 0$ or $x > 1$ this is clear, and for $1/(n+1) < x < 1/n$ use the gap between them.
  - **Boundary** $= B \cup \{0\}$.

*[6]*

**(c)** In the discrete metric, $B_{1/2}(x) = \{x\}$. So for any $U \subseteq S$ and $x \in U$, we have $B_{1/2}(x) \subseteq U$: every set is **open**. Every complement is therefore open too, so every set is also **closed**.

For any $f : S \to E'$ and any open $V \subseteq E'$, $f^{-1}(V)$ is a subset of $S$, hence open. So $f$ is **continuous**, by the preimage characterisation. (Equivalently, use $\delta = 1/2$ in the $\varepsilon$–$\delta$ definition.) *[4]*

**(d)** $D$ is **dense** in $E$ if $\overline D = E$, i.e. every ball in $E$ meets $D$. $E$ is **separable** if it has a countable dense subset.

*$\mathbb Q$ is dense in $\mathbb R$:* given $x$ and $r > 0$, choose $n \in \mathbb N$ with $1/n < r$ (the Archimedean property), and let $m = \lfloor nx\rfloor + 1$. Then $nx < m \le nx + 1$, so $x < m/n \le x + 1/n < x + r$. Hence $m/n \in B_r(x) \cap \mathbb Q$.

Since $\mathbb Q$ is countable (Q2(a)), $\mathbb R$ is **separable**. *[4]*

**(e)**

- **From $(\mathbb R, d_{disc})$:** every function out of a discrete space is continuous, by (c).
- **To $(\mathbb R, d_{disc})$:** the set $\{0\}$ is open in $(\mathbb R, d_{disc})$, but its preimage under $\iota$ is $\{0\}$, which is not open in $(\mathbb R, \lvert\cdot\rvert)$. So $\iota$ is not continuous in this direction. Alternatively, $1/n \to 0$ in $\lvert\cdot\rvert$, but $d_{disc}(1/n, 0) = 1 \not\to 0$.

*Meaning:* the discrete metric has strictly more open sets: its topology is strictly finer. So the two metrics are **not topologically equivalent**, and hence not Lipschitz equivalent either. *[5]*

---

## Question 4

**(a)** **Cantor's Intersection Theorem.** Let $E$ be complete, and let $F_1 \supseteq F_2 \supseteq \cdots$ be (a) non-empty, (b) closed subsets with (c) $\operatorname{diam} F_n \to 0$. Then $\bigcap_n F_n$ consists of exactly one point.

- **Dropping the diameter condition:** $F_n = [n, \infty)$ are non-empty, closed and nested, but $\operatorname{diam} F_n = \infty$, and $\bigcap F_n = \emptyset$. Any $x$ lies outside $F_n$ once $n > x$.
- **Dropping closedness:** $F_n = \,]0, 1/n[$ are non-empty and nested, with $\operatorname{diam} = 1/n \to 0$, but they are not closed, and $\bigcap F_n = \emptyset$. (The would-be limit point 0 is excluded.)

*[6]*

**(b)**

- (i) For $f, g \in C[0,1]$ and $x \in [0,1]$:
$$\lvert Tf(x) - Tg(x)\rvert \le \int_0^x \frac t2\lvert f(t) - g(t)\rvert\,dt \le d_{\sup}(f,g)\int_0^x\frac t2\,dt = \frac{x^2}{4}d_{\sup}(f,g) \le \frac14 d_{\sup}(f,g).$$
  Taking the supremum over $x$ gives $d_{\sup}(Tf, Tg) \le \tfrac14 d_{\sup}(f,g)$. ($Tf$ is continuous, indeed differentiable, by the fundamental theorem of calculus, so $T$ maps $C[0,1]$ into itself.) *[3]*
- (ii) $C[0,1]$ is complete and $T$ is a strict contraction, so Banach's theorem gives a **unique** fixed point $f^*$.

  From $f^*(x) = 1 + \int_0^x \frac{t f^*(t)}{2}dt$ we get $f^{*\prime}(x) = \frac x2 f^*(x)$ with $f^*(0) = 1$. Separating variables: $\ln f^* = x^2/4$, so **$f^*(x) = e^{x^2/4}$**. Check: $1 + \int_0^x \frac t2 e^{t^2/4}dt = 1 + [e^{t^2/4}]_0^x = e^{x^2/4}$ ✓. *[3]*
- (iii) $f_1(x) = 1 + \int_0^x \frac t2\,dt = 1 + \dfrac{x^2}{4}$, and $f_2(x) = 1 + \int_0^x \frac t2\left(1 + \frac{t^2}4\right)dt = 1 + \dfrac{x^2}{4} + \dfrac{x^4}{32}$.

  These are exactly the partial sums of the Taylor series $e^{x^2/4} = 1 + \dfrac{x^2}{4} + \dfrac{x^4}{32} + \cdots$

  *Error bound* (from the proof of Banach's theorem, with $\lambda = \frac14$): $d_{\sup}(f_n, f^*) \le \dfrac{\lambda^n}{1-\lambda}d_{\sup}(f_0, f_1)$. Here $d_{\sup}(f_0, f_1) = \frac14$, so $d_{\sup}(f_2, f^*) \le \dfrac{1/16}{3/4}\cdot\dfrac14 = \dfrac1{48}$. The true value is $e^{1/4} - (1 + \frac14 + \frac1{32}) \approx 0.0029$. *[2]*

**(c)** Let $(y_n)$ be a sequence in $f(K)$, with $y_n = f(x_n)$ for some $x_n \in K$. By sequential compactness, a subsequence $x_{n_k} \to x \in K$. By continuity, $y_{n_k} = f(x_{n_k}) \to f(x) \in f(K)$. So every sequence in $f(K)$ has a subsequence converging in $f(K)$: $f(K)$ is sequentially compact.

*Maximum:* $f(K) \subseteq \mathbb R$ is sequentially compact, hence closed and bounded (Proposition: sequentially compact implies closed and bounded). Being non-empty and bounded, it has a supremum $M$. There are $y_n \in f(K)$ with $y_n \to M$. Since $f(K)$ is closed, $M \in f(K)$, so $M = f(x_0)$ for some $x_0 \in K$. *[6]*

**(d)**

- (i) $C = \bigcap_n C_n$, where each $C_n$ is a finite union of closed intervals, hence closed. So $C$ is closed, and $C \subseteq [0,1]$ is bounded. By the **Heine–Borel Theorem**, a closed and bounded subset of $\mathbb R$ is sequentially compact. *[2]*
- (ii) $C$ is the set of $x \in [0,1]$ that have a ternary expansion using only the digits 0 and 2. For $\frac14$: multiplying by 3 repeatedly and taking integer parts gives
  - $3\cdot\frac14 = \frac34$: digit **0**;
  - $3\cdot\frac34 = \frac94 = 2 + \frac14$: digit **2**, and we are back to $\frac14$.

  So $\frac14 = 0.020202\ldots_3$. Check: $\sum_{k\ge1} 2\cdot9^{-k} = \frac{2/9}{1 - 1/9} = \frac14$ ✓. The expansion uses only the digits 0 and 2, so $\frac14 \in C$, even though $\frac14$ is never an endpoint of a removed interval. *[3]*
