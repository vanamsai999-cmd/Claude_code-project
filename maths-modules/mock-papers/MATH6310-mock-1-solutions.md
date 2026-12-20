# MATH6310 Mock Paper 1: Full solutions

*Written from the MATH6310 lecture notes; each argument has been checked carefully. Marking points are in brackets.*

---

## Question 1

**(a)** For all $x, y, z \in S$:
(MS1) $d(x,y) = 0 \iff x = y$ (equivalently (MS1a) $d(x,x) = 0$ and (MS1b) $d(x,y) = 0 \Rightarrow x = y$);
(MS2) $d(y,x) = d(x,y)$; (MS3) $d(x,z) \le d(x,y) + d(y,z)$.
(Non-negativity follows: $0 = d(x,x) \le d(x,y) + d(y,x) = 2d(x,y)$.) *[3]*

**(b)(i)** $\alpha(t) = 1 - \frac1{1+t}$, so $\alpha'(t) = (1+t)^{-2} > 0$ and $\alpha$ is increasing. *[1]*
For $s, t \ge 0$:
$$\alpha(s) + \alpha(t) = \frac{s}{1+s} + \frac{t}{1+t} \ \ge\ \frac{s}{1+s+t} + \frac{t}{1+s+t} = \frac{s+t}{1+s+t} = \alpha(s+t). \quad [3]$$

**(ii)** (MS1): $d'(x,y) = 0 \iff d(x,y) = 0 \iff x = y$. (MS2): inherited from $d$. *[1]*
(MS3): $d'(x,z) = \alpha(d(x,z)) \le \alpha(d(x,y) + d(y,z))$ since $\alpha$ is increasing and (MS3) holds for $d$;
then $\le \alpha(d(x,y)) + \alpha(d(y,z)) = d'(x,y) + d'(y,z)$ by subadditivity. *[2]*
Bounded: $0 \le d' < 1$ everywhere, so $\operatorname{diam}(S, d') \le 1$. *[1]*
*(This is the "associated bounded metric" of Exercise 3.3. Exam tip: the only trick is "increasing plus subadditive". Learn it.)*

**(c)(i)** For $v \ne u$, $d_{TGV}(u,v) = \|u\|_2 + \|v\|_2 \ge \|u\|_2$. So:
- if $r \le \|u\|_2$: no $v \ne u$ has distance $< r$, so $B_r(u) = \{u\}$;
- if $r > \|u\|_2$: $v \in B_r(u) \iff v = u$ or $\|v\|_2 < r - \|u\|_2$, so $B_r(u) = \{u\} \cup \{v : \|v\|_2 < r - \|u\|_2\}$,
  the point $u$ together with a Euclidean disc centred at the **origin**. *[4]*

*(Picture: every journey goes through "Paris" = the origin, like the French TGV network.)*

**(ii)** $\|(2,0)\|_2 = 2$. $B_1((2,0)) = \{(2,0)\}$; $B_3((2,0)) = \{(2,0)\} \cup \{v : \|v\|_2 < 1\}$. *[2]*

**(iii)** For $u \ne 0$, take $r = \|u\|_2 > 0$: then $B_r(u) = \{u\} \subset \{u\}$, so $\{u\}$ is open. *[1.5]*
For $u = 0$: $d_{TGV}(0,v) = \|v\|_2$, so $B_r(0)$ is the ordinary Euclidean disc. It contains $(r/2, 0) \ne 0$ for every $r > 0$,
so no ball about $0$ lies inside $\{0\}$, and $\{0\}$ is not open. *[1.5]*

**(d)(i)** $x_n \ne 0$, so $d_{TGV}(x_n, 0) = \|x_n\|_2 + 0 = 1/n \to 0$. So **$x_n \to 0$**. *[2]*
**(ii)** Suppose $y_n \to p$. If $p \ne 0$, then for large $n$ either $y_n = p$, which happens for at most one $n$, or
$d(y_n, p) = \|y_n\|_2 + \|p\|_2 \ge \|p\|_2 > 0$, so $d(y_n,p) \not\to 0$. If $p = 0$: $d(y_n, 0) = 1 + 1/n \to 1 \ne 0$.
So **$(y_n)$ does not converge** at all. In particular it does not converge to $(1,0)$, even though it does in the Euclidean metric
(there, $d(y_n,(1,0)) = \|y_n\|_2 + 1 \to 2$). *[3]*

---

## Question 2

**(a)** $S$ is countable if there is an injection $S \to \mathbb N$ (equivalently, $S$ is finite or in bijection with $\mathbb N$). *[1]*
Define $f : \mathbb N \to \mathbb Z$ by $f(n) = n/2$ for $n$ even and $f(n) = -(n-1)/2$ for $n$ odd. So $1 \mapsto 0$, $2 \mapsto 1$, $3 \mapsto -1$, $4 \mapsto 2$, … *[1]*
*Injective:* even $n$ give values $\ge 1$ and odd $n$ give values $\le 0$, so $f(n) = f(m)$ forces $n, m$ to have the same parity,
and then $n/2 = m/2$ or $(n-1)/2 = (m-1)/2$ gives $n = m$. *[2]*
*Surjective:* $k \ge 1$ has $k = f(2k)$; $k \le 0$ has $k = f(1 - 2k)$, where $1 - 2k \ge 1$ is odd. *[2]*

**(b)** Let $f : S \to \mathcal P(S)$ be any map and set $D = \{s \in S : s \notin f(s)\} \in \mathcal P(S)$. *[2]*
If $D = f(t)$ for some $t \in S$: if $t \in D$ then $t \notin f(t) = D$, a contradiction; if $t \notin D$ then, by the definition of $D$,
$t \in f(t) = D$, also a contradiction. So $D \notin \operatorname{Ran} f$, and $f$ is not surjective. *[3]*
If $\mathcal P(\mathbb N)$ were countable, it would be infinite (it contains every $\{n\}$), so there would be a bijection $\mathbb N \to \mathcal P(\mathbb N)$,
which is a surjection, contradicting the above. *[2]*

**(c)(i)** Even $n$: $x_n = 1 + 1/n \in \{3/2, 5/4, 7/6, \dots\}$, decreasing to 1. Odd $n$: $x_n = -1 + 1/n \in \{0, -2/3, -4/5, \dots\}$, decreasing to $-1$.
- **$\sup A = 3/2 = x_2$, attained.** Proof: even $n \ge 2$ gives $1 + 1/n \le 3/2$; odd $n$ gives $-1 + 1/n \le 0 < 3/2$. And $3/2 \in A$, so it is the maximum. *[2]*
- **$\inf A = -1$, not attained.** $-1$ is a lower bound since every $x_n > -1$ (we have $1/n > 0$, and even terms are $> 1$). It is the greatest lower bound:
  given $\varepsilon > 0$, choose an odd $n > 1/\varepsilon$; then $x_n = -1 + 1/n < -1 + \varepsilon$. It is not attained because $x_n > -1$ for all $n$. *[3]*

**(ii)** The even subsequence tends to 1 and the odd subsequence tends to $-1$, and every term belongs to one of them. So
$\limsup x_n = 1$ and $\liminf x_n = -1$. Since these differ, **$(x_n)$ does not converge**. *[3]*

**(d)** Suppose $f(s) = f(s')$. Then $g(f(s)) = g(f(s'))$, so $s = s'$ by the injectivity of $g \circ f$. Hence $f$ is injective. *[2]*
Example: $S = \{1\}$, $T = \{1, 2\}$, $U = \{1\}$, $f(1) = 1$, $g$ constant. Then $g \circ f$ is injective (its domain has one point), but $g(1) = g(2)$. *[2]*

---

## Question 3

**(a)** $A$ is *open* if for every $p \in A$ there is $r > 0$ with $B_r^E(p) \subset A$. $A$ is *closed* if $A^\complement$ is open
(equivalently, $A$ contains all its points of closure / the limits of its convergent sequences).
$\overline A$ is the set of points of closure: $p$ such that every ball about $p$ meets $A$ (equivalently, the smallest closed set containing $A$).
$A^\circ$ is the set of interior points: $p$ such that some ball about $p$ lies in $A$ (equivalently, the largest open subset of $A$).
$\partial A = \overline A \setminus A^\circ$. *[4]*

**(b)**
- $A^\circ = \,]0,1[$. Every point of $]0,1[$ has a small interval around it inside $A$. But $0$ has points $-\varepsilon \notin A$ nearby;
  $2$ is isolated; and every interval in $]3,4[$ contains irrationals, which are not in $A$. *[2]*
- $\overline A = [0,1] \cup \{2\} \cup [3,4]$. We add $1$ (the limit of $1 - 1/n$) and all of $[3,4]$ (since $\mathbb Q$ is dense, every point of $[3,4]$ is a limit of rationals in $]3,4[$),
  and nothing else, because the complement $]-\infty,0[\ \cup\ ]1,2[\ \cup\ ]2,3[\ \cup\ ]4,\infty[$ is open. *[2]*
- $\partial A = \overline A \setminus A^\circ = \{0, 1, 2\} \cup [3, 4]$. *[2]*

**(c)** Let $U \subset E'$ be open and $p \in f^{-1}(U)$. Then $f(p) \in U$, so there is $\varepsilon > 0$ with $B_\varepsilon^{E'}(f(p)) \subset U$. *[2]*
By continuity at $p$, there is $\delta > 0$ such that $d(x,p) < \delta \Rightarrow d'(f(x), f(p)) < \varepsilon$. *[2]*
So $x \in B_\delta^E(p) \Rightarrow f(x) \in B_\varepsilon^{E'}(f(p)) \subset U \Rightarrow x \in f^{-1}(U)$, i.e. $B_\delta^E(p) \subset f^{-1}(U)$.
Since $p$ was arbitrary, $f^{-1}(U)$ is open. *[2]*

**(d)(i)** $d_{NS}(x,y) = |g(y) - g(x)|$ with $g = \tan^{-1}$ injective, i.e. $d_{NS}$ is the metric induced by an injection into $(\mathbb R, |\cdot|)$.
(MS2) and (MS3) are inherited from $|\cdot|$. (MS1): $d_{NS}(x,y) = 0 \iff \tan^{-1}x = \tan^{-1}y \iff x = y$, by injectivity. *[2]*

**(ii)** $\tan^{-1} : (\mathbb R, d_{std}) \to (]-\pi/2,\pi/2[, d_{std})$ is a homeomorphism, and by construction it is an isometry
$(\mathbb R, d_{NS}) \to (]-\pi/2,\pi/2[, d_{std})$. Hence $\mathrm{id}_{\mathbb R} : (\mathbb R, d_{std}) \to (\mathbb R, d_{NS})$ factors as a homeomorphism followed by
the inverse of an isometry, so it is a homeomorphism. By definition, the metrics are topologically equivalent. *[3]*
*(Equivalently: $x_n \to p$ in $d_{std}$ iff $\tan^{-1}x_n \to \tan^{-1}p$, by the continuity of $\tan^{-1}$ and $\tan$.)*

**(iii)** If they were Lipschitz equivalent there would be $C$ with $|y - x| \le C\,|\tan^{-1} y - \tan^{-1} x|$ for all $x, y$. Take $x = 0$ and $y = n$:
$n \le C\,\tan^{-1} n < C\pi/2$ for all $n$, which is impossible. *[2]*

**(iv)** $x_n = n$: $d_{NS}(x_n, x_m) = |\tan^{-1} n - \tan^{-1} m| \to 0$ as $n, m \to \infty$ (since $\tan^{-1} n \to \pi/2$), so $(x_n)$ is $d_{NS}$-Cauchy.
If $x_n \to p$ in $d_{NS}$, then by (ii) $x_n \to p$ in the standard metric, which is impossible since $(n)$ is unbounded. So $(\mathbb R, d_{NS})$ is not complete. *[1.5]*
No contradiction: completeness is **not** a topological property. Topologically equivalent metrics have the same convergent sequences,
but not necessarily the same *Cauchy* sequences. Lipschitz equivalence would preserve Cauchyness (Exercise 5.1). *[0.5]*

---

## Question 4

**(a)** $\varphi \in F(E;E)$ is a *strict contraction* if there is $\alpha \in [0,1[$ with $d(\varphi(x), \varphi(y)) \le \alpha\, d(x,y)$ for all $x, y$.
**Theorem:** if $E$ is a (non-empty) complete metric space and $\varphi$ is a strict contraction, then there is a unique $a \in E$ with
$\varphi(a) = a$; moreover $\varphi^{\circ n}(x) \to a$ for every $x \in E$. *[3]*

**(b)(i)** $[1,\infty[$ is closed in $\mathbb R$ (its complement $]-\infty,1[$ is open), and $\mathbb R$ is complete. A closed subset of a complete space is complete:
a Cauchy sequence in $E$ converges in $\mathbb R$, and its limit lies in $E$ because $E$ is closed. *[2]*

**(ii)** *Into:* by AM–GM, $\varphi(x) = \frac12(x + 2/x) \ge \sqrt{x \cdot 2/x} = \sqrt2 \ge 1$, so $\varphi(E) \subset [\sqrt2,\infty[ \subset E$. *[2]*
*Contraction:* $\varphi'(x) = \frac12 - \frac1{x^2}$. For $x \ge 1$, $\frac1{x^2} \in\, ]0,1]$, so $\varphi'(x) \in [-\frac12, \frac12[$ and $|\varphi'(x)| \le \frac12$.
By the Mean Value Theorem, for $x, y \in E$: $|\varphi(x) - \varphi(y)| = |\varphi'(\xi)|\,|x - y| \le \frac12|x - y|$, with $\xi$ between $x$ and $y$ (so $\xi \in E$).
So $\varphi$ is a strict contraction with $\alpha = \frac12$. *[3]*

**(iii)** By the CMT there is a unique fixed point $a \in E$: $a = \frac12(a + 2/a) \iff a = 2/a \iff a^2 = 2$, so **$a = \sqrt2$** (the root $-\sqrt2 \notin E$). *[1.5]*
$\varphi(1) = 1.5$; $\varphi(1.5) = \frac12(1.5 + 1.3\dot3) = 1.41\dot6$; $\varphi(1.41\dot6) = \frac12\left(\frac{17}{12} + \frac{24}{17}\right) = \frac{577}{408} \approx 1.414216$.
(Converging fast to $\sqrt2 \approx 1.414214$. This is Newton's method for $x^2 - 2$.) *[1.5]*

**(iv)** On $]0,\infty[$, $|\varphi'(x)| = |\frac12 - \frac1{x^2}| \to \infty$ as $x \to 0^+$. For example $|\varphi(x) - \varphi(2x)| / |x| \to \infty$ as $x \to 0^+$, so there is no Lipschitz constant $< 1$ (indeed none at all).
(Also $]0,\infty[$ is not complete, but the question asks about contractivity.) *[2]*

**(c)** $K$ is sequentially compact if every sequence in $K$ has a subsequence converging to a limit **in $K$**. *[1]*
*Closed:* let $(x_n)$ in $K$ converge in $E$ to $a$. By sequential compactness some subsequence $x_{n_k} \to b \in K$. But subsequences of a convergent
sequence converge to the same limit, and limits are unique, so $a = b \in K$. Hence $K$ contains its limits, so it is closed. *[2]*
*Bounded:* suppose not. Pick $x_1 \in K$, and recursively choose $x_{k+1} \in K$ with $\operatorname{dist}_{\{x_1,\dots,x_k\}}(x_{k+1}) \ge 1$, which is possible since $K$ is unbounded.
Then $d(x_n, x_m) \ge 1$ for all $n \ne m$, so no subsequence is Cauchy and none converges, contradicting sequential compactness. *[3]*

**(d)** *Bounded:* $d \le 1$, so $\operatorname{diam} S \le 1$. *Closed:* every space is closed in itself (the complement is $\emptyset$, which is open). *[2]*
*Not sequentially compact:* $x_n = n$ has $d(x_n, x_m) = 1$ for $n \ne m$, so no subsequence is Cauchy and none converges. *[1]*
*Heine–Borel* ("closed and bounded $\iff$ sequentially compact") is a theorem about $\mathbb R^N$ with its norm metrics. It fails in general metric spaces:
the converse of (c) is false. *[1]*
