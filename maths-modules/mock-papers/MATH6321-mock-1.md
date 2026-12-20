# MATH6321 Introduction to Mathematical Cryptography: Mock Paper 1

*Written in the format of the official MATH6321 Exam Information sheet. This is **not** a real past paper.*

**Time allowed: 2 hours.** Answer **all five** questions. Each question is worth 20 marks.
Calculators are allowed. Show full working. Letters are numbered A = 0, B = 1, …, Z = 25.

**Useful information** (as would be provided):
- *El-Gamal:* public key $(G, q, g, h)$ with $h = g^k$, where $k$ is the private key. To encrypt $m \in G$, choose a secret $s$ and send
  $(c_1, c_2) = (g^s,\ m h^s)$. To decrypt, compute $m = c_2 c_1^{-k}$.
- *Knapsack scheme:* private key: a superincreasing $a_1 < \dots < a_n$, a modulus $M > \sum a_t$ and $w$ coprime to $M$.
  Public key: $b_t \equiv w a_t \bmod M$. To encrypt the bits $x$, send $c = \sum x_t b_t$. To decrypt,
  compute $c' \equiv w^{-1} c \bmod M$ and solve the superincreasing knapsack problem for $c'$.

---

## Question 1 (Classical cryptography) [20 marks]

(a) Encrypt the plaintext `MEET AT NOON` using the Vigenère cipher with keyword `KEY`. **[3]**

(b) Compute the Index of Coincidence of the string `MISSISSIPPI`, and the Mutual Index of Coincidence
of the strings `BANANA` and `CABANA`. Give exact fractions. **[4]**

(c) A long ciphertext is split into partial ciphertexts $s_1, s_2, s_3, s_4$ and $s_1, \dots, s_5$. For the
key length 4 the IoC values are about $0.039, 0.041, 0.037, 0.040$; for key length 5 they are about
$0.066, 0.063, 0.069, 0.064, 0.067$. Which key length is more likely, and why? **[3]**

(d) A Vigenère ciphertext is known to have key length 3. Using tables of Mutual Index of Coincidence
values, the most likely relative shifts are found to be
$$\beta_{1,2} \equiv k_1 - k_2 \equiv 2, \qquad \beta_{1,3} \equiv k_1 - k_3 \equiv 9, \qquad \beta_{2,3} \equiv k_2 - k_3 \equiv 7 \pmod{26}.$$
  (i) Check that these three congruences are consistent, and find all keys $(k_1,k_2,k_3)$ satisfying them. **[4]**
  (ii) Given that the keyword is a common three-letter English word, identify it. **[2]**

(e) Explain why the One Time Pad is perfectly secure when used correctly, and give two practical
disadvantages compared with the Vigenère cipher. **[4]**

---

## Question 2 (Enigma and LFSRs) [20 marks]

(a) A simplified Enigma machine works on an alphabet of **8** letters. Its key consists of:
- a plugboard using **exactly 2** plugs;
- **2** rotors chosen, in order, from a box of **3** fixed rotors, each set to one of its 8 starting positions;
- a single fixed reflector.

Compute the number of possible keys. Justify each factor. **[5]**

(b) Explain why an Enigma machine can never encrypt a letter to itself, and why this was a weakness. **[2]**

(c) Consider the LFSR of length 4 with taps $b = (1, 0, 0, 1)$.
  (i) Write down its update rule and its characteristic polynomial $c_b(x)$. **[2]**
  (ii) Starting from the initial fill $(1,0,0,0)$, write down the first 16 output bits. **[2]**
  (iii) Use the first 8 output bits to encrypt the ASCII bit string `01001000` (the letter H). **[1]**
  (iv) Given that $c_b(x)$ is irreducible, use the Main Theorem to find the period of every non-zero initial fill. **[3]**

(d) Now consider the LFSR of length 4 with taps $b = (1, 0, 1, 0)$.
  (i) Show that $c_b(x)$ is reducible, so the Main Theorem does not apply. **[1]**
  (ii) Find, by direct computation, the periods of the initial fills $(0,1,1,0)$ and $(1,0,0,0)$, and comment. **[4]**

---

## Question 3 (Public key cryptography) [20 marks]

(a) Alice and Bob perform Diffie–Hellman key exchange with $p = 23$ and primitive root $g = 5$. Alice's
private key is $k_A = 6$ and Bob's is $k_B = 15$. Compute the values they exchange and their shared key. **[4]**

(b) Alice sets up RSA with $p = 11$, $q = 17$ and $e = 7$.
  (i) Write down her public key and compute her private key $d$ using Euclid's algorithm. **[4]**
  (ii) Bob sends the message $m = 10$. Compute the ciphertext, and show that Alice's decryption recovers $m$. **[3]**
  (iii) Alice signs the message $m = 20$ using RSA digital signatures. What does she send, and how does Bob verify it? **[3]**

(c) Using El-Gamal in $G = (\mathbb{Z}/23\mathbb{Z})^\times$ with $g = 5$ and private key $k = 6$, compute the public key $h$.
Encrypt $m = 10$ with secret $s = 3$, then decrypt. **[4]**

(d) *(Unseen)* A careless user publishes an RSA key with $N = 899$. Explain why this key is insecure, beyond
the fact that $N$ is small, and recover the private factorisation. **[2]**

---

## Question 4 (Factorisation and discrete logs) [20 marks]

(a) Use Fermat's method to factor $N = 899$. Explain why Fermat's method succeeds so quickly here. **[4]**

(b) Use the Pollard Rho method for factoring, with $f(x) \equiv x^2 + 1 \bmod N$ and starting pair
$x_0 = y_0 = 2$, to find a non-trivial factor of $N = 8051$. Show each step. **[6]**

(c) Given that $2$ is a primitive root modulo $53$, use the Baby-Step Giant-Step algorithm to solve
$2^k \equiv 45 \pmod{53}$. Show both lists. **[7]**

(d) Compare the running time of Baby-Step Giant-Step with brute force for a group of order $n$, and state its main disadvantage. **[3]**

---

## Question 5 (Post-quantum cryptography) [20 marks]

(a) Bob chooses the superincreasing sequence $2, 3, 7, 14, 30$, modulus $M = 61$ and $w = 17$.
  (i) Check that these are valid choices and compute Bob's public key. **[3]**
  (ii) Alice encrypts the bit string $10110$. What does she send? **[2]**
  (iii) Bob receives the ciphertext $131$. Decrypt it. **[4]**

(b) In the simple noisy scheme, Alice chooses the prime $p = 151$.
  (i) Determine which values of $s$ are allowed for her private key, and check that $(s, t) = (8, 5)$ is a valid choice. **[2]**
  (ii) Compute her public key $(p, v)$. **[2]**
  (iii) Bob sends the noise value $r = 4$ using $a = 6$. Compute the ciphertext $e$ and show how Alice decrypts it. **[3]**

(c) Eve sees only Alice's public key. Use Gauss reduction on the lattice with basis $(v, 1)$, $(p, 0)$ to break the scheme. **[4]**
