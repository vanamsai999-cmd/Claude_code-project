# MATH6321 Mock Paper 2: Solutions

Every numerical answer was checked by computer. Marks are shown in *[ ]*.

---

## Question 1

**(a)** Shifting back by 3 gives W→T, K→H, L→I, V→S, and so on, so the plaintext is **THIS IS EASY** (shift 3).

A Caesar cipher has only 26 keys (25 non-trivial ones), so an attacker can try every shift and pick the one that gives English. *[3]*

**(b)** Subtract the key letters K=10, E=4, Y=24, repeating `KEYKEYKEYK`:

| Ciphertext | R | I | J | V | S | U | Y | V | J | N |
|---|---|---|---|---|---|---|---|---|---|---|
| Value | 17 | 8 | 9 | 21 | 18 | 20 | 24 | 21 | 9 | 13 |
| Key | 10 | 4 | 24 | 10 | 4 | 24 | 10 | 4 | 24 | 10 |
| Difference mod 26 | 7 | 4 | 11 | 11 | 14 | 22 | 14 | 17 | 11 | 3 |
| Plaintext | H | E | L | L | O | W | O | R | L | D |

The plaintext is **HELLO WORLD**. *[3]*

**(c)** There are $26! \approx 4.03 \times 10^{26}$ keys, far too many to search by brute force.

It is still easy to break because each plaintext letter always maps to the **same** ciphertext letter. Letter frequencies are therefore preserved: the commonest ciphertext letter is probably E, then T, A, and so on. Common bigrams and trigrams (TH, THE) confirm the guesses. *[3]*

**(d)**

- (i) `ATTACKATDAWN` has $n = 12$, with counts A 4, T 3, and C, K, D, W, N 1 each.
$$IC = \frac{\sum f_i(f_i - 1)}{n(n-1)} = \frac{4\cdot3 + 3\cdot2}{12\cdot11} = \frac{18}{132} = \mathbf{\frac{3}{22}} \approx 0.136.$$
*[2]*
- (ii) `APPLE` has A 1, P 2, L 1, E 1. `PAPER` has P 2, A 1, E 1, R 1.
$$MIC = \frac{\sum f_i g_i}{n m} = \frac{1\cdot1\ (A) + 2\cdot2\ (P) + 1\cdot1\ (E)}{5\cdot5} = \mathbf{\frac{6}{25}} = 0.24.$$
*[2]*

0.136 is far above both English (about 0.066) and random text (about 0.038). The string is so short and repetitive that its IC is unreliable: IC estimates need long texts. *[1]*

**(e)**

- (i) $c = 10110100 \oplus 01101101 = \mathbf{11011001}$. *[1]*
- (ii) $c \oplus c' = (m \oplus k) \oplus (m' \oplus k) = m \oplus m' \oplus (k \oplus k) = m \oplus m'$, because $k \oplus k = 0$. The key cancels.

  This is dangerous because $m \oplus m'$ depends only on the two plaintexts. Language redundancy (guessing a likely word in one message, known as crib dragging) reveals parts of the other. Perfect secrecy needs the key to be used **once only**. *[3]*

**(f)** *Advantage:* the same plaintext letter is encrypted differently depending on its position, which flattens the letter frequencies.

*Weakness:* the key repeats, so once the key length is found (by Kasiski's method or IC), each column is just a Caesar cipher and can be solved by frequency analysis or MIC. *[2]*

---

## Question 2

**(a)**

- (i) The factors are:
  - **Plugboard:** one plug joins an unordered pair of letters, giving $\binom62 = 15$ choices.
  - **Rotor order:** choose 3 of 4 rotors in order, giving $4\cdot3\cdot2 = 24$.
  - **Starting positions:** $6^3 = 216$.
  - The reflector is fixed, so it contributes a factor of 1.

  The total is $15 \times 24 \times 216 = \mathbf{77{,}760}$ keys. *[4]*
- (ii) Order all $n$ letters in a line ($n!$ ways). Pair the first $2p$ letters as plugs (1st with 2nd, 3rd with 4th, …) and leave the rest unplugged. Each plug configuration has then been counted many times:
  - $(n-2p)!$ for the order of the unplugged letters;
  - $p!$ for the order of the plugs;
  - $2^p$ for the order within each pair.

  So the number of configurations is $\dfrac{n!}{(n-2p)!\,p!\,2^p}$. For $n = 8$, $p = 3$: $\dfrac{40320}{2\cdot6\cdot8} = \mathbf{420}$. *[3]*

**(b)**

- (i) With $b_0 = b_1 = 1$, the update rule is $a_{i+4} = a_i \oplus a_{i+1}$, and $c_b(x) = x^4 + x + 1$. *[2]*
- (ii) From $1000$, applying the rule step by step: $a_4 = 1\oplus0 = 1$, $a_5 = 0\oplus0 = 0$, $a_6 = 0\oplus0 = 0$, $a_7 = 0\oplus1 = 1$, …
$$1000\,1001\,1010\,1111\ \ldots$$
  The fill $1000$ next appears at position 15, so the **period is 15**. *[2]*
- (iii) $11000111 \oplus 10001001 = \mathbf{01001110}$, which is ASCII `N`. Decryption is the same XOR as encryption. *[1]*

**(c)**

- (i) $c_b(x) = x^4 + x^3 + x^2 + x + 1$.

  It has no roots in $\mathbb F_2$, since $c_b(0) = 1$ and $c_b(1) = 5 \equiv 1$, so it has no linear factor. The only irreducible quadratic over $\mathbb F_2$ is $x^2 + x + 1$, and $(x^2 + x + 1)^2 = x^4 + x^2 + 1 \ne c_b$. So $c_b$ is **irreducible**. *[2]*
- (ii) By the Main Theorem, every non-zero fill has the same period: the least $j$ with $c_b(x) \mid x^j + 1$, where $j$ must divide $2^4 - 1 = 15$.

  Now $x^5 + 1 = (x+1)(x^4 + x^3 + x^2 + x + 1)$, so $c_b \mid x^5 + 1$. It cannot divide $x + 1$ or $x^3 + 1$, whose degrees are less than 4. So **every non-zero fill has period 5**. (A direct check from $1000$ gives $10001\,10001\ldots$) *[3]*
- (iii) The state is a 4-bit vector, and the all-zero state maps to itself. So a non-zero orbit can visit at most $2^4 - 1 = 15$ states before a state repeats, and the output repeats from then on.

  $b = (1,1,0,0)$ reaches the maximum period 15 for every non-zero fill, whereas $(1,1,1,1)$ repeats every 5 bits. A longer period means a keystream that looks more random and leaks less. *[3]*

---

## Question 3

**(a)**

- (i) The order of 2 divides 28. It equals 28 unless $2^{28/2} = 2^{14} \equiv 1$ or $2^{28/7} = 2^4 \equiv 1$.
  - $2^4 = 16 \not\equiv 1$.
  - $2^7 = 128 \equiv 12$, so $2^{14} \equiv 144 \equiv 28 \equiv -1 \not\equiv 1$.

  So 2 has order 28, and it is a **primitive root**. *[2]*
- (ii)
  - Alice sends $A = 2^5 = 32 \equiv \mathbf 3$.
  - Bob sends $B = 2^{12} = 4096 \equiv \mathbf 7$ (because $4096 = 141\cdot29 + 7$).
  - Alice computes $B^5 = 7^5 \equiv 16$, and Bob computes $A^{12} = 3^{12} \equiv 16$.

  The shared key is **16**. *[3]*

**(b)**

- (i) $N = 247$ and $\varphi(N) = 12\cdot18 = 216$. By Euclid, $216 = 43\cdot5 + 1$, so $1 = 216 - 43\cdot5$. Hence $d \equiv -43 \equiv \mathbf{173} \pmod{216}$. Check: $5\cdot173 = 865 = 4\cdot216 + 1$ ✓. *[4]*
- (ii) $c = 8^5 = 32768 \equiv \mathbf{164} \pmod{247}$. Decrypting gives $164^{173} \equiv \mathbf 8 \pmod{247}$, using square-and-multiply. *[3]*
- (iii) The signature is $\sigma = 11^{d} = 11^{173} \equiv \mathbf 7 \pmod{247}$. Alice sends $(m, \sigma) = (11, 7)$. Bob checks that $\sigma^e = 7^5 = 16807 \equiv 11 = m$ ✓. *[2]*

**(c)**

1. The public key is $h = 2^5 \equiv \mathbf 3$, giving $(G, 28, 2, 3)$.
2. Encrypt: $c_1 = 2^4 = \mathbf{16}$ and $c_2 = 12\cdot3^4 = 972 \equiv \mathbf{15}$, so the ciphertext is $(16, 15)$.
3. Decrypt:
   - $c_1^k = 16^5 \equiv 23$.
   - Its inverse is $23^{-1} \equiv 24$, since $23\cdot24 = 552 = 19\cdot29 + 1$.
   - $m = 15\cdot24 = 360 \equiv \mathbf{12}$ ✓. *[4]*

**(d)** Here $125 = 5^3$ exactly. Because $m^3 < N$, the reduction mod $N$ never happened, so Eve takes an ordinary integer cube root and gets $m = 5$.

*Countermeasure:* pad the message with random bits so that $m^e > N$ (OAEP in practice), or use a larger $e$ such as $65537$. *[2]*

---

## Question 4

**(a)** Start at $x = \lceil\sqrt{5959}\rceil = 78$ and look for $x^2 - N$ to be a perfect square:

| $x$ | $x^2 - N$ | Square? |
|---|---|---|
| 78 | 6084 − 5959 = 125 | no |
| 79 | 6241 − 5959 = 282 | no |
| 80 | 6400 − 5959 = 441 = $21^2$ | ✓ |

So $N = (80 - 21)(80 + 21) = \mathbf{59 \times 101}$. *[4]*

**(b)** Compute $d = \gcd(\lvert x_i - y_i\rvert, N)$ at each step:

| $i$ | $x_i$ | $y_i$ | $\gcd(\lvert x_i - y_i\rvert, N)$ |
|---|---|---|---|
| 1 | 5 | 26 | 1 |
| 2 | 26 | 781 | 1 |
| 3 | 677 | 3005 | $\gcd(2328, 8633) = \mathbf{97}$ |

For example, $y_2 = f(f(26)) = f(677) = 677^2 + 1 = 458330 \equiv 781$. So $8633 = 97 \times 89$. *[5]*

**(c)** If $N = ab$ with $1 < a \le b$, then $a^2 \le ab = N$, so $a \le \sqrt N$. Every composite $N$ therefore has a prime factor at most $\sqrt N$.

For a 40-digit $N$, $\sqrt N \approx 10^{20}$. By the prime number theorem there are about $10^{20}/\ln(10^{20}) \approx 2\times10^{18}$ primes to test, which is far too many. *[3]*

**(d)** The group order is 30, so $m = \lceil\sqrt{30}\rceil = 6$.

*Baby steps* ($3^j$, $j = 0..5$): $1, 3, 9, 27, 19, 26$.

*Giant steps:* $3^6 = 729 \equiv 16$, and $16^{-1} \equiv 2$ (since $32 \equiv 1$), so $3^{-6} \equiv 2$. Compute $\gamma_i = 22\cdot2^i$:

| $i$ | $\gamma_i$ | In the baby list? |
|---|---|---|
| 0 | 22 | no |
| 1 | 44 ≡ 13 | no |
| 2 | 26 | **yes**: $26 = 3^5$ |

So $22\cdot3^{-12} = 3^5$, giving $k = 2\cdot6 + 5 = \mathbf{17}$. Check: $3^{17} \equiv 22 \pmod{31}$ ✓. *[6]*

**(e)** The Discrete Logarithm Problem: given $g$, a group element $h$, and the knowledge that $h = g^k$, find $k$.

In Diffie–Hellman, Eve sees $g^{k_A}$ and $g^{k_B}$. If she could solve the DLP, she would recover $k_A$ and then the shared key $g^{k_A k_B}$. The scheme is only secure because no efficient classical algorithm for the DLP is known in well-chosen groups. *[2]*

---

## Question 5

**(a)**

- (i) The sequence is superincreasing: $5 > 3$, $11 > 8$, $20 > 19$, $41 > 39$ ✓. Also $M = 97 > 80 = \sum a_t$ ✓, and $\gcd(29, 97) = 1$ (97 is prime) ✓.

  The public key is $b_t = 29a_t \bmod 97$: $87, 145 \equiv 48, 319 \equiv 28, 580 \equiv 95, 1189 \equiv 25$, i.e. **$(87, 48, 28, 95, 25)$**. *[3]*
- (ii) For $01011$: $c = 48 + 95 + 25 = \mathbf{168}$. *[1]*
- (iii) $29\cdot87 = 2523 = 26\cdot97 + 1$ ✓, so $w^{-1} = 87$.

  Then $c' = 87\cdot160 = 13920 \equiv 13920 - 143\cdot97 = \mathbf{49}$. Solve the superincreasing knapsack greedily, from the largest $a_t$ down:
  - 49: take 41, leaving 8;
  - skip 20 and 11;
  - take 5, leaving 3;
  - take 3, leaving 0.

  So $x = \mathbf{11001}$. Check: $87 + 48 + 25 = 160$ ✓. *[4]*

**(b)**

- (i) We need $\sqrt{p/4} < s < \sqrt{p/2}$, i.e. $7.26 < s < 10.27$, so $s \in \{8, 9, 10\}$. Also $1 < t < 10.27$ and $\gcd(s, t) = 1$.

  For $(9, 4)$: $s = 9$ ✓, $1 < 4 < 10.27$ ✓, $\gcd(9, 4) = 1$ ✓. *[2]*
- (ii) $4^{-1} \bmod 211 = 53$ (since $4\cdot53 = 212$). So $v \equiv 9\cdot53 = 477 \equiv \mathbf{55}$. The public key is **$(211, 55)$**. *[2]*
- (iii) The choice is valid: $r = 5 < 7.26$ and $1 < a = 7 < 10.27$.
  - Encrypt: $e \equiv av + r = 385 + 5 = 390 \equiv \mathbf{179} \pmod{211}$.
  - Alice computes $b \equiv te = 716 \equiv 83 \pmod{211}$. As an integer, $b = as + tr = 63 + 20 = 83$, which is less than $p$, so no wrap-around occurred.
  - Then $r \equiv t^{-1}b \pmod s$. Since $4^{-1} \equiv 7 \pmod 9$, $r \equiv 7\cdot83 = 581 \equiv \mathbf 5 \pmod 9$ ✓. *[3]*

**(c)** Start with $v_1 = (55, 1)$ and $v_2 = (211, 0)$, where $\lVert v_1\rVert \le \lVert v_2\rVert$.

1. $\alpha = \lfloor 11605/3026 \rceil = \lfloor 3.84 \rceil = 4$, so $v_2 - 4v_1 = (-9, -4)$. This is shorter (norm² 97), so swap: $v_1 = (-9, -4)$, $v_2 = (55, 1)$.
2. $\alpha = \lfloor -499/97 \rceil = \lfloor -5.14 \rceil = -5$, so $v_2 + 5v_1 = (10, -19)$, with norm² $461 > 97$. Stop.

The reduced basis is $(-9, -4), (10, -19)$, and the shortest vector is $\pm(9, 4) = (s, t)$. Indeed $tv = 4\cdot55 = 220 \equiv 9 = s$. Eve has found the private key and decrypts as Alice does. *[4]*

**(d)** Shor's algorithm lets a quantum computer factor integers (and solve discrete logs) in polynomial time, which breaks RSA, Diffie–Hellman and El-Gamal. No efficient quantum algorithm is known for hard lattice problems (the shortest vector problem in high dimensions), so lattice schemes are believed to remain secure. *[1]*
