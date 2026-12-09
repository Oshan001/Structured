# Lab Report: Polyalphabetic (Vigenère) and Playfair Ciphers in Python

**Name:** Oshan Bajracharya  
**Roll No:** 230328  
**Date:** November 25, 2026

## 1. Aim

To implement the polyalphabetic (Vigenère) cipher and the Playfair cipher in Python, and use them to encrypt and decrypt text with a keyword.

## 2. Objectives

- Understand how a polyalphabetic cipher differs from a monoalphabetic one such as the Caesar cipher.
- Apply a repeating keyword to give each letter a different shift.
- Understand how a digraph (two-letter) cipher works, and build a 5×5 key matrix from a keyword.
- Use modular arithmetic, string indexing, and nested loops in Python.
- Verify that decryption recovers the original message in both ciphers.

## 3. Theory

### 3.1 Polyalphabetic (Vigenère) cipher

A polyalphabetic cipher uses more than one substitution alphabet. In the Vigenère cipher, a keyword is repeated along the length of the plaintext, and each keyword letter gives the shift for the plaintext letter above it. The same plaintext letter can therefore be encrypted to different ciphertext letters at different positions.

If each letter is mapped to a number (A = 0, B = 1, ..., Z = 25), the operations are:

- **Encryption:** C(i) = (P(i) + K(i mod m)) mod 26
- **Decryption:** P(i) = (C(i) − K(i mod m)) mod 26

where *P(i)* is the *i*-th plaintext letter, *K* is the keyword of length *m*, and *C(i)* is the *i*-th ciphertext letter.

**Example:** plaintext `HELLO` with keyword `KEYKE`:

| Letter | H | E | L | L | O |
|---|---|---|---|---|---|
| Plaintext value | 7 | 4 | 11 | 11 | 14 |
| Key letter | K | E | Y | K | E |
| Key value | 10 | 4 | 24 | 10 | 4 |
| Sum mod 26 | 17 | 8 | 9 | 21 | 18 |
| Ciphertext | R | I | J | V | S |

The two `L` characters are encrypted to different letters (`J` and `V`), which hides the letter-frequency pattern that breaks the Caesar cipher. A keyword of length 1 reduces the cipher to a Caesar cipher.

### 3.2 Playfair cipher

The Playfair cipher encrypts **pairs of letters** (digraphs) instead of single letters, which makes simple frequency analysis much harder.

**Key matrix.** A 5×5 matrix is built by writing the keyword (without repeated letters) first, then the remaining letters of the alphabet. Since the matrix has only 25 cells, `I` and `J` share one cell (`J` is replaced by `I`). For the keyword `MONARCHY`:

|   | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| **0** | M | O | N | A | R |
| **1** | C | H | Y | B | D |
| **2** | E | F | G | I | K |
| **3** | L | P | Q | S | T |
| **4** | U | V | W | X | Z |

**Preparing the plaintext.**

1. Convert to uppercase, replace `J` with `I`, and remove non-letters.
2. Split the text into pairs.
3. If both letters of a pair are the same, insert `X` between them.
4. If the final pair has only one letter, add `X` at the end.

**Encryption rules** (for each pair):

- **Same row:** replace each letter with the letter to its right (wrapping around).
- **Same column:** replace each letter with the letter below it (wrapping around).
- **Rectangle:** replace each letter with the letter in its own row and in the column of the other letter.

**Decryption rules.** Letters in the same row move **left**, letters in the same column move **up**, and the rectangle rule is unchanged.



## 5. Algorithm

### 5.1 Polyalphabetic cipher

1. Read the plaintext and the keyword from the user.
2. Check that the keyword contains only alphabets.
3. Convert the plaintext and the keyword to uppercase.
4. For each plaintext letter at position *i*:
   1. Find its index *p* in the alphabet `A–Z`.
   2. Find the index *k* of the key letter at position `i % len(key)`.
   3. Compute `c = (p + k) % 26` and append `alphabet[c]` to the ciphertext.
5. To decrypt, repeat the process using `p = (c − k) % 26`.
6. Display the encrypted and decrypted text.

### 5.2 Playfair cipher

1. Read the keyword and the plaintext from the user.
2. Generate the 5×5 matrix from the keyword (`J` treated as `I`).
3. Prepare the plaintext into digraphs, inserting `X` where needed.
4. For each digraph, locate both letters in the matrix and apply the row, column, or rectangle rule.
5. Join the results to form the ciphertext.
6. To decrypt, apply the reverse rules to each digraph of the ciphertext.
7. Display the matrix, the encrypted text, and the decrypted text.

## 6. Program

### 6.1 Polyalphabetic cipher

```python
# polyalphabetic cipher
def encrypt(plaintext, key):
    plaintext = plaintext.upper()
    key = key.upper()

    list1 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    ciphertext = ""

    for i in range(len(plaintext)):
        p = list1.index(plaintext[i])
        k = list1.index(key[i % len(key)])

        c = (p + k) % 26
        ciphertext += list1[c]

    return ciphertext


def decrypt(ciphertext, key):
    ciphertext = ciphertext.upper()
    key = key.upper()

    list1 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    plaintext = ""

    for i in range(len(ciphertext)):
        c = list1.index(ciphertext[i])
        k = list1.index(key[i % len(key)])

        p = (c - k) % 26
        plaintext += list1[p]

    return plaintext


plaintext = input("Enter the plain text: ")
key = input("Enter the key: ")

if not key.isalpha():
    print("Please enter alphabets only!")
elif not key:
    print("Key cannot be empty!")
else:
    encrypted = encrypt(plaintext, key)
    print("Encrypted text:", encrypted)

    decrypted = decrypt(encrypted, key)
    print("\nDecrypted text:", decrypted)
```

**Explanation of key lines**

- `list1.index(plaintext[i])` converts a letter to its position (0–25).
- `key[i % len(key)]` repeats the keyword by wrapping back to its first letter.
- `(p + k) % 26` applies the shift and wraps around the alphabet.
- `list1[c]` converts the resulting position back to a letter.
- `key.isalpha()` rejects keys containing digits, spaces, or symbols.

### 6.2 Playfair cipher

```python
# playfair cipher
def generate_matrix(key):
    key = key.upper().replace("J", "I")
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

    matrix = ""

    for char in key + alphabet:
        if char.isalpha() and char not in matrix:
            matrix += char

    return [list(matrix[i:i+5]) for i in range(0, 25, 5)]


def prepare_text(text):
    text = text.upper().replace("J", "I")
    text = "".join(c for c in text if c.isalpha())

    result = ""
    i = 0

    while i < len(text):
        a = text[i]

        if i + 1 == len(text):
            b = "X"
            i += 1
        elif text[i] == text[i+1]:
            b = "X"
            i += 1
        else:
            b = text[i+1]
            i += 2

        result += a + b

    return result


def encrypt(text, matrix):
    result = ""

    for i in range(0, len(text), 2):
        a, b = text[i], text[i+1]

        for r in range(5):
            for c in range(5):
                if matrix[r][c] == a:
                    r1, c1 = r, c
                if matrix[r][c] == b:
                    r2, c2 = r, c

        if r1 == r2:
            result += matrix[r1][(c1+1) % 5]
            result += matrix[r2][(c2+1) % 5]

        elif c1 == c2:
            result += matrix[(r1+1) % 5][c1]
            result += matrix[(r2+1) % 5][c2]

        else:
            result += matrix[r1][c2]
            result += matrix[r2][c1]

    return result


def decrypt(text, matrix):
    result = ""

    for i in range(0, len(text), 2):
        a, b = text[i], text[i+1]

        for r in range(5):
            for c in range(5):
                if matrix[r][c] == a:
                    r1, c1 = r, c
                if matrix[r][c] == b:
                    r2, c2 = r, c

        if r1 == r2:
            result += matrix[r1][(c1-1) % 5]
            result += matrix[r2][(c2-1) % 5]

        elif c1 == c2:
            result += matrix[(r1-1) % 5][c1]
            result += matrix[(r2-1) % 5][c2]

        else:
            result += matrix[r1][c2]
            result += matrix[r2][c1]

    return result


key = input("Enter the key: ")
plaintext = input("Enter the plaintext: ")

matrix = generate_matrix(key)
prepared = prepare_text(plaintext)

print("\nPlayfair Matrix:")
for row in matrix:
    print(row)

encrypted = encrypt(prepared, matrix)
print("\nEncrypted text:", encrypted)

decrypted = decrypt(encrypted, matrix)
print("Decrypted text:", decrypted)
```

**Explanation of key functions**

- `generate_matrix(key)` merges the keyword with the alphabet, skips repeated letters, and splits the 25 letters into five rows.
- `prepare_text(text)` cleans the input and builds digraphs, inserting `X` between double letters and at the end if the length is odd.
- `encrypt(text, matrix)` finds the row and column of each letter in a pair and applies the same-row, same-column, or rectangle rule.
- `decrypt(text, matrix)` does the reverse, using `-1` instead of `+1` for rows and columns.
- `% 5` makes the movement wrap around the edges of the matrix.

## 7. Test Cases and Output

### 7.1 Polyalphabetic cipher

| No. | Plaintext | Key | Encrypted output | Decrypted output |
|---|---|---|---|---|
| 1 | `hello` | `keyke` | `RIJVS` | `HELLO` |
| 2 | `ATTACKATDAWN` | `LEMON` | `LXFOPVEFRNHR` | `ATTACKATDAWN` |
| 3 | `CRYPTOGRAPHY` | `KEY` | `MVWZXMQVYZLW` | `CRYPTOGRAPHY` |
| 4 | `HELLO` | `A` | `HELLO` | `HELLO` |
| 5 | `xyz` | `b` | `YZA` | `XYZ` |

**Sample run (Test case 1):**

```
Enter the plain text: hello
Enter the key: keyke
Encrypted text: RIJVS

Decrypted text: HELLO
```

### 7.2 Playfair cipher

| No. | Keyword | Plaintext | Prepared digraphs | Encrypted output | Decrypted output |
|---|---|---|---|---|---|
| 1 | `monarchy` | `instruments` | `IN ST RU ME NT SX` | `GATLMZCLRQXA` | `INSTRUMENTSX` |
| 2 | `keyword` | `balloon` | `BA LX LO ON` | `CBIZSCES` | `BALXLOON` |
| 3 | `monarchy` | `jazz` | `IA ZX ZX` | `SBUZUZ` | `IAZXZX` |

**Sample run (Test case 1):**

```
Enter the key: monarchy
Enter the plaintext: instruments

Playfair Matrix:
['M', 'O', 'N', 'A', 'R']
['C', 'H', 'Y', 'B', 'D']
['E', 'F', 'G', 'I', 'K']
['L', 'P', 'Q', 'S', 'T']
['U', 'V', 'W', 'X', 'Z']

Encrypted text: GATLMZCLRQXA
Decrypted text: INSTRUMENTSX
```

**Working for Test case 1:**

| Pair | Rule | Result |
|---|---|---|
| IN | Rectangle (I at row 2, col 3; N at row 0, col 2) | GA |
| ST | Same row (row 3) | TL |
| RU | Rectangle (R at row 0, col 4; U at row 4, col 0) | MZ |
| ME | Same column (column 0) | CL |
| NT | Rectangle (N at row 0, col 2; T at row 3, col 4) | RQ |
| SX | Same column (column 3, wraps from last row to first) | XA |

## 8. Observations and Analysis

**Polyalphabetic cipher**

- The input is converted to uppercase, so the output is always in capital letters.
- Repeated plaintext letters give different ciphertext letters (the two `L` in `HELLO` become `J` and `V`).
- A key of `A` means a shift of 0, so the text is unchanged (Test case 4).
- Letters near the end of the alphabet wrap around to the start (`Z` with key `B` gives `A`).
- A keyword shorter than the message is repeated automatically.

**Playfair cipher**

- The key matrix contains the keyword letters first (without repeats), followed by the unused letters of the alphabet.
- `J` is treated as `I`, so the matrix has exactly 25 letters.
- The extra `X` at the end of the decrypted text (`INSTRUMENTSX`) is padding added to make the length even.
- Double letters are separated by `X` (`BALLOON` becomes `BA LX LO ON`).
- The same plaintext letter can encrypt to different letters depending on its partner in the digraph.

**Both ciphers:** in every test, decryption returned the original (or prepared) text exactly.

## 9. Limitations

**Polyalphabetic cipher**

- **Letters only:** the program fails with a `ValueError` if the plaintext contains spaces, digits, or punctuation, because `list1.index()` cannot find them.
- **Case is lost:** all text is converted to uppercase.
- **Unreachable check:** an empty key is already rejected by `key.isalpha()` (which returns `False` for an empty string), so the `elif not key` branch is never reached.
- **Repeating key:** a short keyword can be found using the Kasiski test or the index of coincidence, after which the cipher reduces to several Caesar ciphers that can be broken by frequency analysis.

**Playfair cipher**

- **Padding is not removed:** the decrypted text keeps the inserted `X` characters, and the original `J` appears as `I`.
- **Spaces, digits, and case are lost:** only letters are processed and the output is uppercase.
- **Weak by modern standards:** the cipher can be broken with digraph frequency analysis and known-plaintext attacks.

For these reasons, neither cipher is suitable for protecting real data. Modern systems use algorithms such as AES.

## 10. Conclusion

The polyalphabetic (Vigenère) cipher and the Playfair cipher were successfully implemented in Python. The Vigenère program applies a repeating keyword so that each letter is shifted by a different amount, while the Playfair program builds a 5×5 key matrix and encrypts pairs of letters using the row, column, and rectangle rules. Both programs correctly recovered the original text during decryption. The experiment showed that polyalphabetic and digraph ciphers hide letter-frequency patterns better than a simple Caesar cipher, while also highlighting practical issues such as padding, input handling, and the merging of `I` and `J`.
