# MATH6321 Mock Paper 1: Full solutions

*Every numerical answer was checked by computer. Notation follows the MATH6321 lecture notes.*

---

## Question 1

**(a)** `KEY` = (10, 4, 24), repeated along `MEETATNOON`:

| M | E | E | T | A | T | N | O | O | N |
|---|---|---|---|---|---|---|---|---|---|
| 12+10 | 4+4 | 4+24 | 19+10 | 0+4 | 19+24 | 13+10 | 14+4 | 14+24 | 13+10 |
| 22 W | 8 I | 28≡2 C | 29≡3 D | 4 E | 43≡17 R | 23 X | 18 S | 38≡12 M | 23 X |

Ciphertext: **`WICD ER XSMX`** (spacing optional). *[3]*

**(b)** `MISSISSIPPI`: $t = 11$, with counts I = 4, S = 4, P = 2, M = 1.
$$\text{IoC} = \frac{4\cdot3 + 4\cdot3 + 2\cdot1 + 1\cdot0}{11\cdot10} = \frac{26}{110} = \frac{13}{55} \approx 0.236.$$
`BANANA` has A3, B1, N2; `CABANA` has A3, B1, C1, N1.
$$\text{MutIoC} = \frac{3\cdot3 + 1\cdot1 + 2\cdot1}{6\cdot6} = \frac{12}{36} = \frac13.$$ *[4]*

**(c)** **Key length 5.** If the guessed key length is right, each partial ciphertext is a Caesar shift
(a monoalphabetic substitution) of English, so its IoC should be ≈ 0.0656 (Theorem 1.24). If it's wrong,
the partial ciphertexts mix different shifts and look nearly uniform, giving IoC ≈ 1/26 ≈ 0.0385.
The length-5 values are all ≈ 0.066; the length-4 values are ≈ 0.039. *[3]*

**(d)(i)** Consistency: $\beta_{1,3} = (k_1-k_2)+(k_2-k_3) = \beta_{1,2}+\beta_{2,3}$, and indeed $2 + 7 = 9$. ✓
So $k_2 \equiv k_1 - 2$ and $k_3 \equiv k_1 - 9$. The solutions are $(k_1, k_1-2, k_1-9) \bmod 26$, one family
with 26 members (one for each $k_1$). *[4]*

**(ii)** Running $k_1$ from A upwards gives AYR, BZS, **CAT**, DBU, ECV, … The only common English word is
**CAT** = (2, 0, 19). (Check: $2-0 = 2$, $2-19 = -17 \equiv 9$, $0-19 \equiv 7$. ✓) *[2]*

**(e)** *Perfect security:* the key is uniformly random, as long as the message, and never reused. So for a
given ciphertext, every plaintext of that length is produced by exactly one key, and all keys are equally
likely. The ciphertext gives no information about the plaintext (e.g. `AAA` could be any 3-letter message). *[2]*
*Disadvantages (any two):* the key must be as long as the message; a fresh key is needed for every message
(reuse breaks it: $c_1 - c_2 = m_1 - m_2$); securely distributing and storing huge keys is hard; generating truly
random keys is hard. Vigenère has a short, reusable, memorable key. *[2]*

---

## Question 2

**(a)**
- *Plugboard:* by Lemma 2.1 with $n = 8$ letters and $m = 2$ plugs: choose the $2m = 4$ letters, then pair them up:
  $\binom{8}{4}\cdot(3)(1) = 70 \cdot 3 = 210$.
- *Rotors:* an ordered choice of 2 from 3 gives $3 \cdot 2 = 6$, and each rotor has 8 starting positions, giving $8^2 = 64$.
  Total $6 \cdot 64 = 384$.
- *Reflector:* fixed, so 1.

Total: $210 \cdot 384 \cdot 1 = \mathbf{80640}$ keys. *[5]*

**(b)** The reflector pairs every letter with a *different* letter (it has no fixed points), and the signal
goes back out along a different path. If a letter could map to itself, the reflector would have to fix it.
So no letter encrypts to itself. *Weakness:* it leaks information. For a guessed piece of plaintext (a "crib"),
any alignment where a letter lines up with itself can be ruled out, which helps place cribs. *[2]*

**(c)(i)** $a_{i+4} = a_i \oplus a_{i+3}$ (only $b_0 = b_3 = 1$), and $c_b(x) = x^4 + x^3 + 1$. *[2]*

**(ii)** From $1000$: $a_4 = 1\oplus0 = 1$, $a_5 = 0\oplus1 = 1$, $a_6 = 0\oplus1 = 1$, $a_7 = 0\oplus1 = 1$, …
$$s = 1000\,1111\,0101\,1001\ldots$$ *[2]*

**(iii)** $01001000 \oplus 10001111 = \mathbf{11000111}$. *[1]*

**(iv)** Every non-zero fill has the same period $j$, which is the smallest $j \mid 2^4 - 1 = 15$ with
$c_b(x) \mid x^j + 1$. The candidates are $j \in \{1, 3, 5, 15\}$. Using the factorisations from the notes,
$x^3 + 1 = (x+1)(x^2+x+1)$ and $x^5+1 = (x+1)(x^4+x^3+x^2+x+1)$, and $x+1$ is degree 1. Since $c_b$ is
an irreducible quartic different from $x^4+x^3+x^2+x+1$, it divides none of $x+1$, $x^3+1$, $x^5+1$.
Hence **$\text{Per}(a_0) = 15$** for every non-zero fill (the maximum possible). This matches (ii):
the output repeats with period 15. *[3]*

**(d)(i)** $c_b(x) = x^4 + x^2 + 1 = (x^2+x+1)^2$ over $\mathbb{F}_2$ (expand: $x^4 + 2x^3 + 3x^2 + 2x + 1 \equiv x^4+x^2+1$). *[1]*

**(ii)** The rule is $a_{i+4} = a_i \oplus a_{i+2}$.
- Fill $0110$: $a_4 = 0\oplus1 = 1$, $a_5 = 1\oplus0 = 1$, $a_6 = 1\oplus1 = 0$, giving $0110\,110\ldots$ The state $(a_3,a_4,a_5,a_6) = (0,1,1,0)$ is the initial fill, so the **period is 3**.
- Fill $1000$: the output is $1000\,1010\,0010\,1000\ldots$, and the fill first reappears at step 6, so the **period is 6**.

*Comment:* different non-zero fills have different periods, which is impossible when $c_b$ is irreducible.
This shows why the theorem needs irreducibility. (Both periods divide 6, which fits: $(x^2+x+1)^2$ divides $x^6+1 = (x^3+1)^2$.) *[4]*

> ⚠️ **Note on the lecture notes:** Example 3.17(3) uses this same LFSR and states that the fill $(0,1,0,1)$ has period 2 and
> $(0,0,1,1)$ has period 4. Running the rule $a_{i+4} = a_i \oplus a_{i+2}$ gives $0101\,00\,0101\,00\ldots$ (period 6) and
> $0011\,11\,0011\,11\ldots$ (period 6). The notes' point (that different fills can have different periods) is still true,
> as shown above, but those particular numbers look wrong. Worth checking with the lecturer.

---

## Question 3

**(a)** Alice sends $c_A = 5^6 \bmod 23$: $5^2 = 25 \equiv 2$, so $5^6 = 2^3 = \mathbf{8}$.
Bob sends $c_B = 5^{15}$: $5^{15} = (5^6)^2 \cdot 5^3 = 64\cdot125 \equiv 18 \cdot 10 = 180 \equiv \mathbf{19}$.
Shared key: $c_B^{k_A} = 19^6$. Here $19 \equiv -4$, so $19^6 = 4^6 = 4096 \equiv \mathbf{2}$.
(Check: $c_A^{k_B} = 8^{15} = 2^{45}$; since $2^{11} \equiv 1 \bmod 23$, $2^{45} = 2^{44}\cdot 2 \equiv 2$. ✓) *[4]*

**(b)(i)** $N = 187$, $\varphi(N) = 10 \cdot 16 = 160$, public key $(N,e) = (187, 7)$. Solve $7d \equiv 1 \bmod 160$:
$160 = 22\cdot7 + 6$, $7 = 1\cdot6 + 1$, so $1 = 7 - 6 = 7 - (160 - 22\cdot7) = 23\cdot7 - 160$.
Hence **$d = 23$**. *[4]*

**(ii)** $c = 10^7 \bmod 187$: $10^2 = 100$, $10^4 = 10000 \equiv 89$ ($187\cdot53 = 9911$), $10^6 = 89\cdot100 = 8900 \equiv 111$ ($187\cdot47 = 8789$),
$10^7 = 1110 \equiv 1110 - 935 = \mathbf{175}$.
Decrypting: $175^{23} \bmod 187$. It's easiest to work mod 11 and mod 17. Mod 11: $175 \equiv 10 \equiv -1$, so $(-1)^{23} = -1 \equiv 10$.
Mod 17: $175 \equiv 5$, and $5^{23} = 5^{16}\cdot5^7 \equiv 5^7$ (Fermat), with $5^2 = 8$, $5^4 = 64 \equiv 13$, $5^6 = 104 \equiv 2$, $5^7 = 10$.
So $m \equiv 10 \pmod{11}$ and $m \equiv 10 \pmod{17}$, giving **$m = 10$** ✓ (by CRT). *[3]*

**(iii)** Alice sends $(m, \sigma) = (20, 20^d \bmod N) = (20, \mathbf{113})$. Bob uses Alice's *public* key to check
that $\sigma^e = 113^7 \equiv 20 \pmod{187}$. Only someone who knows $d$ could have produced $\sigma$. *[3]*

**(c)** $h = 5^6 = 8$ (from (a)), so the public key is $(G, 22, 5, 8)$.
$c_1 = 5^3 = 125 \equiv \mathbf{10}$; $h^3 = 512 \equiv 6$ ($23\cdot22 = 506$); $c_2 = 10\cdot6 = 60 \equiv \mathbf{14}$. Send $(10, 14)$.
Decrypt: $c_1^k = 10^6$. Here $10^2 = 100 \equiv 8$ and $10^6 = 8^3 = 512 \equiv 6$. Also $6^{-1} \equiv 4$ (since $24 \equiv 1$).
So $m = 14 \cdot 4 = 56 \equiv \mathbf{10}$ ✓. *[4]*

**(d)** $\sqrt{899} \approx 29.98$ and $899 + 1^2 = 900 = 30^2$, so $N = 30^2 - 1^2 = 29 \cdot 31$. The two primes are very close
together, so Fermat's method finds them at the first step, *whatever their size*. RSA primes must be large **and not close**.
(Knowing $p, q$ gives $\varphi(N)$ and hence $d$.) *[2]*

---

## Question 4

**(a)** Check $N + b^2$ for $b = 1, 2, \ldots$: already at $b = 1$, $900 = 30^2$. So $a = 30$, $b = 1$, and
$N = (30-1)(30+1) = 29\cdot31$. It's fast because $p, q$ are close: $(a,b) = \left(\frac{p+q}2, \frac{q-p}2\right) = (30, 1)$, so $b$ is tiny. *[4]*

**(b)** Iterate $(x,y) \mapsto (f(x), f(f(y)))$ mod 8051 and check $\gcd(x_i \pm y_i, N)$:

| $i$ | $x_i$ | $y_i$ | $\gcd(\lvert x_i - y_i\rvert, N)$ | $\gcd(x_i + y_i, N)$ |
|---|---|---|---|---|
| 1 | 5 | 26 | $\gcd(21, 8051) = 1$ | $\gcd(31, 8051) = 1$ |
| 2 | 26 | 7474 | $\gcd(7448, 8051) = 1$ | $\gcd(7500, 8051) = 1$ |
| 3 | 677 | 871 | $\gcd(194, 8051) = \mathbf{97}$ | – |

Working: $y_1 = f(f(2)) = f(5) = 26$; $f(26) = 677$, $f(677) = 677^2 + 1 = 458330 \equiv 7474$, so $y_2 = 7474$;
$x_3 = f(26) = 677$; $y_3 = f(f(7474))$, where $7474^2 + 1 \equiv 2839$ and $2839^2 + 1 \equiv 871$.
So $97 \mid 8051$ and **$8051 = 83 \cdot 97$**. *[6]*

**(c)** $|G| = 52$ and $m = \lceil\sqrt{52}\rceil = 8$. Baby steps $g^i$, $0 \le i \le 7$:

| $i$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| $2^i$ | 1 | 2 | 4 | 8 | 16 | 32 | 11 | 22 |

$x = g^{-m} = 2^{-8}$. Here $2^8 = 256 \equiv 44 \equiv -9$, and $(-9)^{-1}$: $9\cdot6 = 54 \equiv 1$, so $9^{-1} = 6$ and $(-9)^{-1} \equiv -6 \equiv 47$. So $x = 47$.
Giant steps $h x^j$:

| $j$ | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| $45\cdot47^j$ | 45 | 48 | 30 | **32** |

($45\cdot47 = 2115 \equiv 48$; $48\cdot47 = 2256 \equiv 30$; $30\cdot47 = 1410 \equiv 32$.)
Collision: $hx^3 = 32 = g^5$, so $h = g^{5 + 3\cdot8}$ and **$k = 29$**. Check: $2^{29} \equiv 45 \pmod{53}$ ✓. *[7]*

**(d)** Brute force takes $O(n)$ multiplications. BSGS takes $O(\sqrt n)$ time (two lists of length $\approx\sqrt n$), a square-root speed-up.
Disadvantage: it also needs $O(\sqrt n)$ **memory** to store the baby-step list, whereas brute force (and Pollard Rho) use almost none. *[3]*

---

## Question 5

**(a)(i)** Superincreasing: $3 > 2$, $7 > 5$, $14 > 12$, $30 > 26$ ✓. $M = 61 > 2+3+7+14+30 = 56$ ✓. $\gcd(17, 61) = 1$ (61 is prime) ✓.
Public key $b_t = 17 a_t \bmod 61$: $34,\ 51,\ 119 \equiv 58,\ 238 \equiv 55,\ 510 \equiv 22$, i.e. **$(34, 51, 58, 55, 22)$**. *[3]*

**(ii)** $10110$: $c = 34 + 58 + 55 = \mathbf{147}$. *[2]*

**(iii)** $w^{-1} \bmod 61$: $61 = 3\cdot17 + 10$, $17 = 10 + 7$, $10 = 7 + 3$, $7 = 2\cdot3 + 1$. Back-substituting gives $17\cdot18 = 306 = 5\cdot61 + 1$, so **$w^{-1} = 18$**.
$c' = 18\cdot131 = 2358 \equiv 2358 - 38\cdot61 = 40$. Greedy on $2, 3, 7, 14, 30$: $40 \to$ take 30, leaving 10 $\to$ skip 14, take 7, leaving 3 $\to$ take 3, leaving 0.
So $x = (0, 1, 1, 0, 1)$, i.e. **$01101$**. Check: $51 + 58 + 22 = 131$ ✓. *[4]*

**(b)(i)** Need $\sqrt{p/4} < s < \sqrt{p/2}$, i.e. $6.14 < s < 8.69$, so $s \in \{7, 8\}$. Also $1 < t < 8.69$, so $t \le 8$, with $\gcd(s,t) = 1$.
$(8, 5)$: $s = 8$ ✓, $1 < 5 < 8.69$ ✓, coprime ✓. *[2]*

**(ii)** $5^{-1} \bmod 151$: $151 = 30\cdot5 + 1$, so $5^{-1} \equiv -30 \equiv 121$. Then $v \equiv 8\cdot121 = 968 \equiv 968 - 906 = \mathbf{62}$.
Public key **$(151, 62)$**. *[2]*

**(iii)** $e \equiv av + r = 6\cdot62 + 4 = 376 \equiv 376 - 302 = \mathbf{74} \pmod{151}$. (Valid: $r = 4 < 6.14$ and $1 < a = 6 < 8.69$.)
Alice computes $b \equiv te = 5\cdot74 = 370 \equiv 68 \pmod{151}$. As integers $b = as + tr = 48 + 20 = 68$.
Then $r \equiv t^{-1} b \pmod{s}$: $5^{-1} \bmod 8 = 5$ ($25 \equiv 1$), so $r \equiv 5\cdot68 = 340 \equiv 4 \pmod 8$. **$r = 4$** ✓. *[3]*

**(c)** Let $v_1 = (62, 1)$ and $v_2 = (151, 0)$, so $\lVert v_1\rVert \le \lVert v_2\rVert$.
- $\alpha = \lfloor (62\cdot151)/(62^2+1) \rceil = \lfloor 9362/3845 \rceil = \lfloor 2.43 \rceil = 2$: $(151,0) - 2(62,1) = (27,-2)$.
- Swap: $v_1 = (27,-2)$, $v_2 = (62,1)$, $\alpha = \lfloor 1672/733 \rceil = \lfloor 2.28 \rceil = 2$: $(62,1) - 2(27,-2) = (8, 5)$.
- Swap: $v_1 = (8,5)$, $v_2 = (27,-2)$, $\alpha = \lfloor 206/89 \rceil = \lfloor 2.31 \rceil = 2$: $(27,-2) - 2(8,5) = (11,-12)$.
- Now $v_1 = (8,5)$, $v_2 = (11,-12)$: $\alpha = \lfloor 28/89 \rceil = 0$, so stop.

The shortest vector is $(8, 5) = (S, T)$ with $T v \equiv S$ ($5\cdot62 = 310 = 2\cdot151 + 8$ ✓). Eve now knows Alice's private key
$(s, t) = (8, 5)$ and decrypts exactly as Alice does. *[4]*
