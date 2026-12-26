# MATH6342 Linear Systems: Mock Paper 3

*A practice paper written from Gordon Blower's MATH6342 lecture notes and assessed exercises (2026/7).
It is **not** a real past paper. Treat the length and mark split as a guide.*

**Time allowed: 2 hours.** Answer **all four** questions. Each question is worth 25 marks.

Notation:

- The system $(A,B,C,D)$ is $\dfrac{dX}{dt} = AX + Bu$, $Y = CX + Du$, with transfer function $T(s) = D + C(sI - A)^{-1}B$.
- $\mathcal S$ is the set of stable rational functions, $\mathcal L$ is the Laplace transform, and $H$ is the Heaviside function.
- You may use: a real cubic $s^3 + a s^2 + b s + c$ is stable if and only if $a, b, c > 0$ and $ab > c$.

---

## Question 1 (Linear systems and matrix theory) [25 marks]

(a) Let $A = \begin{bmatrix} 0 & 1 \\ -2 & -2 \end{bmatrix}$.
  (i) Compute the resolvent $(sI - A)^{-1}$. **[3]**
  (ii) Hence, using $\exp(tA) = \mathcal L^{-1}\big((sI - A)^{-1}\big)$, find $\exp(tA)$ as a real matrix. **[4]**

(b) Let $J = \begin{bmatrix} -1 & 1 & 0 \\ 0 & -1 & 1 \\ 0 & 0 & -1 \end{bmatrix}$. Compute $\exp(tJ)$, and deduce that $\lVert \exp(tJ)\rVert \to 0$ as $t \to \infty$. **[5]**

(c) Use the variation of constants formula $X(t) = e^{tA}X(0) + \int_0^t e^{(t-\tau)A}Bu(\tau)\,d\tau$ to solve
$$\frac{dX}{dt} = \begin{bmatrix} -1 & 0 \\ 0 & -2 \end{bmatrix} X + \begin{bmatrix} 1 \\ 1 \end{bmatrix} u, \qquad X(0) = 0, \quad u(t) = 1 \ (t \ge 0).$$
Find $\lim_{t\to\infty} X(t)$. **[5]**

(d) Show that $K = \begin{bmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{bmatrix}$ is positive definite, using leading minors. Check by finding its eigenvalues. **[4]**

(e) For $A$ as in (a), find the symmetric matrix $K$ with $A^\top K + KA = -I$. Show that $K$ is positive definite, and state what Lyapunov's criterion then tells you about the solutions of $\dfrac{dX}{dt} = AX$. **[4]**

---

## Question 2 (Laplace transforms) [25 marks]

(a) From the definition, show that $\mathcal L\big(e^{at}\cos bt\big)(s) = \dfrac{s-a}{(s-a)^2 + b^2}$ for $s > a$. **[4]**

(b) Use Laplace transforms to solve
$$y'' + 2y' + 5y = 5, \qquad y(0) = y'(0) = 0 \quad (t \ge 0).$$
**[6]**

(c) State the convolution theorem. Use it to find $\mathcal L^{-1}\!\left(\dfrac{1}{(s+1)(s+2)}\right)$, by computing a convolution integral, and check your answer by partial fractions. **[5]**

(d) Solve $y'' + 4y = \cos 2t$, with $y(0) = y'(0) = 0$. Explain what this shows about the BIBO stability of the system with transfer function $\dfrac{1}{s^2+4}$, and name the effect. **[5]**

(e) Find $\mathcal L^{-1}\!\left(\dfrac{e^{-3s}}{s+1}\right)$, and sketch its graph. Interpret the factor $e^{-3s}$ physically. **[5]**

---

## Question 3 (Transfer functions, realisation and stability) [25 marks]

(a) Let $A = \begin{bmatrix} -1 & 0 \\ 1 & -2 \end{bmatrix}$, $B = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$, $C = \begin{bmatrix} 0 & 1 \end{bmatrix}$, $D = 2$. Compute $T(s)$, and decide whether it is stable. **[5]**

(b) Let $T(s) = \dfrac{s+4}{s^2 + 5s + 6}$. Find the impulse response $h(t)$. Compute $\int_0^\infty h(t)\,dt$, and explain why it equals $T(0)$. **[5]**

(c) Let $T(s) = \dfrac{1}{s^2 + s + 6}$. Compute the gain $\Gamma(\omega)$ and the phase $\varphi(\omega)$ at $\omega = 2$. **[4]**

(d) Let $R(s) = \dfrac{2}{s+1}$.
  (i) Show that the Nyquist plot $\{R(i\omega): -\infty \le \omega \le \infty\}$ is a circle, and give its centre and radius. **[3]**
  (ii) Use Nyquist's criterion to deduce that $T = R/(1+R)$ is stable, and confirm this by computing $T$. **[3]**

(e) Let $R(s) = \dfrac{k}{(s+1)^3}$ with $k > 0$. Show that the Nyquist plot of $R$ crosses the negative real axis at $-k/8$. Deduce a range of $k$ for which Nyquist's criterion guarantees that $R/(1+R)$ is stable. Compare this with the exact answer from the cubic test. **[5]**

---

## Question 4 (Feedback control) [25 marks]

In the simple feedback loop with plant $G$ and controller $K$, the closed-loop transfer function is $T = \dfrac{GK}{1+GK}$.

(a) Let $G(s) = \dfrac{1}{(s+1)(s+2)(s+3)}$. Find all constants $k$ for which the proportional controller $K = k$ gives a stable $T$. What happens at the upper limit? **[5]**

(b) Let $G(s) = \dfrac{1}{s^2}$ (a double integrator). Show that no proportional controller stabilises $G$. Find conditions on $a, b, c$ such that the PID controller $K(s) = a + \dfrac bs + cs$ gives a stable $T$. **[6]**

(c) Let $G(s) = \dfrac{s+2}{s-1}$ and $K = 2$. Compute the four closed-loop transfer functions $\dfrac{1}{1+GK}$, $\dfrac{G}{1+GK}$, $\dfrac{K}{1+GK}$, $\dfrac{GK}{1+GK}$, and decide whether the loop is internally stable. **[6]**

(d) For $G$ in (c), write $G = N/M$ with $N = \dfrac{s+2}{s+1}$ and $M = \dfrac{s-1}{s+1}$ in $\mathcal S$. Find constants $X, Y$ with $XN + YM = 1$. Write down the Youla parametrisation of all stabilising controllers, and show that $Q = 0$ gives the controller in (c). **[5]**

(e) Let $G(s) = \dfrac{1}{s+1}$ with the proportional controller $K = k > 0$. Find the steady-state value of the output for a unit step input, and explain why a PI controller is used to remove the error. **[3]**
