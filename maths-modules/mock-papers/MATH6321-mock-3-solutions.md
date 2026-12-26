# MATH6321 Mock Paper 3: Solutions

Every numerical answer was checked by computer. Conventions follow the lecture notes: letters A = 0, …, Z = 25;
an LFSR with taps $b = (b_0, \dots, b_{n-1})$ has update rule $a_{i+n} = \sum_j b_j a_{i+j}$ and characteristic polynomial
$c_b(x) = x^n + \sum_j b_j x^j$. Marks are shown in *[ ]*.

---

## Question 1

**(a)** There are only 25 non-trivial shifts, so try them all (brute force). Alternatively, use frequencies: `V` is the most common ciphertext letter (3 times), and the double letter `VV` suggests a common double such as `OO`. If V → O, the shift is $21 - 14 = 7$. Shifting back by 7: Z→S, L→E, U→N, K→D, … gives **SEND MORE TROOPS** (shift 7). *[3]*

**(b)**

- (i) The cipher alphabet is `ZEBRASCDFGHIJKLMNOPQTUVWXY` (A→Z, B→E, C→B, D→R, E→A, F→S, …, T→Q, …). So `FLEE AT ONCE` → **`SIAA ZQ LKBA`**. *[2]*
- (ii) There are $26! \approx 4 \times 10^{26}$ keys, against 25 for Caesar, so brute force is infeasible. But each plaintext letter always maps to the same ciphertext letter, so letter frequencies (E, T, A, …), common bigrams and trigrams (TH, THE) and word patterns survive encryption and can be matched against English. *[2]*

**(c)** The distances between repeats are $37 - 13 = 24$, $73 - 37 = 36$ and $133 - 73 = 60$. If the repeats come from the same plaintext under the same part of the key, the key length divides every distance: $\gcd(24, 36, 60) = 12$. Likely key lengths are therefore the divisors of 12: **12, 6, 4, 3 or 2** (12 and 6 are the most likely; key length 1 would just be a Caesar cipher). *[3]*

**(d)** The key `SUM` = (18, 20, 12), repeated:

| Plaintext | S | T | A | T | I | S | T | I | C | S |
|---|---|---|---|---|---|---|---|---|---|---|
| Value | 18 | 19 | 0 | 19 | 8 | 18 | 19 | 8 | 2 | 18 |
| Key | 18 | 20 | 12 | 18 | 20 | 12 | 18 | 20 | 12 | 18 |
| Sum mod 26 | 10 | 13 | 12 | 11 | 2 | 4 | 11 | 2 | 14 | 10 |
| Ciphertext | K | N | M | L | C | E | L | C | O | K |

Ciphertext: **KNMLCELCOK**. *[3]*

**(e)**

- `STATISTICS` ($n = 10$) has counts S 3, T 3, I 2, A 1, C 1. So
  $$IC = \frac{\sum f_i(f_i - 1)}{n(n-1)} = \frac{6 + 6 + 2}{90} = \frac{14}{90} = \mathbf{0.156}.$$
- `TREE` (T 1, R 1, E 2) and `STREET` (S 1, T 2, R 1, E 2):
  $$MIC = \frac{\sum f_i g_i}{nm} = \frac{1\cdot2 + 1\cdot1 + 2\cdot2}{4 \times 6} = \frac{7}{24} = \mathbf{0.292}.$$

*[3]*

**(f)** $c_1 \oplus c_2 = (m_1 \oplus k) \oplus (m_2 \oplus k) = m_1 \oplus m_2$, because $k \oplus k = 0$.

- $c_1 \oplus c_2 = 11001010 \oplus 01000111 = 10001101$.
- So $m_2 = 10001101 \oplus m_1 = 10001101 \oplus 01101100 = \mathbf{11100001}$.
- And $k = c_1 \oplus m_1 = 11001010 \oplus 01101100 = \mathbf{10100110}$.

Reusing the key cancels it out completely: Eve learns $m_1 \oplus m_2$ without knowing $k$, and any knowledge of one message reveals the other (and the key). The perfect secrecy of the one-time pad relies on each key being used once. *[4]*

---

## Question 2

**(a)**

- Ordered choice of rotors: $4 \times 3 \times 2 = 24$.
- Starting positions: $10^3 = 1000$.
- Plugboard with 2 cables on 10 letters: choose the first pair, $\binom{10}{2} = 45$, then the second, $\binom{8}{2} = 28$; the order of the two cables doesn't matter, so divide by $2!$. That gives $45 \times 28/2 = 630$.
- Total: $24 \times 1000 \times 630 = \mathbf{15{,}120{,}000}$ keys.

The **reflector** sends the signal back through the rotors by a different path. This makes encryption and decryption the same operation with the same key, and it is also why no letter can ever encrypt to itself. *[5]*

**(b)**

- (i) $a_{i+5} = a_i + a_{i+2} \pmod 2$, and $c_b(x) = x^5 + x^2 + 1$. *[2]*
- (ii) From $(a_0, \dots, a_4) = (0,0,0,0,1)$:
  - $a_5 = a_0 + a_2 = 0$, $a_6 = a_1 + a_3 = 0$, $a_7 = a_2 + a_4 = 1$, $a_8 = a_3 + a_5 = 0$, $a_9 = a_4 + a_6 = 1$, and so on.
  - First 15 bits: **000010010110011**.

  *[2]*
- (iii) The Main Theorem: if $c_b$ is irreducible of degree $n$, every non-zero initial fill has the same period, which divides $2^n - 1$. Here $2^5 - 1 = 31$ is prime and the period is not 1 (the output is not constant), so **every non-zero fill has period 31**, the maximum possible. *[2]*

**(c)** Update rule $a_{i+3} = a_i + a_{i+1}$. From $(1,0,0)$: $a_3 = 1$, $a_4 = 0$, $a_5 = 1$, $a_6 = 1$, $a_7 = 1$, $a_8 = 0$. Keystream: $100101110$.

| Picture | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |
|---|---|---|---|---|---|---|---|---|---|
| Keystream | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 0 |
| XOR | **0** | **0** | **1** | **1** | **1** | **1** | **0** | **1** | **1** |

The encrypted picture is $001111011$ (rows: white white black / black black black / white black black). The receiver, who knows the taps and fill, generates the same keystream and XORs it again: $(m \oplus k) \oplus k = m$. *[3]*

**(d)** With $a = (0, 1, 1, 1, 0, 1)$ and $a_{i+3} = b_0 a_i + b_1 a_{i+1} + b_2 a_{i+2}$:

- $i = 0$: $a_3 = 1 = 0\cdot b_0 + 1\cdot b_1 + 1\cdot b_2$, so $b_1 + b_2 = 1$.
- $i = 1$: $a_4 = 0 = b_0 + b_1 + b_2$.
- $i = 2$: $a_5 = 1 = b_0 + b_1$.

From the first two, $b_0 = 0 - 1 = 1$ (mod 2). Then $b_1 = 1 - b_0 = 0$, and $b_2 = 1 - b_1 = 1$. **Taps $(1, 0, 1)$**, i.e. $a_{i+3} = a_i + a_{i+2}$ and $c_b(x) = x^3 + x^2 + 1$.

This polynomial has no roots in $\mathbb F_2$ ($c(0) = c(1) = 1$), so being a cubic it is irreducible. Its period divides $2^3 - 1 = 7$ (prime), so the period is **7**. (Check: the output continues $0, 0, 1, 1, 1, 0, 1, \dots$, repeating every 7.)

Moral: $2n$ consecutive output bits are enough to recover an LFSR's taps, which is why LFSRs alone are insecure against known-plaintext attacks. *[4]*

**(e)** The next bit depends only on the current state, the last $n$ bits, and there are only $2^n$ possible states. So some state must repeat within $2^n + 1$ steps, after which the output repeats. The all-zero state only leads to itself, so a non-zero fill cycles through at most $2^n - 1$ non-zero states, giving period at most $2^n - 1$. *[2]*

---

## Question 3

**(a)**

- Alice sends $A = 3^7 \bmod 31$: $3^3 = 27 \equiv -4$, so $3^6 \equiv 16$, and $3^7 \equiv 48 \equiv \mathbf{17}$.
- Bob sends $B = 3^{11} \bmod 31$: $3^{11} = 3^7 \cdot 3^3 \equiv 17 \cdot (-4) = -68 \equiv \mathbf{13}$.
- Shared key: $B^a = 13^7 \equiv A^b = 17^{11} \equiv \mathbf{22} \pmod{31}$. (Both equal $3^{77} \bmod 31$.)

**Man in the middle:** Eve intercepts $A$ and $B$, and sends her own $g^e$ to each of them. Alice then shares a key with Eve, and so does Bob. Eve decrypts, reads (or alters) and re-encrypts every message. Plain Diffie–Hellman has no authentication; signatures fix this. *[4]*

**(b)**

- (i) $\varphi(N) = 16 \times 22 = 352$. Euclid: $352 = 70 \cdot 5 + 2$ and $5 = 2 \cdot 2 + 1$. Back-substituting, $1 = 5 - 2 \cdot 2 = 5 - 2(352 - 70 \cdot 5) = 141 \cdot 5 - 2 \cdot 352$. So **$d = 141$**. Check: $5 \times 141 = 705 = 2 \times 352 + 1$ ✓. *[3]*
- (ii) $c \equiv 20^5 \pmod{391}$. $20^2 = 400 \equiv 9$, $20^4 \equiv 81$, so $20^5 \equiv 81 \times 20 = 1620 = 4 \times 391 + 56$. **$c = 56$.** *[2]*

**(c)** Alice "decrypts" the challenge with her private key: $m_1 \equiv m_0^d = 30^{141} \equiv 268$. She sends the signature **$(m_0, m_1) = (30, 268)$**.

Bob encrypts $m_1$ with Alice's *public* key and checks $m_1^e \equiv m_0$: $268^5 \equiv 30 \pmod{391}$ ✓. (Working: $268 \equiv -123$; $123^2 = 15129 \equiv 271 \equiv -120$; $(-120)^2 = 14400 \equiv 324 \equiv -67$; so $268^5 \equiv (-67)(-123) = 8241 \equiv 30$.) Only someone who knows $d$ could have produced $m_1$. *[3]*

**(d)**

- (i) $h = 5^3 = 125 = 5 \times 23 + 10$, so **$h = 10$**. *[1]*
- (ii) $q = p - 1 = 22$, and $s = 9$ is coprime to 22.
  - $m_1 = g^s = 5^9 \bmod 23$: $5^2 \equiv 2$, so $5^8 \equiv 2^4 = 16$ and $5^9 \equiv 80 \equiv \mathbf{11}$.
  - $s^{-1} \bmod 22$: $9 \times 5 = 45 \equiv 1$, so $s^{-1} = 5$.
  - $m_2 \equiv (m_0 - k m_1) s^{-1} \equiv (14 - 33) \times 5 \equiv (-19)(5) \equiv 3 \times 5 = \mathbf{15} \pmod{22}$.
  - Signature: **$(14, 11, 15)$**.

  *[3]*
- (iii) Bob checks $h^{m_1} m_1^{m_2} \equiv g^{m_0} \pmod{23}$.
  - $10^{11} \equiv -1$, because 10 is a quadratic non-residue mod 23 (Euler's criterion).
  - $11^{15}$: $11^2 = 121 \equiv 6$; $6^7 = (6^2)^3 \cdot 6 \equiv 13^3 \cdot 6$, with $13^2 \equiv 8$, so $13^3 \equiv 104 \equiv 12$ and $6^7 \equiv 72 \equiv 3$. So $11^{15} = 11^{14} \cdot 11 \equiv 3 \times 11 = 33 \equiv 10$.
  - LHS $\equiv (-1)(10) \equiv 13$.
  - RHS $5^{14} = (5^2)^7 \equiv 2^7 = 128 \equiv 13$ ✓.

  *[1]*

**(e)** If the two moduli share a prime, Euclid's algorithm finds it instantly: $\gcd(493, 391)$: $493 = 391 + 102$; $391 = 3 \cdot 102 + 85$; $102 = 85 + 17$; $85 = 5 \cdot 17$. So $\gcd = 17$. Hence $391 = 17 \times 23$ and $493 = 17 \times 29$, and Eve can compute both private keys. Computing a gcd is fast even for huge numbers, so moduli must be generated with fresh, independent random primes. *[3]*

---

## Question 4

**(a)** $\sqrt{1147} \approx 33.87$, so start at $x = 34$: $34^2 - 1147 = 1156 - 1147 = 9 = 3^2$. So $1147 = 34^2 - 3^2 = (34 - 3)(34 + 3) = \mathbf{31 \times 37}$. It works at once because the two factors are close together (both near $\sqrt N$). *[3]*

**(b)** $x_{i+1} = f(x_i)$ and $y_{i+1} = f(f(y_i))$, checking $\gcd(|x_i - y_i|, N)$ at each step:

| $i$ | $x_i$ | $y_i$ | $\lvert x_i - y_i\rvert$ | gcd with 1037 |
|---|---|---|---|---|
| 1 | 5 | 26 | 21 | 1 |
| 2 | 26 | 1013 | 987 | 1 |
| 3 | 677 | 53 | 624 | 1 |
| 4 | 1013 | 383 | 630 | 1 |
| 5 | 577 | 775 | 198 | 1 |
| 6 | 53 | 767 | 714 | **17** |

So $17 \mid 1037$, and $1037 = \mathbf{17 \times 61}$. *[5]*

**(c)** Factorise the right-hand sides over $\{2, 3, 5, 7\}$ and record the exponent vectors mod 2:

| $a_m$ | $b_m$ | factorisation | $e_m \bmod 2$ (2, 3, 5, 7) |
|---|---|---|---|
| 26 | 30 | $2 \cdot 3 \cdot 5$ | (1, 1, 1, 0) |
| 31 | 315 | $3^2 \cdot 5 \cdot 7$ | (0, 0, 1, 1) |
| 33 | 120 | $2^3 \cdot 3 \cdot 5$ | (1, 1, 1, 0) |
| 49 | 140 | $2^2 \cdot 5 \cdot 7$ | (0, 0, 1, 1) |

Columns 1 and 3 are equal, as are columns 2 and 4, so the null space contains $v = (1, 0, 1, 0)$ and $v' = (0, 1, 0, 1)$.

- **$v = (1,0,1,0)$:** $(26 \cdot 33)^2 \equiv 30 \cdot 120 = 3600 = 60^2$. With $a = 26 \times 33 = 858$ and $b = 60$: $\gcd(858 - 60, 323) = \gcd(798, 323) = \mathbf{19}$ (since $798 = 2 \cdot 3 \cdot 7 \cdot 19$).
- **$v' = (0,1,0,1)$:** $(31 \cdot 49)^2 \equiv 315 \cdot 140 = 44100 = 210^2$. With $a = 1519$ and $b = 210$: $\gcd(1519 - 210, 323) = \gcd(1309, 323) = \mathbf{17}$ (since $1309 = 7 \cdot 11 \cdot 17$).

So $323 = 17 \times 19$. *[6]*

**(d)**

- From $2^{17} \equiv 3$: $\operatorname{dlog}_2 3 \equiv 17 \pmod{52}$.
- From $2^{12} \equiv 15 = 3 \cdot 5$: $12 \equiv \operatorname{dlog} 3 + \operatorname{dlog} 5$, so $\operatorname{dlog}_2 5 \equiv 12 - 17 = -5 \equiv 47 \pmod{52}$.
- (And $\operatorname{dlog}_2 2 = 1$.)
- From $37 \cdot 2^4 \equiv 9 = 3^2$: $k + 4 \equiv 2 \cdot 17 = 34$, so **$k \equiv 30 \pmod{52}$**.
- **Check:** $37 \cdot 2^{12} \equiv 25 = 5^2$ gives $k + 12 \equiv 2 \cdot 47 = 94 \equiv 42$, so $k \equiv 30$ ✓.
- Direct check: $2^{30} = (2^{12})^2 \cdot 2^6 \equiv 15^2 \cdot 11 = 225 \cdot 11 \equiv 13 \cdot 11 = 143 \equiv 37 \pmod{53}$ ✓.

So $\operatorname{dlog}_2(37) = 30$. *[6]*

---

## Question 5

**(a)**

- (i) The sequence is superincreasing: $5 > 3$, $11 > 8$, $20 > 19$, $41 > 39$. $M = 89 > 3 + 5 + 11 + 20 + 41 = 80$, and $\gcd(24, 89) = 1$ (89 is prime). Public key $= (24 r_i \bmod 89)$: $72, 120 \equiv 31, 264 \equiv 86, 480 \equiv 35, 984 \equiv 5$, i.e. **$(72, 31, 86, 35, 5)$**. *[3]*
- (ii) $01101$ selects the 2nd, 3rd and 5th entries: $31 + 86 + 5 = \mathbf{122}$. *[2]*
- (iii) $c' = 138 \times 26 \bmod 89 = 3588 - 40 \times 89 = 28$. Greedy with the superincreasing sequence, from the largest: $41 > 28$ (0); $20 \le 28$ (1, leaving 8); $11 > 8$ (0); $5 \le 8$ (1, leaving 3); $3 \le 3$ (1, leaving 0). Reading in the order $(3, 5, 11, 20, 41)$: **$11010$**. (Check: $72 + 31 + 35 = 138$ ✓.) *[3]*

**(b)** Knapsack problem: given public weights $M_1, \dots, M_n$ and a target $S$, find $x_i \in \{0, 1\}$ with $\sum x_i M_i = S$. Form a lattice from basis vectors built from the weights and $S$, such as $(2, 0, \dots, 0, M_1), \dots, (0, \dots, 2, M_n), (1, \dots, 1, S)$. The solution then corresponds to an unusually **short** vector (entries $\pm1$ and a final 0). Lattice-reduction algorithms (LLL; in 2D, Gauss reduction) find short vectors efficiently for the dimensions used in practice, which is how knapsack schemes were broken. *[3]*

**(c)**

- (i) We need $\sqrt{p/4} = 6.46 < s < \sqrt{p/2} = 9.14$, so **$s \in \{7, 8, 9\}$**. $s = 9$ is allowed; $1 < t = 4 < 9.14$; $\gcd(9, 4) = 1$. Valid ✓. *[2]*
- (ii) $4^{-1} \equiv 42 \pmod{167}$ (since $168 = 167 + 1$), so $v \equiv 9 \times 42 = 378 \equiv \mathbf{44}$. Public key **$(167, 44)$**. *[1]*
- (iii) Check the conditions: $r = 5 < 6.46$ and $1 < a = 7 < 9.14$. Then $e \equiv av + r = 308 + 5 = 313 \equiv \mathbf{146} \pmod{167}$.
  - Alice computes $b \equiv te = 4 \times 146 = 584 \equiv 83 \pmod{167}$. Since the parameters are small, this equals the integer $as + tr = 63 + 20 = 83$ exactly.
  - Then $r \equiv t^{-1} b \pmod s$: $4^{-1} \equiv 7 \pmod 9$, so $r \equiv 7 \times 83 = 581 \equiv 5 \pmod 9$. **$r = 5$** ✓.

  *[3]*

**(d)** Gauss reduction on $v_1 = (44, 1)$, $v_2 = (167, 0)$:

1. $\lVert v_1\rVert^2 = 1937 < \lVert v_2\rVert^2$. $m = \operatorname{round}\!\big(\tfrac{v_1\cdot v_2}{v_1 \cdot v_1}\big) = \operatorname{round}(7348/1937) = \operatorname{round}(3.79) = 4$. Then $v_2 \leftarrow (167, 0) - 4(44, 1) = (-9, -4)$.
2. Now $(-9,-4)$ is shorter (norm² 97), so swap: $v_1 = (-9, -4)$, $v_2 = (44, 1)$. $m = \operatorname{round}(-400/97) = -4$. Then $v_2 \leftarrow (44, 1) + 4(-9, -4) = (8, -15)$ (norm² 289).
3. $m = \operatorname{round}\big((-72 + 60)/97\big) = \operatorname{round}(-0.12) = 0$. Stop.

The shortest vector is $\pm(9, 4)$, giving **$(s, t) = (9, 4)$**: Alice's private key. Eve can now decrypt everything. *[3]*
