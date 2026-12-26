# MATH6321 Mathematical Cryptography: Mock Paper 3

*A practice paper written from the MATH6321 lecture notes and the official Exam Information sheet. It is **not** a real past paper.*

**Time allowed: 2 hours.** Answer **all five** questions. Each question is worth 20 marks. A calculator is allowed.
As in the real exam, El-Gamal, Dixon's method, Pollard Rho for discrete logs, Index Calculus and the Knapsack scheme
are given on the Useful Information sheet. Show full working.

---

## Question 1 (Classical cryptography) [20 marks]

(a) The ciphertext `ZLUK TVYL AYVVWZ` was produced by a Caesar cipher with an unknown shift. Find the shift and the plaintext, explaining your method. **[3]**

(b) A monoalphabetic substitution cipher uses the keyword `ZEBRAS`. The cipher alphabet is the keyword followed by the remaining letters of the alphabet in order.
  (i) Write down the cipher alphabet and encrypt `FLEE AT ONCE`. **[2]**
  (ii) Explain why a substitution cipher is much harder to brute-force than a Caesar cipher, yet is still easy to break for long messages. **[2]**

(c) In a long Vigenère ciphertext, the trigram `QXV` appears four times, at positions 13, 37, 73 and 133. Use the Kasiski test to suggest likely key lengths. **[3]**

(d) Encrypt `STATISTICS` with the Vigenère cipher, keyword `SUM`. **[3]**

(e) Compute the Index of Coincidence of `STATISTICS`, and the Mutual Index of Coincidence of `TREE` and `STREET`. **[3]**

(f) Alice reuses the same one-time-pad key $k$ for two 8-bit messages. Eve intercepts $c_1 = 11001010$ and $c_2 = 01000111$, and later learns that $m_1 = 01101100$. Find $m_2$ and $k$, and explain why this shows a one-time pad must never be reused. **[4]**

---

## Question 2 (Enigma and LFSRs) [20 marks]

(a) A simplified Enigma machine works on an alphabet of **10** letters. A key consists of: an ordered choice of 3 different rotors from a box of 4; a starting position (one of 10) for each rotor; and a plugboard with exactly **2** cables, each swapping a pair of letters. How many keys are there? Briefly explain what the reflector does. **[5]**

(b) Consider the LFSR of length 5 with taps $b = (1, 0, 1, 0, 0)$.
  (i) Write down its update rule and characteristic polynomial $c_b(x)$. **[2]**
  (ii) From the initial fill $(0, 0, 0, 0, 1)$, write down the first 15 output bits. **[2]**
  (iii) You are told that $c_b(x)$ is irreducible. Use the Main Theorem to find the period of every non-zero initial fill. **[2]**

(c) A black-and-white $3 \times 3$ picture is read row by row as the bit string $101010101$ (1 = black). It is encrypted with the output of the LFSR with taps $(1, 1, 0)$ and initial fill $(1, 0, 0)$. Find the encrypted picture, and explain how the receiver decrypts it. **[3]**

(d) *(Unseen)* An LFSR of length 3 with unknown taps $(b_0, b_1, b_2)$ produces the output $0, 1, 1, 1, 0, 1, \dots$. Set up and solve linear equations mod 2 to recover the taps. What period does this LFSR have from this fill? **[4]**

(e) Explain why the output of any LFSR of length $n$ is eventually periodic, with period at most $2^n - 1$ for a non-zero fill. **[2]**

---

## Question 3 (Public key cryptography) [20 marks]

(a) Alice and Bob use Diffie–Hellman with $p = 31$ and primitive root $g = 3$. Alice's secret is $a = 7$ and Bob's is $b = 11$. Compute the values they exchange and their shared key. Explain how an active attacker could carry out a man-in-the-middle attack. **[4]**

(b) Alice's RSA modulus is $N = 17 \times 23$ with $e = 5$.
  (i) Compute $\varphi(N)$ and use Euclid's algorithm to find her private key $d$. **[3]**
  (ii) Bob sends $m = 20$. Compute the ciphertext. **[2]**

(c) Using the RSA signature scheme from the notes, Bob challenges Alice with the auxiliary message $m_0 = 30$. Given that $30^{141} \equiv 268 \pmod{391}$, what does Alice send as her signature, and what does Bob compute to verify it? **[3]**

(d) Alice uses the El-Gamal signature scheme in $G = (\mathbb Z/23\mathbb Z)^\times$, with primitive root $g = 5$ and private key $k = 3$.
  (i) Compute her public key $h$. **[1]**
  (ii) She signs the auxiliary message $m_0 = 14$ with secret value $s = 9$. Compute her signature $(m_0, m_1, m_2)$. **[3]**
  (iii) Show how Bob verifies the signature. **[1]**

(e) *(Unseen)* Two users publish the RSA moduli $N_1 = 391$ and $N_2 = 493$. Explain how Eve can factor both immediately, and do so. **[3]**

---

## Question 4 (Factorisation and discrete logs) [20 marks]

(a) Use Fermat's method to factor $N = 1147$. **[3]**

(b) Use Pollard's Rho method with $f(x) = x^2 + 1 \bmod N$ and starting values $x_0 = y_0 = 2$ to find a non-trivial factor of $N = 1037$. **[5]**

(c) Use Dixon's method with smoothness bound $B = 7$ to factor $N = 323$, using the congruences
$$26^2 \equiv 30, \quad 31^2 \equiv 315, \quad 33^2 \equiv 120, \quad 49^2 \equiv 140 \pmod{323}.$$
Find **two** different non-zero null vectors, and show that each gives a factor. **[6]**

(d) In $G = (\mathbb Z/53\mathbb Z)^\times$, $g = 2$ is a primitive root. Use Index Calculus with factor base $\{2, 3, 5\}$ to find $\operatorname{dlog}_2(37)$, using the relations $2^{12} \equiv 15$ and $2^{17} \equiv 3 \pmod{53}$ and the fact that $37 \cdot 2^4 \equiv 9 \pmod{53}$. Check your answer using $37 \cdot 2^{12} \equiv 25 \pmod{53}$. **[6]**

---

## Question 5 (Post-quantum cryptography) [20 marks]

(a) Bob sets up a knapsack scheme with the superincreasing sequence $r = (3, 5, 11, 20, 41)$, modulus $M = 89$ and multiplier $w = 24$.
  (i) Check that these are valid choices and compute Bob's public key. **[3]**
  (ii) Alice encrypts the bit string $01101$. What does she send? **[2]**
  (iii) Bob receives the ciphertext $138$. Given $24^{-1} \equiv 26 \pmod{89}$, decrypt it. **[3]**

(b) Briefly explain how an instance of the knapsack problem can be viewed as a Short Vector Problem in a lattice, and why that matters for security. **[3]**

(c) In the simple noisy scheme, Alice chooses the prime $p = 167$.
  (i) Find the allowed values of $s$, and check that $(s, t) = (9, 4)$ is a valid private key. **[2]**
  (ii) Compute her public key $(p, v)$. **[1]**
  (iii) Bob sends the noise value $r = 5$ using $a = 7$. Compute the ciphertext $e$, and show how Alice recovers $r$. **[3]**

(d) Eve sees only $(p, v)$. Use Gauss reduction on the lattice with basis $(v, 1), (p, 0)$ to recover Alice's private key. **[3]**
