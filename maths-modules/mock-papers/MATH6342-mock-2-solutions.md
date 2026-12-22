# MATH6342 Mock Paper 2: Solutions

All the algebra was checked with sympy. Marks are shown in *[ ]*.

---

## Question 1

**(a)** $sI - A = \begin{bmatrix} s & -1 \\ 6 & s+5\end{bmatrix}$, with $\det = s^2 + 5s + 6 = (s+2)(s+3)$.
$$(sI-A)^{-1}B = \frac{1}{s^2+5s+6}\begin{bmatrix} s+5 & 1 \\ -6 & s\end{bmatrix}\begin{bmatrix}0\\1\end{bmatrix} = \frac{1}{s^2+5s+6}\begin{bmatrix}1\\ s\end{bmatrix}.$$
So
$$T(s) = \begin{bmatrix}1 & 2\end{bmatrix}\frac{1}{s^2+5s+6}\begin{bmatrix}1\\ s\end{bmatrix} = \mathbf{\frac{2s+1}{s^2+5s+6}}.$$
Cross-multiplying $Y(s^2 + 5s + 6) = U(2s + 1)$ (with zero initial conditions) gives the ODE
$$y'' + 5y' + 6y = 2u' + u.$$
*[5]*

**(b)** $J = 2I + N$ with $N = \begin{bmatrix}0&1\\0&0\end{bmatrix}$ and $N^2 = 0$.

- Because $2I$ commutes with $N$, $\exp(t(2I + N)) = \exp(2tI)\exp(tN)$. For commuting matrices, the exponential series multiply like scalars: $e^{X+Y} = e^Xe^Y$ when $XY = YX$.
- $\exp(2tI) = e^{2t}I$, and $\exp(tN) = I + tN$, because the series stops: $N^2 = 0$.

Hence
$$\exp(tJ) = e^{2t}\begin{bmatrix}1 & t\\ 0 & 1\end{bmatrix}.$$
*[5]*

**(c)**

- (i) $\det(sI - A) = (s-1)^2 - 4 = (s-3)(s+1)$, so $\lambda = 3, -1$.
  - $\lambda = 3$: $\begin{bmatrix}-2&2\\2&-2\end{bmatrix}X = 0$ gives $X = \frac{1}{\sqrt2}(1,1)^\top$.
  - $\lambda = -1$: $\begin{bmatrix}2&2\\2&2\end{bmatrix}X = 0$ gives $X = \frac{1}{\sqrt2}(1,-1)^\top$.

  These are orthogonal, as expected for a symmetric matrix (Proposition 0.53). *[3]*
- (ii) $U = \frac1{\sqrt2}\begin{bmatrix}1&1\\1&-1\end{bmatrix}$ and $\Delta = \operatorname{diag}(3, -1)$, with $U^\top U = I$. Then
$$\exp(tA) = U\begin{bmatrix}e^{3t}&0\\0&e^{-t}\end{bmatrix}U^\top = \frac12\begin{bmatrix}e^{3t}+e^{-t} & e^{3t}-e^{-t}\\ e^{3t}-e^{-t} & e^{3t}+e^{-t}\end{bmatrix}.$$
  Check: at $t = 0$ this gives $I$ ✓. *[3]*

**(d)** $CA = \begin{bmatrix}1&1\end{bmatrix}\begin{bmatrix}0&1\\-2&-3\end{bmatrix} = \begin{bmatrix}-2&-2\end{bmatrix}$, so
$$Q = \begin{bmatrix}1&1\\-2&-2\end{bmatrix}.$$
The rows are proportional, so $\operatorname{rank} Q = 1 < 2$: the system is **not observable**.

$(sI - A)^{-1}B = \dfrac{1}{(s+1)(s+2)}\begin{bmatrix}1\\ s\end{bmatrix}$, so
$$C(sI-A)^{-1}B = \frac{s+1}{(s+1)(s+2)} = \frac{1}{s+2}.$$
There is a **pole–zero cancellation**: the mode $e^{-t}$ (eigenvalue −1) never shows up in the output. Indeed $C$ is orthogonal to that eigenvector: $(1,1)\cdot(1,-1) = 0$. That is exactly the rank deficiency of $Q$. The transfer function has degree 1, while $A$ is $2\times2$. *[5]*

**(e)**

- (i) $K = K^\top$. Its leading minors are $2 > 0$ and $\det K = 3 > 0$. Its eigenvalues are $1$ and $3$, both positive. Either way, by Lemma 0.54, $K$ is positive definite. *[2]*
- (ii) $A^\top K = \begin{bmatrix}-1&0\\1&-2\end{bmatrix}\begin{bmatrix}2&1\\1&2\end{bmatrix} = \begin{bmatrix}-2&-1\\0&-3\end{bmatrix}$, and $KA = (A^\top K)^\top = \begin{bmatrix}-2&0\\-1&-3\end{bmatrix}$.

  So $Q = -(A^\top K + KA) = \begin{bmatrix}4&1\\1&6\end{bmatrix}$. Its minors are $4 > 0$ and $23 > 0$, so $Q$ is positive definite. By Lyapunov's criterion (Theorem 0.55), all solutions of $X' = AX$ are bounded on $(0,\infty)$. This is consistent with the eigenvalues of $A$, which are $-1$ and $-2$. *[2]*

---

## Question 2

**(a)**
$$\mathcal L(te^{at})(s) = \int_0^\infty t e^{-(s-a)t}dt.$$
Integrate by parts with $u = t$ and $dv = e^{-(s-a)t}dt$. For $s > a$, the boundary term $\left[-\frac{t e^{-(s-a)t}}{s-a}\right]_0^\infty$ is 0, leaving
$$\frac{1}{s-a}\int_0^\infty e^{-(s-a)t}dt = \mathbf{\frac{1}{(s-a)^2}}, \qquad s > a.$$
*[4]*

**(b)** $\int_0^\infty H(t-b)f(t-b)e^{-st}dt = \int_b^\infty f(t-b)e^{-st}dt$. Substitute $\tau = t - b$:
$$\int_0^\infty f(\tau)e^{-s(\tau+b)}d\tau = e^{-bs}\mathcal L(f)(s).$$
Now $g(t) = H(t-2)(t-2)$, i.e. $f(t) = t$ with $b = 2$, so
$$\mathcal L(g) = \mathbf{\frac{e^{-2s}}{s^2}}.$$
*[4]*

**(c)** Write $\bar y = \mathcal L(y)$. Transforming gives $s^2\bar y - s\cdot0 - 2 + 4\bar y = \dfrac8s$, so
$$\bar y = \frac{2 + 8/s}{s^2+4} = \frac{2s+8}{s(s^2+4)}.$$
Partial fractions: $\dfrac{2s+8}{s(s^2+4)} = \dfrac{\alpha}{s} + \dfrac{\beta s + \gamma}{s^2+4}$.

- At $s = 0$: $8 = 4\alpha$, so $\alpha = 2$.
- Comparing coefficients: $s^2$: $0 = \alpha + \beta$, so $\beta = -2$; $s$: $2 = \gamma$.

So
$$\bar y = \frac2s - \frac{2s}{s^2+4} + \frac{2}{s^2+4},$$
and by Lerch's theorem
$$y(t) = 2 - 2\cos 2t + \sin 2t.$$
Check: $y(0) = 0$ ✓, $y'(0) = 4\sin0 + 2\cos 0 = 2$ ✓, and $y'' + 4y = (8\cos2t - 4\sin2t) + (8 - 8\cos2t + 4\sin2t) = 8$ ✓. *[8]*

**(d)** Transforming, with zero initial values: $s\bar x = \bar v$ and $s\bar v = -2\bar x - 3\bar v + \dfrac1s$. So $(s^2 + 3s + 2)\bar x = \dfrac1s$, giving
$$\bar x = \frac{1}{s(s+1)(s+2)} = \frac{1/2}{s} - \frac{1}{s+1} + \frac{1/2}{s+2}.$$
(Cover-up rule: at $s = 0$ the coefficient is $\frac12$; at $s = -1$ it is $\frac{1}{(-1)(1)} = -1$; at $s = -2$ it is $\frac{1}{(-2)(-1)} = \frac12$.) Hence
$$x(t) = \tfrac12 - e^{-t} + \tfrac12 e^{-2t}.$$
*[6]*

**(e)** $x(t) \to \mathbf{\tfrac12}$ as $t \to \infty$, because both exponentials decay.

The transfer function from the input $u$ to $x$ is $T(s) = \dfrac{1}{s^2+3s+2}$, which is stable. For a stable $T$ driven by the unit step $u = 1$, the output settles at the DC gain $T(0) = \tfrac12$. (Equivalently, $\lim_{s\to0} s\bar x(s) = \tfrac12$.) *[3]*

---

## Question 3

**(a)**

- (i) $G_2G_1 = \dfrac{s+3}{(s+1)(s+2)}$. Stable: proper, with poles −1 and −2.
- (ii) $G_1 + G_2 = \dfrac{(s+2) + (s+3)(s+1)}{(s+1)(s+2)} = \dfrac{s^2+5s+5}{(s+1)(s+2)}$. Stable (proper, with degree 2 over degree 2).
- (iii) $\dfrac{G_1}{1+G_1G_2} = \dfrac{\frac{1}{s+1}}{\frac{(s+1)(s+2)+(s+3)}{(s+1)(s+2)}} = \dfrac{s+2}{s^2+4s+5}$. The poles are $-2 \pm i$, so it is stable.

*[5]*

**(b)**

- (i) Here $a = b = 3$ and $c = k$. We need $k > 0$ and $3\cdot3 > k$, so **$0 < k < 9$**. *[3]*
- (ii) $s^3 + 3s^2 + 3s + 9 = s^2(s+3) + 3(s+3) = (s+3)(s^2+3)$, with roots $-3$ and $\pm i\sqrt3$.

  Two roots lie **on the imaginary axis**, so the polynomial is not stable: a closed loop with this denominator would oscillate indefinitely at frequency $\sqrt3$. As $k$ increases through 9, this pair of roots crosses into the right half-plane. *[3]*

**(c)** Divide first: $T(s) = 1 + \dfrac{3}{s^2+3s+2}$. Take $D = 1$, and realise the strictly proper part with a companion matrix:
$$A = \begin{bmatrix}0&1\\-2&-3\end{bmatrix},\quad B = \begin{bmatrix}0\\1\end{bmatrix},\quad C = \begin{bmatrix}3 & 0\end{bmatrix},\quad D = 1.$$
Check: $C(sI-A)^{-1}B = \dfrac{3}{s^2+3s+2}$ ✓.

$D \ne 0$ because $T$ is proper but **not strictly proper**: $T(s) \to 1$ as $s \to \infty$, whereas $C(sI-A)^{-1}B \to 0$. So a direct feedthrough term is needed. *[5]*

**(d)** $T(i) = \dfrac{1}{(1+i)^2} = \dfrac{1}{2i} = -\dfrac i2$.

- The gain is $\lvert T(i)\rvert = \dfrac{1}{\lvert1+i\rvert^2} = \mathbf{\tfrac12}$.
- The phase is $\varphi(1) = \arg T(i) = -2\arg(1+i) = -2\cdot\dfrac\pi4 = \mathbf{-\dfrac\pi2}$.

So a sinusoid of frequency 1 comes out with half the amplitude, lagging by a quarter period. *[4]*

**(e)** $\dfrac{1}{(s+1)(s+3)} = \dfrac{1/2}{s+1} - \dfrac{1/2}{s+3}$, so
$$h(t) = \tfrac12\left(e^{-t} - e^{-3t}\right) \ge 0.$$
Then
$$\int_0^\infty \lvert h\rvert\,dt = \tfrac12\left(1 - \tfrac13\right) = \mathbf{\tfrac13} < \infty.$$
An absolutely integrable impulse response means the system is BIBO stable: $\lvert y(t)\rvert = \left\lvert\int_0^t h(t-\tau)u(\tau)\,d\tau\right\rvert \le \tfrac13\sup\lvert u\rvert$. This agrees with the poles −1 and −3 being in the LHP. *[5]*

---

## Question 4

**(a)** $T = \dfrac{\frac{1}{s(s+1)}}{1 + \frac{k}{s(s+1)}} = \dfrac{1}{s^2 + s + k}$.

A real quadratic $s^2 + \beta s + \gamma$ is stable if and only if $\beta, \gamma > 0$. (Proposition 0.43 gives necessity; for quadratics the condition is also sufficient, since the roots have sum $-\beta$ and product $\gamma$.) So **$k > 0$**. *[4]*

**(b)** $T = \dfrac{1}{(s-1)^2 + a + cs} = \dfrac{1}{s^2 + (c-2)s + (1+a)}$. This is stable if and only if **$c > 2$ and $a > -1$**. For example, $a = 0$ and $c = 3$ give $s^2 + s + 1$. *[5]*

**(c)**

- (i) $GK = \dfrac{as + b}{s(s+1)}$, so $1 + GK = \dfrac{s^2 + (1+a)s + b}{s(s+1)}$. Then
$$T = \frac{G}{1+GK} = \frac{s}{s^2 + (1+a)s + b}, \qquad \frac{GK}{1+GK} = \frac{as + b}{s^2 + (1+a)s + b}.$$
  Both are proper, with the same denominator, so both are stable if and only if **$a > -1$ and $b > 0$**. *[4]*
- (ii) $\left.\dfrac{GK}{1+GK}\right\rvert_{s=0} = \dfrac{b}{b} = 1$.

  The complementary transfer function maps the reference signal to the output. With DC gain 1, a constant reference is tracked with **zero steady-state error**. This is the effect of the integral term $b/s$: a pure proportional controller gives DC gain $\frac{a}{1+a} < 1$. *[2]*

**(d)**

- (i) $P$ and $Q$ are proper, with their only pole at −1, so $P, Q \in \mathcal S$. Also $P/Q = \dfrac{1}{s-2} = G$ ✓.

  We need $PX + QY = \dfrac{X + (s-2)Y}{s+1} = 1$, i.e. $X + (s-2)Y = s + 1$. This gives $Y = 1$ and $X = 3$, so **$X = 3$, $Y = 1$**, and $P$, $Q$ are coprime. *[4]*
- (ii) $K = X/Y = 3$. With $GK = \dfrac{3}{s-2}$, we get $1 + GK = \dfrac{s+1}{s-2}$, and so:
$$\frac{1}{1+GK} = \frac{s-2}{s+1},\quad \frac{G}{1+GK} = \frac{1}{s+1},\quad \frac{K}{1+GK} = \frac{3(s-2)}{s+1},\quad \frac{GK}{1+GK} = \frac{3}{s+1}.$$
  All four are proper, with their only pole at −1, so the SFL is **internally stable**. *[2]*

**(e)** $GK = \dfrac{1}{s+5}$ looks harmless, but compute the full set of transfer functions:
$$\frac{G}{1+GK} = \frac{\frac{1}{s-2}}{\frac{s+6}{s+5}} = \frac{s+5}{(s-2)(s+6)},$$
which has a pole at $+2$. So the loop is **not internally stable**: an input disturbance entering at the plant excites the unstable mode $e^{2t}$, which the cancellation merely hides from $GK$. In practice the cancellation is never exact (the plant's pole is not exactly 2), and then even $\frac{GK}{1+GK}$ blows up. Unstable poles must never be cancelled by controller zeros. *[4]*
