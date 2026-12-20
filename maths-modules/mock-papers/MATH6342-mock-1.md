# MATH6342 Linear Systems: Mock Paper 1

*A practice paper written from Gordon Blower's MATH6342 lecture notes and assessed exercises (2026/7).
It is **not** a real past paper, and I don't have the official exam format, so treat the length and mark split as a guide.*

**Time allowed: 2 hours.** Answer **all four** questions. Each question is worth 25 marks.
Notation: the system $(A,B,C,D)$ is $\dfrac{dX}{dt} = AX + Bu$, $Y = CX + Du$, with transfer function $T(s) = D + C(sI - A)^{-1}B$.
$\mathcal S$ is the set of stable rational functions, and $\mathcal L$ is the Laplace transform.

---

## Question 1 (Linear systems and matrix theory) [25 marks]

(a) Write the differential equation
$$\frac{d^3y}{dt^3} + 2\frac{d^2y}{dt^2} + 3\frac{dy}{dt} + 4y = u(t)$$
as a SISO system $(A, B, C, D)$, with $A$ a companion matrix. **[4]**

(b) Find a $3\times3$ companion matrix with characteristic polynomial $s^3 + 6s^2 + 11s + 6$, and find its eigenvalues. **[4]**

(c) Let $A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}$.
  (i) Find the eigenvalues and eigenvectors of $A$. **[3]**
  (ii) Hence find an invertible $S$ and diagonal $\Delta$ with $A = S\Delta S^{-1}$, and compute $\exp(tA)$. **[5]**
  (iii) Solve $\dfrac{dX}{dt} = AX$ with $X(0) = \begin{bmatrix}1\\0\end{bmatrix}$. **[1]**

(d) State the Cayley–Hamilton Theorem. Use it, for the matrix $A$ in (c), to express $A^2$ in terms of $A$ and $I$,
and hence compute $A^{-1}$ and $A^3$ without multiplying out $3\times3$ products. **[5]**

(e) Explain why $\|\exp(tA)\| \to 0$ as $t \to \infty$ for this $A$. **[3]**

---

## Question 2 (Laplace transforms) [25 marks]

(a) From the definition, compute $\mathcal L(\cos bt)(s)$ for $b > 0$, stating for which $s$ it is valid. **[5]**

(b) State the Laplace transform of $\dfrac{dy}{dt}$ and $\dfrac{d^2y}{dt^2}$ in terms of $\mathcal L(y)$ and the initial values. **[2]**

(c) Use Laplace transforms and partial fractions to solve
$$\frac{d^2y}{dt^2} + 3\frac{dy}{dt} + 2y = e^{-3t}, \qquad y(0) = 1,\ y'(0) = 0. \quad \textbf{[9]}$$

(d) Define the Laplace convolution $f * g$ and state its Laplace transform. Hence solve the integral equation
$$y(t) = 1 - \int_0^t (t - \tau)\, y(\tau)\, d\tau. \quad \textbf{[6]}$$

(e) What does Lerch's Uniqueness Theorem guarantee, and where did you use it above? **[3]**

---

## Question 3 (Transfer functions, realisation and stability) [25 marks]

(a) For $A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}$, $B = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$, $C = \begin{bmatrix} 1 & 1 \end{bmatrix}$, $D = 0$, compute the transfer function $T(s)$.
Comment on the relationship between the poles of $T$ and the eigenvalues of $A$. **[6]**

(b) Find a SISO system $(A, B, C, D)$ whose transfer function is $T(s) = \dfrac{2s + 3}{s^3 + 4s^2 + 5s + 2}$. Is $T$ stable? **[5]**

(c) Define BIBO stability, and state the theorem linking it to the eigenvalues of $A$. **[3]**

(d) State a necessary condition on the coefficients of a monic real polynomial for it to be stable, and use it to show that
$s^3 + 2s^2 - s + 4$ is not stable. Show that the condition is not sufficient, using $s^3 + s^2 + s + 1$. **[4]**

(e) For $T(s) = \dfrac{1}{s+2}$, compute the gain and phase at frequency $\omega = 2$. **[3]**

(f) The undamped oscillator $\dfrac{d^2y}{dt^2} + y = u$, $y(0) = y'(0) = 0$, is driven by the bounded input $u(t) = \sin t$. Find $y(t)$, and deduce that the system is not BIBO stable. **[4]**

---

## Question 4 (Feedback control) [25 marks]

Throughout, the simple feedback loop (SFL) with plant $G$ and controller $K$ has closed-loop transfer function $T = \dfrac{G}{1 + GK}$.

(a) Let $G(s) = \dfrac{1}{s - 2}$. Find all constants $k$ such that the proportional controller $K = k$ makes $T$ stable. **[4]**

(b) Let $G(s) = \dfrac{1}{(s-1)(s+2)}$. Find conditions on real $a, c$ such that the PD controller $K(s) = a + cs$ makes $T$ stable. Give one explicit choice. **[5]**

(c) Define *internal stability* of the SFL. Let $G(s) = \dfrac{1}{s-1}$ and $K(s) = \dfrac{s-1}{s+1}$. Show that $\dfrac{GK}{1+GK}$ and $\dfrac{1}{1+GK}$ are stable, but the SFL is **not** internally stable, and explain why. **[6]**

(d) Define what it means for $P, Q \in \mathcal S$ to be *coprime*.
  (i) Show that $G(s) = \dfrac{1}{s-1}$ can be written $G = P/Q$ with $P = \dfrac{1}{s+1}$, $Q = \dfrac{s-1}{s+1}$, and find constants $X, Y$ with $PX + QY = 1$. **[4]**
  (ii) Hence write down Youla's controller $K = X/Y$ and verify directly that it internally stabilises the SFL. **[6]**
