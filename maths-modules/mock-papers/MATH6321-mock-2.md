# MATH6321 Introduction to Mathematical Cryptography: Mock Paper 2

*Written in the format of the official MATH6321 Exam Information sheet. This is **not** a real past paper.*

**Time allowed: 2 hours.** Answer **all five** questions. Each question is worth 20 marks.
Calculators are allowed. Show full working. Letters are numbered A = 0, B = 1, …, Z = 25.

**Useful information** (as would be provided):

- *El-Gamal:* public key $(G, q, g, h)$ with $h = g^k$, where $k$ is the private key.
  - To encrypt $m \in G$, choose a secret $s$ and send $(c_1, c_2) = (g^s,\ m h^s)$.
  - To decrypt, compute $m = c_2 c_1^{-k}$.
- *Knapsack scheme:*
  - Private key: a superincreasing $a_1 < \dots < a_n$, a modulus $M > \sum a_t$, and $w$ coprime to $M$.
  - Public key: $b_t \equiv w a_t \bmod M$.
  - To encrypt the bits $x$, send $c = \sum x_t b_t$.
  - To decrypt, compute $c' \equiv w^{-1} c \bmod M$ and solve the superincreasing knapsack problem for $c'$.

---

## Question 1 (Classical cryptography) [20 marks]

(a) The ciphertext `WKLV LV HDVB` was produced by a Caesar cipher. Find the shift and the plaintext. Explain why a
Caesar cipher can always be broken by brute force. **[3]**

(b) Decrypt the Vigenère ciphertext `RIJVS UYVJN` with keyword `KEY`. **[3]**

(c) How many keys does the monoalphabetic substitution cipher on 26 letters have? Give the order of magnitude. Explain why,
despite this, a long substitution ciphertext is easy to break. **[3]**

(d) Compute, as exact fractions:
  (i) the Index of Coincidence of `ATTACKATDAWN`; **[2]**
  (ii) the Mutual Index of Coincidence of `APPLE` and `PAPER`. **[2]**

Comment on how the value in (i) compares with the typical values for English text and for random text. **[1]**

(e) A One Time Pad on bit strings encrypts the plaintext $m = 10110100$ with the key $k = 01101101$.
  (i) Compute the ciphertext. **[1]**
  (ii) The same key is (wrongly) reused to encrypt a second message $m'$, giving $c'$. Show that an eavesdropper who
  sees $c$ and $c'$ can compute $m \oplus m'$ without knowing $k$, and explain why this is dangerous. **[3]**

(f) State one advantage of the Vigenère cipher over the Caesar cipher, and one way in which it is still weak. **[2]**

---

## Question 2 (Enigma and LFSRs) [20 marks]

(a) A simplified Enigma machine works on an alphabet of **6** letters. Its key consists of:

- a plugboard using **exactly 1** plug;
- **3** rotors chosen, in order, from a box of **4**, each set to one of its 6 starting positions;
- a fixed reflector.

  (i) Compute the number of possible keys. **[4]**
  (ii) Show that the number of ways of choosing exactly $p$ plugs on an alphabet of $n$ letters is $\dfrac{n!}{(n-2p)!\,p!\,2^p}$, and evaluate it for $n = 8$, $p = 3$. **[3]**

(b) Consider the LFSR of length 4 with taps $b = (1, 1, 0, 0)$.
  (i) Write down its update rule and its characteristic polynomial. **[2]**
  (ii) Write down the first 16 output bits for the initial fill $(1, 0, 0, 0)$, and state the period you observe. **[2]**
  (iii) Use the first 8 output bits to decrypt the received bit string $11000111$. **[1]**

(c) Consider the LFSR of length 4 with taps $b = (1, 1, 1, 1)$.
  (i) Write down $c_b(x)$, and explain how you know it is irreducible over $\mathbb F_2$. **[2]**
  (ii) Using the Main Theorem, find the period of every non-zero initial fill. **[3]**
  (iii) Explain why an LFSR of length 4 can never have period greater than 15, and why a cryptographer prefers $b = (1,1,0,0)$ to $b = (1,1,1,1)$. **[3]**

---

## Question 3 (Public key cryptography) [20 marks]

(a) Alice and Bob use Diffie–Hellman key exchange with $p = 29$ and $g = 2$.
  (i) Verify that $g = 2$ is a primitive root mod 29, using the fact that it suffices to check $2^{14} \not\equiv 1$ and $2^4 \not\equiv 1 \pmod{29}$. **[2]**
  (ii) Alice's private key is $k_A = 5$ and Bob's is $k_B = 12$. Compute the values exchanged and the shared key. **[3]**

(b) Alice's RSA key uses $p = 13$, $q = 19$, $e = 5$.
  (i) Compute $N$ and $\varphi(N)$, and find $d$ using the Euclidean algorithm. **[4]**
  (ii) Encrypt the message $m = 8$, and decrypt the result. **[3]**
  (iii) Alice signs the message $m = 11$. Compute the signature, and show Bob's verification. **[2]**

(c) Using El-Gamal in $G = (\mathbb Z/29\mathbb Z)^\times$ with $g = 2$ and private key $k = 5$, compute the public key $h$.
Encrypt $m = 12$ with secret $s = 4$, and then decrypt. **[4]**

(d) *(Unseen)* Bob uses Alice's public key $(N, e) = (247, 3)$ to send a small message, and Eve sees the ciphertext $c = 125$.
Explain how Eve recovers $m$ without factoring $N$, and state a simple countermeasure. **[2]**

---

## Question 4 (Factorisation and discrete logs) [20 marks]

(a) Use Fermat's method to factor $N = 5959$, showing each trial value of $x$. **[4]**

(b) Use the Pollard Rho method with $f(x) = x^2 + 1 \bmod N$ and $x_0 = y_0 = 2$ (with $x_{i} = f(x_{i-1})$ and $y_i = f(f(y_{i-1}))$)
to find a non-trivial factor of $N = 8633$. **[5]**

(c) Explain why trial division to factor $N$ only needs to test primes up to $\sqrt N$, and estimate the number of trial divisions for a 40-digit $N$. **[3]**

(d) Given that 3 is a primitive root mod 31, use the Baby-Step Giant-Step algorithm to solve $3^k \equiv 22 \pmod{31}$. Show the lists clearly. **[6]**

(e) What is the Discrete Logarithm Problem, and why does its difficulty matter for Diffie–Hellman? **[2]**

---

## Question 5 (Post-quantum cryptography) [20 marks]

(a) Bob's knapsack private key is the superincreasing sequence $3, 5, 11, 20, 41$, with $M = 97$ and $w = 29$.
  (i) Verify the conditions on the private key, and compute Bob's public key. **[3]**
  (ii) Alice encrypts the bits $01011$. What does she send? **[1]**
  (iii) Given $w^{-1} \equiv 87 \pmod{97}$ (verify this), decrypt the ciphertext $c = 160$. **[4]**

(b) Alice sets up the simple noisy scheme with the prime $p = 211$.
  (i) Find the allowed values of $s$, and check that $(s, t) = (9, 4)$ is a valid private key. **[2]**
  (ii) Compute the public key $(p, v)$. **[2]**
  (iii) Bob encrypts $r = 5$ using $a = 7$. Compute the ciphertext, and show how Alice decrypts it. **[3]**

(c) Eve knows only $(p, v)$. Apply Gauss reduction to the lattice with basis $(v, 1)$, $(p, 0)$, and explain how this recovers Alice's private key. **[4]**

(d) Briefly explain why lattice-based schemes are thought to resist attacks by quantum computers, whereas RSA is not. **[1]**
