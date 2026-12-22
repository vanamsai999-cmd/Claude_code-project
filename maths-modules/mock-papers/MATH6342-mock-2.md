# MATH6342 Linear Systems: Mock Paper 2

*A practice paper written from Gordon Blower's MATH6342 lecture notes and assessed exercises (2026/7).
It is **not** a real past paper. Treat the length and mark split as a guide.*

**Time allowed: 2 hours.** Answer **all four** questions. Each question is worth 25 marks.

Notation:

- The system $(A,B,C,D)$ is $\dfrac{dX}{dt} = AX + Bu$, $Y = CX + Du$, with transfer function $T(s) = D + C(sI - A)^{-1}B$.
- $\mathcal S$ is the set of stable rational functions, $\mathcal L$ is the Laplace transform, and $H$ is the Heaviside function.

---

## Question 1 (Linear systems and matrix theory) [25 marks]

(a) Let $A = \begin{bmatrix} 0 & 1 \\ -6 & -5 \end{bmatrix}$, $B = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$, $C = \begin{bmatrix} 1 & 2\end{bmatrix}$, $D = 0$.
Compute the transfer function $T(s)$, and write down the differential equation relating the input $u$ and the output $y$. **[5]**

(b) Let $J = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$. By writing $J = 2I + N$, compute $\exp(tJ)$. Justify any step that uses the fact that $2I$ and $N$ commute. **[5]**

(c) Let $A = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$.
  (i) Find the eigenvalues and an orthonormal basis of eigenvectors. **[3]**
  (ii) Write $A = U\Delta U^\top$ with $U$ orthogonal, and hence compute $\exp(tA)$. **[3]**

(d) For $A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}$ and $C = \begin{bmatrix} 1 & 1 \end{bmatrix}$, form the observability matrix $Q = \begin{bmatrix} C \\ CA\end{bmatrix}$ and find its rank.
Compute $C(sI - A)^{-1}B$ for $B = \begin{bmatrix} 0\\1\end{bmatrix}$, and explain how the answer relates to the rank of $Q$. **[5]**

(e) Let $K = \begin{bmatrix} 2 & 1 \\ 1 & 2\end{bmatrix}$ and $A = \begin{bmatrix} -1 & 1 \\ 0 & -2\end{bmatrix}$.
  (i) Show that $K$ is positive definite in two ways. **[2]**
  (ii) Compute $Q = -(A^\top K + KA)$, and use Lyapunov's criterion to deduce that every solution of $\dfrac{dX}{dt} = AX$ is bounded on $(0,\infty)$. **[2]**

---

## Question 2 (Laplace transforms) [25 marks]

(a) From the definition, compute $\mathcal L(t e^{at})(s)$, stating for which $s$ it is valid. **[4]**

(b) Show that $\mathcal L\big(H(t-b)f(t-b)\big)(s) = e^{-bs}\mathcal L(f)(s)$ for $b > 0$. Hence find the Laplace transform of
$$g(t) = \begin{cases} 0, & 0 \le t < 2,\\ t - 2, & t \ge 2.\end{cases} \quad \textbf{[4]}$$

(c) Use Laplace transforms to solve
$$\frac{d^2y}{dt^2} + 4y = 8, \qquad y(0) = 0,\ y'(0) = 2. \quad \textbf{[8]}$$

(d) Use Laplace transforms to solve the system
$$\frac{dx}{dt} = v, \qquad \frac{dv}{dt} = -2x - 3v + 1, \qquad x(0) = v(0) = 0,$$
for $x(t)$. **[6]**

(e) Find $\lim_{t\to\infty} x(t)$ from your answer to (d). Explain how this limit can be read off from the transfer function from the input to $x$. **[3]**

---

## Question 3 (Transfer functions, realisation and stability) [25 marks]

(a) Let $G_1(s) = \dfrac{1}{s+1}$ and $G_2(s) = \dfrac{s+3}{s+2}$. Find, as single rational functions, the transfer functions of:
  (i) the series connection $G_2 G_1$; (ii) the parallel connection $G_1 + G_2$; (iii) the negative-feedback loop with $G_1$ forward and $G_2$ in the feedback path. In each case, state whether the result is stable. **[5]**

(b) You may use the following fact: a real cubic $s^3 + a s^2 + b s + c$ is stable if and only if $a, b, c > 0$ and $ab > c$.
  (i) Find all real $k$ for which $s^3 + 3s^2 + 3s + k$ is stable. **[3]**
  (ii) For $k = 9$, find the roots, and explain what happens at this boundary value. **[3]**

(c) Find a SISO system $(A, B, C, D)$ realising $T(s) = \dfrac{s^2 + 3s + 5}{s^2 + 3s + 2}$. Why is $D \ne 0$ here? **[5]**

(d) For $T(s) = \dfrac{1}{(s+1)^2}$, compute the gain $\lvert T(i\omega)\rvert$ and the phase $\varphi(\omega)$ at $\omega = 1$. **[4]**

(e) Find the impulse response $h(t) = \mathcal L^{-1}(T)$ of $T(s) = \dfrac{1}{(s+1)(s+3)}$. Compute $\int_0^\infty \lvert h(t)\rvert\,dt$, and explain what it tells you about BIBO stability. **[5]**

---

## Question 4 (Feedback control) [25 marks]

The simple feedback loop (SFL) with plant $G$ and controller $K$ has closed-loop transfer function $T = \dfrac{G}{1 + GK}$.

(a) Let $G(s) = \dfrac{1}{s(s+1)}$. Find all constants $k$ for which the proportional controller $K = k$ gives a stable $T$. **[4]**

(b) Let $G(s) = \dfrac{1}{(s-1)^2}$. Find conditions on $a, c$ such that the PD controller $K(s) = a + cs$ gives a stable $T$. **[5]**

(c) Let $G(s) = \dfrac{1}{s+1}$ and let $K(s) = a + \dfrac bs$ be a PI controller.
  (i) Compute $T = \dfrac{G}{1+GK}$ and $\dfrac{GK}{1+GK}$, and find the conditions on $a, b$ for both to be stable. **[4]**
  (ii) Evaluate $\dfrac{GK}{1+GK}$ at $s = 0$, and interpret this in terms of tracking a constant reference signal. **[2]**

(d) Let $G(s) = \dfrac{1}{s-2}$.
  (i) Show that $P = \dfrac{1}{s+1}$ and $Q = \dfrac{s-2}{s+1}$ are in $\mathcal S$, satisfy $G = P/Q$, and are coprime: find constants $X, Y$ with $PX + QY = 1$. **[4]**
  (ii) Hence find Youla's controller $K = X/Y$, and verify that the four transfer functions $\dfrac{1}{1+GK}, \dfrac{G}{1+GK}, \dfrac{K}{1+GK}, \dfrac{GK}{1+GK}$ are all stable. **[2]**

(e) An engineer proposes the controller $K(s) = \dfrac{s-2}{s+5}$ for the plant in (d), "to cancel the unstable pole". Explain why this is not acceptable. **[4]**
