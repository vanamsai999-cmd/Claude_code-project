# MATH6342 Mock Paper 3: Solutions

Every answer was checked with sympy. Marks are shown in *[ ]*.

---

## Question 1

**(a)**

- (i) $sI - A = \begin{bmatrix} s & -1 \\ 2 & s+2 \end{bmatrix}$, with $\det = s^2 + 2s + 2 = (s+1)^2 + 1$. So
  $$(sI - A)^{-1} = \frac{1}{(s+1)^2 + 1}\begin{bmatrix} s+2 & 1 \\ -2 & s \end{bmatrix}.$$
  *[3]*
- (ii) Use $\mathcal L(e^{-t}\cos t) = \dfrac{s+1}{(s+1)^2+1}$ and $\mathcal L(e^{-t}\sin t) = \dfrac{1}{(s+1)^2+1}$.
  - Write $s + 2 = (s+1) + 1$, so it gives $e^{-t}(\cos t + \sin t)$.
  - Write $s = (s+1) - 1$, so it gives $e^{-t}(\cos t - \sin t)$.

  Hence
  $$\exp(tA) = e^{-t}\begin{bmatrix} \cos t + \sin t & \sin t \\ -2\sin t & \cos t - \sin t \end{bmatrix}.$$
  Check: at $t = 0$ this is $I$, and differentiating at $t = 0$ gives $A$. *[4]*

**(b)** $J = -I + N$, where $N$ has 1s on the superdiagonal, $N^2$ has a single 1 in the top-right corner, and $N^3 = 0$. Since $-I$ and $N$ commute, $\exp(tJ) = e^{-t}\exp(tN) = e^{-t}(I + tN + \tfrac{t^2}{2}N^2)$:
$$\exp(tJ) = e^{-t}\begin{bmatrix} 1 & t & t^2/2 \\ 0 & 1 & t \\ 0 & 0 & 1 \end{bmatrix}.$$
Each entry is (polynomial) × $e^{-t}$, and $t^k e^{-t} \to 0$. So every entry, and hence the norm, tends to 0. This is consistent with the eigenvalue $-1$ lying in the left half-plane. *[5]*

**(c)** $e^{(t-\tau)A} = \operatorname{diag}\big(e^{-(t-\tau)}, e^{-2(t-\tau)}\big)$ and $X(0) = 0$, so
$$X(t) = \int_0^t \begin{bmatrix} e^{-(t-\tau)} \\ e^{-2(t-\tau)} \end{bmatrix} d\tau = \begin{bmatrix} 1 - e^{-t} \\ \tfrac12\big(1 - e^{-2t}\big) \end{bmatrix}.$$
As $t \to \infty$, $X(t) \to (1, \tfrac12)^\top = -A^{-1}B$, the equilibrium where $AX + B = 0$. *[5]*

**(d)** The leading minors are $2 > 0$, $\;4 - 1 = 3 > 0$, and $\det K = 2(4-1) + 1(-2) = 4 > 0$. All are positive, so $K$ is positive definite (Sylvester's criterion). The characteristic polynomial is $(2-\lambda)\big[(2-\lambda)^2 - 2\big]$, so the eigenvalues are $2$ and $2 \pm \sqrt2$, all positive ✓. *[4]*

**(e)** Let $K = \begin{bmatrix} k_1 & k_2 \\ k_2 & k_3\end{bmatrix}$. Then
$$A^\top K + KA = \begin{bmatrix} -4k_2 & k_1 - 2k_2 - 2k_3 \\ k_1 - 2k_2 - 2k_3 & 2k_2 - 4k_3 \end{bmatrix} = -I.$$

- $-4k_2 = -1$ gives $k_2 = \tfrac14$.
- $2k_2 - 4k_3 = -1$ gives $k_3 = \tfrac38$.
- $k_1 = 2k_2 + 2k_3 = \tfrac54$.

So $K = \begin{bmatrix} 5/4 & 1/4 \\ 1/4 & 3/8 \end{bmatrix}$. Its minors are $\tfrac54 > 0$ and $\det K = \tfrac{15}{32} - \tfrac1{16} = \tfrac{13}{32} > 0$, so $K$ is positive definite.

By Lyapunov's criterion, $V(X) = X^\top K X$ decreases along solutions ($\dot V = -\lVert X\rVert^2$). So every solution of $X' = AX$ is bounded on $(0, \infty)$ and in fact tends to 0. This agrees with the eigenvalues $-1 \pm i$ found in (a). *[4]*

---

## Question 2

**(a)** Write $\cos bt = \operatorname{Re} e^{ibt}$. For $s > a$,
$$\int_0^\infty e^{-st}e^{(a+ib)t}\,dt = \left[\frac{e^{-(s-a-ib)t}}{-(s-a-ib)}\right]_0^\infty = \frac{1}{s-a-ib} = \frac{s-a+ib}{(s-a)^2+b^2},$$
since $|e^{-(s-a-ib)t}| = e^{-(s-a)t} \to 0$. Taking real parts (with $s$ real) gives $\dfrac{s-a}{(s-a)^2+b^2}$. *[4]*

**(b)** Transform, using zero initial conditions: $(s^2 + 2s + 5)Y = \dfrac5s$, so
$$Y = \frac{5}{s(s^2+2s+5)} = \frac1s - \frac{s+2}{(s+1)^2 + 4} = \frac1s - \frac{s+1}{(s+1)^2+4} - \frac12\cdot\frac{2}{(s+1)^2+4}.$$
Hence
$$y(t) = 1 - e^{-t}\Big(\cos 2t + \tfrac12\sin 2t\Big).$$
Check: $y(0) = 1 - 1 = 0$, and $y'(0) = 1 - 1 = 0$ ✓. Also $y \to 1$, the steady state $5/5$. *[6]*

**(c)** **Convolution theorem:** if $f, g$ are of exponential order and $(f*g)(t) = \int_0^t f(\tau)g(t-\tau)\,d\tau$, then $\mathcal L(f*g) = \mathcal L(f)\,\mathcal L(g)$.

Here $\dfrac{1}{(s+1)(s+2)} = \mathcal L(e^{-t})\,\mathcal L(e^{-2t})$, so the inverse is
$$\int_0^t e^{-\tau}e^{-2(t-\tau)}\,d\tau = e^{-2t}\int_0^t e^{\tau}\,d\tau = e^{-2t}(e^t - 1) = e^{-t} - e^{-2t}.$$
Partial fractions: $\dfrac{1}{(s+1)(s+2)} = \dfrac{1}{s+1} - \dfrac{1}{s+2}$, which gives the same answer ✓. *[5]*

**(d)** $(s^2+4)Y = \dfrac{s}{s^2+4}$, so $Y = \dfrac{s}{(s^2+4)^2}$. Since $\mathcal L(t\sin 2t) = -\dfrac{d}{ds}\dfrac{2}{s^2+4} = \dfrac{4s}{(s^2+4)^2}$, we get
$$y(t) = \tfrac14\, t\sin 2t.$$
The input $\cos 2t$ is bounded (by 1), but the output oscillates with amplitude $t/4 \to \infty$. So the system is **not BIBO stable**: its poles $\pm 2i$ lie on the imaginary axis, not in the open left half-plane. This is **resonance**: driving the system at its natural frequency $\nu = 2$. *[5]*

**(e)** $\mathcal L^{-1}\big(\tfrac{1}{s+1}\big) = e^{-t}$, and by the shift theorem $e^{-3s}\mathcal L(f) = \mathcal L\big(H(t-3)f(t-3)\big)$. So
$$\mathcal L^{-1}\!\left(\frac{e^{-3s}}{s+1}\right) = H(t-3)\,e^{-(t-3)}.$$
Graph: zero for $0 \le t < 3$; it jumps to 1 at $t = 3$, then decays exponentially towards 0.

$e^{-3s}$ is a pure **time delay** of 3 units: the system's response is the same, just 3 time units later. *[5]*

---

## Question 3

**(a)** $sI - A = \begin{bmatrix} s+1 & 0 \\ -1 & s+2 \end{bmatrix}$, so $(sI-A)^{-1} = \dfrac{1}{(s+1)(s+2)}\begin{bmatrix} s+2 & 0 \\ 1 & s+1\end{bmatrix}$. Then $(sI - A)^{-1}B = \dfrac{1}{(s+1)(s+2)}\begin{bmatrix} s+2 \\ 1\end{bmatrix}$, and $C$ picks out the second entry. So
$$T(s) = 2 + \frac{1}{(s+1)(s+2)} = \frac{2s^2 + 6s + 5}{s^2 + 3s + 2}.$$
$T$ is proper, and its poles $-1, -2$ lie in the open left half-plane, so **$T$ is stable**. *[5]*

**(b)** $\dfrac{s+4}{(s+2)(s+3)} = \dfrac{2}{s+2} - \dfrac{1}{s+3}$ (cover-up: at $s=-2$, $\tfrac{2}{1} = 2$; at $s=-3$, $\tfrac{1}{-1} = -1$). So
$$h(t) = 2e^{-2t} - e^{-3t}, \qquad \int_0^\infty h = 1 - \tfrac13 = \tfrac23.$$
And $T(0) = \tfrac46 = \tfrac23$ ✓, because $\int_0^\infty h(t)\,dt = \lim_{s\to0^+}\int_0^\infty e^{-st}h(t)\,dt = T(0)$. Here $h > 0$, so $\int |h| = \tfrac23 < \infty$, consistent with BIBO stability. *[5]*

**(c)** $T(2i) = \dfrac{1}{-4 + 2i + 6} = \dfrac{1}{2 + 2i}$.

- Gain: $\Gamma(2) = \dfrac{1}{|2+2i|} = \dfrac{1}{2\sqrt2} = \dfrac{\sqrt2}{4} \approx 0.354$.
- Phase: $\varphi(2) = -\arg(2+2i) = -\dfrac{\pi}{4}$.

*[4]*

**(d)**

- (i) $R(i\omega) = \dfrac{2}{1+i\omega} = \dfrac{2(1 - i\omega)}{1+\omega^2}$, so $x = \dfrac{2}{1+\omega^2}$ and $y = \dfrac{-2\omega}{1+\omega^2}$. Then
  $$(x-1)^2 + y^2 = \frac{(1-\omega^2)^2 + 4\omega^2}{(1+\omega^2)^2} = 1.$$
  So the plot is the **circle with centre 1 and radius 1** (it passes through 0 as $\omega \to \pm\infty$ and through 2 at $\omega = 0$). *[3]*
- (ii) $R$ is stable (pole $-1$), and the circle lies in $\operatorname{Re} z \ge 0$, so it neither passes through nor winds around $-1$. By Nyquist's criterion, $T$ is stable. Directly: $T = \dfrac{2/(s+1)}{1 + 2/(s+1)} = \dfrac{2}{s+3}$, with pole $-3$ ✓. *[3]*

**(e)** $R(i\omega) = \dfrac{k}{(1+i\omega)^3}$, with phase $-3\arctan\omega$. This equals $-\pi$ when $\arctan\omega = \pi/3$, i.e. $\omega = \sqrt3$. There $1 + i\sqrt3 = 2e^{i\pi/3}$, so
$$R(i\sqrt3) = \frac{k}{8e^{i\pi}} = -\frac k8.$$
As $\omega$ runs over $(-\infty, \infty)$, the plot crosses the negative real axis only at $-k/8$ (when $\omega = \pm\sqrt3$). If $k/8 < 1$, the contour stays to the right of $-1$ on the real axis and does not wind round $-1$. So Nyquist guarantees stability for **$0 < k < 8$**.

Exact check: $1 + R = 0 \iff (s+1)^3 + k = s^3 + 3s^2 + 3s + (1+k) = 0$. The cubic test requires $1 + k > 0$ and $3 \cdot 3 > 1 + k$, i.e. $-1 < k < 8$. For $k > 0$ this agrees ✓. At $k = 8$, the closed loop has poles $\pm i\sqrt3$ on the axis. *[5]*

---

## Question 4

**(a)** $1 + GK = 0 \iff (s+1)(s+2)(s+3) + k = s^3 + 6s^2 + 11s + (6+k) = 0$. By the cubic test, $T$ is stable if and only if $6 + k > 0$ and $6 \cdot 11 > 6 + k$, i.e. **$-6 < k < 60$**.

At $k = 60$: $s^3 + 6s^2 + 11s + 66 = (s+6)(s^2+11)$, so there are poles at $\pm i\sqrt{11}$. The closed loop oscillates at frequency $\sqrt{11}$, and is not stable. *[5]*

**(b)** With $K = k$: $T = \dfrac{k}{s^2 + k}$. The denominator has no $s$ term, so its roots are $\pm\sqrt{-k}$: either both real with one $\ge 0$, or purely imaginary. So it is never stable.

With PID: $GK = \dfrac{cs^2 + as + b}{s^3}$, so
$$T = \frac{cs^2 + as + b}{s^3 + cs^2 + as + b}.$$
By the cubic test, $T$ is stable if and only if **$a, b, c > 0$ and $ca > b$**. For example $a = 3, b = 1, c = 3$, giving $s^3 + 3s^2 + 3s + 1 = (s+1)^3$. The derivative term $c$ is essential: with $c = 0$, $ca > b$ fails. *[6]*

**(c)** $1 + GK = 1 + \dfrac{2(s+2)}{s-1} = \dfrac{3s + 3}{s-1}$. So:

- $\dfrac{1}{1+GK} = \dfrac{s-1}{3(s+1)}$
- $\dfrac{G}{1+GK} = \dfrac{s+2}{3(s+1)}$
- $\dfrac{K}{1+GK} = \dfrac{2(s-1)}{3(s+1)}$
- $\dfrac{GK}{1+GK} = \dfrac{2(s+2)}{3(s+1)}$

All four are proper, with the single pole $-1$, so all are in $\mathcal S$. **The loop is internally stable**: the unstable plant pole at $+1$ has been moved to $-1$ by feedback, not cancelled. *[6]*

**(d)** $N/M = \dfrac{s+2}{s-1} = G$, and both $N, M \in \mathcal S$. We need $X\dfrac{s+2}{s+1} + Y\dfrac{s-1}{s+1} = 1$, i.e. $X(s+2) + Y(s-1) = s+1$. Comparing coefficients: $X + Y = 1$ and $2X - Y = 1$, so **$X = \tfrac23$, $Y = \tfrac13$**.

Youla: all stabilising controllers are
$$K = \frac{X + MQ}{Y - NQ}, \qquad Q \in \mathcal S, \ Y - NQ \not\equiv 0.$$
With $Q = 0$, $K = X/Y = \dfrac{2/3}{1/3} = 2$, the controller in (c) ✓. *[5]*

**(e)** $T = \dfrac{k}{s+1+k}$. For a step input $U = 1/s$, the final value is $\lim_{s\to0} sY(s) = T(0) = \dfrac{k}{1+k}$ (valid because $T$ is stable). So the steady-state error is $\dfrac{1}{1+k} \ne 0$ for every finite $k$. A PI controller $K = a + b/s$ puts a pole at 0 in $GK$. Then $T(0) = 1$, so the step is tracked with zero steady-state error. *[3]*
