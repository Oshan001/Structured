# Lab Report: Caesar Cipher in Python

**Name:** Oshan Bajracharya  
**Roll No:** 230328 
**Date:** November 25, 2026

## 1. Aim

To implement the Caesar cipher in Python and use it to encrypt and decrypt text with a user-supplied key.

## 2. Objectives

- Understand how a substitution cipher based on a fixed shift works.
- Use character-code functions (`ord`, `chr`) and modular arithmetic in Python.
- Preserve letter case and leave non-alphabetic characters unchanged.
- Verify that decryption recovers the original message.

## 3. Theory

The Caesar cipher is one of the oldest and simplest encryption techniques, named after Julius Caesar, who used it to protect military messages. Each letter of the plaintext is replaced by the letter a fixed number of positions further along the alphabet. The number of positions is called the **key**.

If each letter is mapped to a number (A = 0, B = 1, ..., Z = 25), the operations are:

- **Encryption:** E(x) = (x + k) mod 26
- **Decryption:** D(x) = (x − k) mod 26

where *x* is the letter's position and *k* is the key. Because the modulus is 26, the alphabet wraps around, so with k = 3 the letter `Z` becomes `C`. Decryption is the same operation with the key negated, which is how the program reverses the encryption.

The cipher has only 25 meaningful keys, so it is very weak by modern standards and can be broken by trying every key (brute force) or by frequency analysis. It remains useful for learning the basic ideas behind cryptography.

## 4. Requirements

- Python 3.x
- Any text editor or IDE (for example IDLE, VS Code, or PyCharm)

## 5. Algorithm

1. Read the message and the integer key from the user.
2. For each character in the message:
   1. If it is an uppercase letter, shift it within `A–Z` using base `ord('A')`.
   2. If it is a lowercase letter, shift it within `a–z` using base `ord('a')`.
   3. Otherwise (space, digit, punctuation), keep it unchanged.
3. Join the processed characters to form the encrypted message.
4. Call the same function with the negated key to obtain the decrypted message.
5. Display both results.

## 6. Program

```python
def caesar_cipher(text, key):
    result = []
    for char in text:
        if char.isupper():
            base = ord("A")
        elif char.islower():
            base = ord("a")
        else:
            result.append(char)
            continue
        result.append(chr((ord(char) - base + key) % 26 + base))
    return "".join(result)


message = input("Enter the message: ")

try:
    key = int(input("Enter the key: "))
except ValueError:
    print("The key must be a whole number.")
    raise SystemExit

encrypted = caesar_cipher(message, key)
print("The encrypted message is:\n", encrypted)

decrypted = caesar_cipher(encrypted, -key)
print("The decrypted message is:\n", decrypted)
```

### Explanation of key lines

- `ord(char) - base` converts a letter to its position (0–25).
- `+ key` applies the shift.
- `% 26` wraps the result back into the alphabet. In Python, `%` returns a non-negative value for a positive modulus, so negative keys (used for decryption) work correctly.
- `+ base` converts the position back to a character code, and `chr(...)` turns it into a letter.
- The `try/except` block prevents a crash if the user enters a non-numeric key.

## 7. Test Cases and Output

| No. | Input message | Key | Encrypted output | Decrypted output |
|---|---|---|---|---|
| 1 | `Hello, World!` | 3 | `Khoor, Zruog!` | `Hello, World!` |
| 2 | `Attack at Dawn` | 5 | `Fyyfhp fy Ifbs` | `Attack at Dawn` |
| 3 | `xyz` | 3 | `abc` | `xyz` |
| 4 | `xyz` | 29 | `abc` | `xyz` |
| 5 | `Room 101` | 0 | `Room 101` | `Room 101` |

**Sample run (Test case 1):**

```
Enter the message: Hello, World!
Enter the key: 3
The encrypted message is:
 Khoor, Zruog!
The decrypted message is:
 Hello, World!
```

[Insert a screenshot of your own program output here.]

## 8. Observations and Analysis

- Uppercase and lowercase letters keep their case after encryption (`H` → `K`, `e` → `h`).
- Spaces, commas, digits, and punctuation are unchanged.
- Letters near the end of the alphabet wrap around to the start (`x` → `a` with key 3).
- Keys that differ by a multiple of 26 give identical results (key 3 and key 29), because the shift is taken modulo 26.
- A key of 0 (or any multiple of 26) leaves the message unchanged.
- In every test, decrypting with the negated key returned the original message exactly.

## 9. Limitations

- **Tiny key space:** only 25 useful keys, so an attacker can try them all in seconds.
- **Frequency patterns survive:** each letter always maps to the same letter, so letter-frequency analysis reveals the key.
- **Letters only:** digits and symbols are not encrypted, which can leak information.
- **English alphabet only:** accented and non-Latin characters are not shifted.

For these reasons the Caesar cipher must not be used to protect real data. Modern systems use algorithms such as AES.

## 11. Conclusion

The Caesar cipher was successfully implemented in Python. The program shifts letters by a user-defined key using modular arithmetic, preserves case, leaves other characters unchanged, and correctly recovers the original text by applying the negated key. The experiment demonstrated basic encryption and decryption, as well as the weakness of simple substitution ciphers, which motivates stronger modern cryptographic methods.
