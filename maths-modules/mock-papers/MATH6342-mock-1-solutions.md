# MATH6342 Mock Paper 1: Full solutions

*Every calculation was checked by computer algebra (sympy). Notation and conventions follow Blower's lecture notes.*

---

## Question 1

**(a)** Let $X = (y, y', y'')^T$. Then $x_1' = x_2$, $x_2' = x_3$, $x_3' = -4x_1 - 3x_2 - 2x_3 + u$. So
$$A = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ -4 & -3 & -2 \end{bmatrix},\quad B = \begin{bmatrix}0\\0\\1\end{bmatrix},\quad C = \begin{bmatrix}1 & 0 & 0\end{bmatrix},\quad D = 0.$$
(Companion matrix with $a_0 = 4$, $a_1 = 3$, $a_2 = 2$ in the bottom row, as $-a_0, -a_1, -a_2$: note the order and signs, as the notes warn.) *[4]*

**(b)** By Proposition 34 the companion matrix with bottom row $(-a_0, -a_1, -a_2)$ has characteristic polynomial $s^3 + a_2 s^2 + a_1 s + a_0$. So
$$A_c = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ -6 & -11 & -6 \end{bmatrix}.$$
$s^3 + 6s^2 + 11s + 6 = (s+1)(s+2)(s+3)$ ($s = -1$ is a root: $-1 + 6 - 11 + 6 = 0$; dividing out leaves $s^2 + 5s + 6$), so the eigenvalues are **$-1, -2, -3$**. *[4]*

**(c)(i)** $\chi_A(s) = \det(sI - A) = s(s+3) + 2 = s^2 + 3s + 2 = (s+1)(s+2)$, so $\lambda = -1, -2$. *[1]*
$\lambda = -1$: $(A + I)v = 0 \Rightarrow v_1 + v_2 = 0$, so $v = (1, -1)^T$.
$\lambda = -2$: $(A + 2I)v = 0 \Rightarrow 2v_1 + v_2 = 0$, so $v = (1, -2)^T$. *[2]*

**(ii)** $S = \begin{bmatrix}1 & 1\\-1 & -2\end{bmatrix}$, $\Delta = \operatorname{diag}(-1,-2)$, $\det S = -1$, $S^{-1} = \begin{bmatrix}2 & 1\\-1 & -1\end{bmatrix}$. *[2]*
$\exp(tA) = S \exp(t\Delta) S^{-1} = S\begin{bmatrix}e^{-t} & 0 \\ 0 & e^{-2t}\end{bmatrix}S^{-1}$:
$$\exp(tA) = \begin{bmatrix} 2e^{-t} - e^{-2t} & e^{-t} - e^{-2t} \\ -2e^{-t} + 2e^{-2t} & -e^{-t} + 2e^{-2t}\end{bmatrix}.$$
Check: at $t = 0$ this is $I$ ✓; and $\frac{d}{dt}$ at $0$ gives $\begin{bmatrix}-2+2 & -1+2\\2-4 & 1-4\end{bmatrix} = A$ ✓. *[3]*

**(iii)** $X(t) = \exp(tA)X(0)$ = first column $= \begin{bmatrix} 2e^{-t} - e^{-2t} \\ -2e^{-t} + 2e^{-2t}\end{bmatrix}$. *[1]*

**(d)** *Cayley–Hamilton:* if $\chi_A(s) = \det(sI - A)$, then $\chi_A(A) = 0$. *[1]*
Here $A^2 + 3A + 2I = 0$, so **$A^2 = -3A - 2I$**. *[1]*
$A(A + 3I) = -2I \Rightarrow A^{-1} = -\tfrac12(A + 3I) = -\tfrac12\begin{bmatrix}3 & 1\\-2 & 0\end{bmatrix} = \begin{bmatrix}-3/2 & -1/2\\ 1 & 0\end{bmatrix}$. *[1.5]*
$A^3 = A\cdot A^2 = -3A^2 - 2A = -3(-3A - 2I) - 2A = 7A + 6I = \begin{bmatrix}6 & 7\\-14 & -15\end{bmatrix}$. *[1.5]*

**(e)** Every entry of $\exp(tA)$ is a combination of $e^{-t}$ and $e^{-2t}$, which tend to 0. Equivalently, both eigenvalues have $\Re\lambda < 0$,
so (Proposition 57) $\|\exp(tA)\| \le M e^{-\kappa t}$ for some $M$ and $0 < \kappa \le 1$. *[3]*

---

## Question 2

**(a)** For $\Re s > 0$, using $\cos bt = \tfrac12(e^{ibt} + e^{-ibt})$:
$$\int_0^\infty e^{-st}\cos bt\,dt = \frac12\left[\frac{1}{s - ib} + \frac{1}{s + ib}\right] = \frac12\cdot\frac{2s}{s^2 + b^2} = \frac{s}{s^2+b^2},$$
since $\int_0^\infty e^{-(s \mp ib)t}dt = \frac{1}{s \mp ib}$ when $\Re(s \mp ib) = \Re s > 0$ (the boundary term $e^{-(s\mp ib)t} \to 0$).
Valid for $\Re s > 0$ ($\cos$ has exponential type $\beta = 0$). (Integrating by parts twice also works.) *[5]*

**(b)** $\mathcal L(y') = sY - y(0)$ and $\mathcal L(y'') = s^2 Y - s y(0) - y'(0)$, where $Y = \mathcal L(y)$. *[2]*

**(c)** Transform: $(s^2 Y - s) + 3(sY - 1) + 2Y = \dfrac{1}{s+3}$. *[2]*
So $(s^2 + 3s + 2)Y = s + 3 + \dfrac{1}{s+3} = \dfrac{(s+3)^2 + 1}{s+3}$, giving
$$Y = \frac{s^2 + 6s + 10}{(s+1)(s+2)(s+3)}. \quad [2]$$
Partial fractions $\frac{\alpha}{s+1} + \frac{\beta}{s+2} + \frac{\gamma}{s+3}$ by the cover-up rule:
$\alpha = \frac{1 - 6 + 10}{(1)(2)} = \frac52$; $\beta = \frac{4 - 12 + 10}{(-1)(1)} = -2$; $\gamma = \frac{9 - 18 + 10}{(-2)(-1)} = \frac12$. *[3]*
Inverting, using $\mathcal L(e^{at}) = 1/(s-a)$:
$$y(t) = \tfrac52 e^{-t} - 2e^{-2t} + \tfrac12 e^{-3t}.$$
Check: $y(0) = \tfrac52 - 2 + \tfrac12 = 1$ ✓; $y'(0) = -\tfrac52 + 4 - \tfrac32 = 0$ ✓. *[2]*

**(d)** $(f * g)(t) = \int_0^t f(t - \tau)g(\tau)\,d\tau$, and $\mathcal L(f * g) = \mathcal L(f)\,\mathcal L(g)$. *[2]*
The integral is $(t * y)(t)$ with $\mathcal L(t) = 1/s^2$. So $Y = \dfrac1s - \dfrac{Y}{s^2}$, i.e. $Y\left(1 + \dfrac1{s^2}\right) = \dfrac1s$, giving $Y = \dfrac{s}{s^2 + 1}$, and so **$y(t) = \cos t$**. *[3]*
Check: $\int_0^t (t-\tau)\cos\tau\,d\tau = 1 - \cos t$ (integrate by parts), so $1 - (1 - \cos t) = \cos t$ ✓. *[1]*

**(e)** Lerch: if two functions of exponential type (continuous) have the same Laplace transform for all large real $s$, they are equal.
So the inverse transform is well-defined. We used it every time we read $y$ off from $Y$ (in (c) and (d)). *[3]*

---

## Question 3

**(a)** $sI - A = \begin{bmatrix}s & -1\\2 & s+3\end{bmatrix}$, $\det = s^2 + 3s + 2$, $(sI - A)^{-1} = \dfrac{1}{(s+1)(s+2)}\begin{bmatrix}s+3 & 1\\-2 & s\end{bmatrix}$. *[2]*
$(sI - A)^{-1}B = \dfrac{1}{(s+1)(s+2)}\begin{bmatrix}1\\s\end{bmatrix}$, so $T(s) = \dfrac{1 + s}{(s+1)(s+2)} = \dfrac{1}{s+2}$. *[2]*
*Comment:* the eigenvalues of $A$ are $-1, -2$, but $T$ has only the pole $-2$: the factor $(s+1)$ **cancels**. In general the poles of $T$ are among
the eigenvalues of $A$, but not every eigenvalue need appear. Here the mode $e^{-t}$ is invisible from the output (with $C = [1\ 1]$, $C$ times the
$\lambda = -1$ eigenvector $(1,-1)^T$ gives 0, so that mode is unobservable). *[2]*

**(b)** Proposition 74 (realisation): with $\alpha_0 = 2$, $\alpha_1 = 5$, $\alpha_2 = 4$ and $\gamma_0 = 3$, $\gamma_1 = 2$, $\gamma_2 = 0$,
$$A = \begin{bmatrix}0 & 1 & 0\\0 & 0 & 1\\-2 & -5 & -4\end{bmatrix},\ B = \begin{bmatrix}0\\0\\1\end{bmatrix},\ C = \begin{bmatrix}3 & 2 & 0\end{bmatrix},\ D = 0. \quad [3]$$
$s^3 + 4s^2 + 5s + 2 = (s+1)^2(s+2)$ (since $s = -1$ is a root, leaving $s^2 + 3s + 2$). $T$ is strictly proper with poles $-1$ (double) and $-2$,
all in the LHP, so **$T$ is stable** ($T \in \mathcal S$). *[2]*

**(c)** $(A,B,C,D)$ is *BIBO stable* if every bounded input $u$ on $(0,\infty)$ produces a bounded output $y$ on $(0,\infty)$. *[1]*
Theorem 159: if all eigenvalues of $A$ satisfy $\Re\lambda_j < 0$, then the system is BIBO stable. (Theorem 170: $T$ is stable iff it is realised by a BIBO stable system.) *[2]*

**(d)** Proposition 164: if a monic real polynomial is stable, then **all its coefficients are positive**. *[1]*
$s^3 + 2s^2 - s + 4$ has coefficient $-1$, so it is not stable. (Indeed it has roots $\approx 0.42 \pm 1.11i$ in the right half-plane.) *[1.5]*
Not sufficient: $s^3 + s^2 + s + 1 = (s+1)(s^2+1)$ has all coefficients positive, but has roots $\pm i$, which are not in the open LHP. *[1.5]*

**(e)** $T(2i) = \dfrac{1}{2 + 2i} = \dfrac{2 - 2i}{8}$. Gain $|T(2i)| = \dfrac{1}{|2+2i|} = \dfrac{1}{2\sqrt2} = \dfrac{\sqrt2}{4} \approx 0.354$; phase $\arg T(2i) = -\arg(2+2i) = -\dfrac\pi4$. *[3]*

**(f)** $(s^2 + 1)Y = \dfrac{1}{s^2+1}$, so $Y = \dfrac{1}{(s^2+1)^2}$, and $y(t) = \tfrac12(\sin t - t\cos t)$.
(Check by differentiating: $y' = \tfrac12 t\sin t$, $y'' = \tfrac12(\sin t + t\cos t)$, so $y'' + y = \sin t$ ✓.) *[3]*
The input is bounded ($|u| \le 1$), but $|y(2\pi n)| = \pi n \to \infty$. So the output is unbounded and the system is **not BIBO stable**: this is **resonance**,
forcing at the natural frequency. The eigenvalues $\pm i$ have $\Re\lambda = 0$, so Theorem 159 does not apply (marginal stability). *[1]*

---

## Question 4

**(a)** $T = \dfrac{G}{1 + kG} = \dfrac{1}{s - 2 + k}$, with a single pole at $2 - k$. Stable iff $2 - k < 0$, i.e. **$k > 2$**. *[4]*

**(b)** $T = \dfrac{1}{1/G + K} = \dfrac{1}{(s-1)(s+2) + a + cs} = \dfrac{1}{s^2 + (1 + c)s + (a - 2)}$. *[2]*
For a real monic quadratic, positive coefficients are necessary *and sufficient* for stability (the roots have sum $-(1+c)$ and product $a - 2$:
both roots in the LHP iff the sum is negative and the product positive, for real roots or conjugate pairs alike).
So we need **$c > -1$ and $a > 2$**. $T$ is then strictly proper with LHP poles, so $T \in \mathcal S$. *[2]*
Example: $a = 3$, $c = 1$ gives $T = \dfrac{1}{s^2 + 2s + 1} = \dfrac{1}{(s+1)^2}$. *[1]*
*(A plain proportional controller, $c = 0$, $a > 2$, also works here.)*

**(c)** The SFL is *internally stable* if all four transfer functions $\dfrac{1}{1+GK}, \dfrac{G}{1+GK}, \dfrac{GK}{1+GK}, \dfrac{K}{1+GK}$ lie in $\mathcal S$. *[1]*
Here $GK = \dfrac{1}{s+1}$ and $1 + GK = \dfrac{s+2}{s+1}$:
- $\dfrac{1}{1+GK} = \dfrac{s+1}{s+2} \in \mathcal S$; $\dfrac{GK}{1+GK} = \dfrac{1}{s+2} \in \mathcal S$; $\dfrac{K}{1+GK} = \dfrac{s-1}{s+2} \in \mathcal S$;
- but $\dfrac{G}{1+GK} = \dfrac{1}{s-1}\cdot\dfrac{s+1}{s+2} = \dfrac{s+1}{(s-1)(s+2)}$ has a pole at $s = 1$, so it is **not stable**. *[3]*

So the loop is not internally stable: three of the four transfer functions look fine, but one is not.
*Why:* the controller cancels the unstable plant pole $s = 1$ with a zero. The cancellation is exact on paper, but the unstable mode is still
inside the loop and blows up from a disturbance entering at the plant. **Never cancel an unstable pole.** *[2]*

**(d)** $P, Q \in \mathcal S$ are *coprime* if there exist $X, Y \in \mathcal S$ with $PX + QY = 1$. *[1]*

**(i)** $P/Q = \dfrac{1/(s+1)}{(s-1)/(s+1)} = \dfrac{1}{s-1} = G$ ✓, and both $P, Q$ are proper with only the pole $-1$, so $P, Q \in \mathcal S$. *[1]*
Try constants: $PX + QY = \dfrac{X + Y(s-1)}{s+1}$. We need $X + Ys - Y = s + 1$, so $Y = 1$ and $X - Y = 1$, giving $X = 2$.
So **$X = 2$, $Y = 1$** (constants lie in $\mathcal S$). *[2]*

**(ii)** $K = X/Y = 2$, a proportional controller. Then $1 + GK = \dfrac{s - 1 + 2}{s - 1} = \dfrac{s+1}{s-1}$, and:
$$\frac{1}{1+GK} = \frac{s-1}{s+1},\quad \frac{G}{1+GK} = \frac{1}{s+1},\quad \frac{GK}{1+GK} = \frac{2}{s+1},\quad \frac{K}{1+GK} = \frac{2(s-1)}{s+1}.$$
All four are proper with their only pole at $-1$, so all lie in $\mathcal S$: the SFL is **internally stable**. *[5]*
(Consistent with (a)-style reasoning: $k = 2 > 1$ moves the closed-loop pole of $1/(s - 1 + k)$ to $-1$.) *[1]*
