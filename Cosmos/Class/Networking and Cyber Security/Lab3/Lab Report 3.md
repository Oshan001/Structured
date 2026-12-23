# Lab Report: Rail Fence Cipher in Python

**Name:** Oshan Bajracharya  
**Roll No:** 230328  
**Date:** November 25, 2026

## 1. Aim

To implement the Rail Fence cipher in Python and use it to encrypt and decrypt text using a chosen number of rails.

## 2. Objectives

- Understand how a transposition cipher differs from a substitution cipher.
- Generate the zig-zag pattern used by the Rail Fence cipher.
- Use lists, loops, and string slicing in Python.
- Verify that decryption recovers the original message.

## 3. Theory

The Rail Fence cipher is a **transposition cipher**. Unlike the Caesar, Vigenère, or Playfair ciphers, it does not replace letters with other letters; it only **rearranges the positions** of the plaintext characters. The key is the number of **rails** (rows).

### Encryption

1. The plaintext is written diagonally in a zig-zag pattern across the rails: down to the last rail, then back up to the first, and so on.
2. The ciphertext is obtained by reading the rails row by row, from the top rail to the bottom rail.

**Example:** plaintext `WEAREDISCOVEREDFLEEATONCE` with 3 rails:



![Rail Fence encryption with 3 rails](images/rail_fence_3_rails.png)

*Figure 1: Zig-zag pattern for `WEAREDISCOVEREDFLEEATONCE` with 3 rails. Each colour is one rail.*

Reading each rail from top to bottom gives:

- Rail 1: `WECRLTE`
- Rail 2: `ERDSOEEFEAOC`
- Rail 3: `AIVDEN`

Ciphertext: `WECRLTEERDSOEEFEAOCAIVDEN`

### Decryption

1. Build the same zig-zag pattern for the ciphertext length to find how many characters belong on each rail.
2. Split the ciphertext into rails of those sizes and fill them in order.
3. Read the zig-zag pattern again, taking the next unused character from the correct rail each time, to rebuild the plaintext.

### Key points

- The rail pattern repeats every `2 × (rails − 1)` characters.
- With 1 rail the text is unchanged.
- Since the letters themselves are not changed, letter frequencies are preserved, which makes the cipher easy to attack.

## 4. Requirements

- Python 3.x
- Any text editor or IDE (for example IDLE, VS Code, Google Colab, or PyCharm)

## 5. Algorithm

1. Read the choice (encrypt or decrypt), the number of rails, and the text from the user.
2. Generate the rail pattern: start at rail 0, move down one rail per character until the last rail, then move up until the first rail, and repeat.
3. **Encryption:** place each character on its rail, then join the rails from top to bottom.
4. **Decryption:**
   1. Count how many characters fall on each rail.
   2. Split the ciphertext into rails using those counts.
   3. Follow the rail pattern again and take the next character from the matching rail.
5. Display the result.

## 6. Program

```python
def rail_pattern(length, rails):
    """Return the rail number (row) for each position in the zig-zag."""
    pattern = []
    row, step = 0, 1

    for _ in range(length):
        pattern.append(row)

        if rails > 1:
            if row == 0:
                step = 1
            elif row == rails - 1:
                step = -1
            row += step

    return pattern


def encrypt(plaintext, rails):
    pattern = rail_pattern(len(plaintext), rails)
    fence = [""] * rails

    for char, row in zip(plaintext, pattern):
        fence[row] += char

    return "".join(fence)


def decrypt(ciphertext, rails):
    pattern = rail_pattern(len(ciphertext), rails)

    # Count how many characters belong to each rail
    counts = [pattern.count(r) for r in range(rails)]

    # Slice the ciphertext into its rails
    fence = []
    start = 0
    for c in counts:
        fence.append(list(ciphertext[start:start + c]))
        start += c

    # Read the zig-zag to rebuild the plaintext
    plaintext = ""
    index = [0] * rails
    for row in pattern:
        plaintext += fence[row][index[row]]
        index[row] += 1

    return plaintext


print("Rail Fence Cipher")
print("1. Encryption")
print("2. Decryption")

try:
    choice = int(input("Enter your choice: "))
    rails = int(input("Enter number of rails: "))
except ValueError:
    print("Please enter whole numbers only!")
    raise SystemExit

if rails < 1:
    print("Number of rails must be at least 1!")
elif choice == 1:
    plaintext = input("Enter plaintext: ")
    print("Ciphertext:", encrypt(plaintext, rails))
elif choice == 2:
    ciphertext = input("Enter ciphertext: ")
    print("Plaintext:", decrypt(ciphertext, rails))
else:
    print("Invalid choice!")
```

### Explanation of key functions

- `rail_pattern(length, rails)` produces the list of rail numbers for the zig-zag, for example `[0, 1, 2, 1, 0, 1, 2, ...]` for 3 rails. The `step` variable flips between `+1` (moving down) and `−1` (moving up) at the top and bottom rails.
- `encrypt()` appends each character to the string of its rail, then joins the rails in order.
- `decrypt()` uses `pattern.count(r)` to find the length of each rail, slices the ciphertext accordingly, and walks the pattern again, using the `index` list to keep track of the next unused character on each rail.
- The `try/except` block prevents a crash if the user enters a non-numeric choice or rail count.

## 7. Test Cases and Output

| No. | Plaintext | Rails | Encrypted output | Decrypted output |
|---|---|---|---|---|
| 1 | `WEAREDISCOVEREDFLEEATONCE` | 3 | `WECRLTEERDSOEEFEAOCAIVDEN` | `WEAREDISCOVEREDFLEEATONCE` |
| 2 | `HELLO WORLD` | 4 | `HWE OLORDLL` | `HELLO WORLD` |
| 3 | `CRYPTOGRAPHY` | 3 | `CTARPORPYYGH` | `CRYPTOGRAPHY` |
| 4 | `HELLO` | 2 | `HLOEL` | `HELLO` |
| 5 | `HELLO` | 1 | `HELLO` | `HELLO` |

**Sample run (Test case 1, encryption):**

```
Rail Fence Cipher
1. Encryption
2. Decryption
Enter your choice: 1
Enter number of rails: 3
Enter plaintext: WEAREDISCOVEREDFLEEATONCE
Ciphertext: WECRLTEERDSOEEFEAOCAIVDEN
```

**Sample run (Test case 1, decryption):**

```
Rail Fence Cipher
1. Encryption
2. Decryption
Enter your choice: 2
Enter number of rails: 3
Enter ciphertext: WECRLTEERDSOEEFEAOCAIVDEN
Plaintext: WEAREDISCOVEREDFLEEATONCE
```

**Diagram for Test case 2 (4 rails):**

![Rail Fence encryption with 4 rails](images/rail_fence_4_rails.png)

*Figure 2: Zig-zag pattern for `HELLO WORLD` with 4 rails (the underscore represents the space).*

## 8. Observations and Analysis

- The ciphertext contains exactly the same letters as the plaintext, only in a different order (a transposition).
- Case, spaces, digits, and punctuation are treated as ordinary characters, so they are moved too and are not lost (`HELLO WORLD` keeps its space in the ciphertext).
- With 2 rails, the ciphertext is the characters at even positions followed by those at odd positions (`HELLO` → `HLO` + `EL`).
- With 1 rail, the text is unchanged, and with as many rails as characters the pattern never turns back up, so the text is also unchanged.
- Decryption requires the same number of rails that was used for encryption.
- In every test, decryption returned the original message exactly.

## 9. Limitations

- **Very small key space:** the key is only the number of rails, which can be at most the length of the message, so an attacker can try every value quickly.
- **Letter frequencies are preserved:** because characters are only rearranged, the frequency pattern of the plaintext is visible in the ciphertext.
- **No secret beyond the rail count:** the zig-zag pattern is fixed, so knowing the algorithm and the number of rails reveals the message.
- **No input validation for the ciphertext length:** decryption with a wrong number of rails does not raise an error but produces meaningless text.

For these reasons the Rail Fence cipher must not be used to protect real data. It is useful for learning the idea of transposition, which modern ciphers combine with substitution.

## 10. Conclusion

The Rail Fence cipher was successfully implemented in Python. The program builds a zig-zag pattern for a given number of rails, encrypts text by reading the rails in order, and decrypts it by rebuilding the same pattern. The experiment demonstrated how a transposition cipher hides a message by rearranging characters instead of replacing them, and showed that, because letter frequencies are unchanged and the key space is small, it is easy to break by itself.
