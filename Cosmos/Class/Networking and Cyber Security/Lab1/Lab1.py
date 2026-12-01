def caesper_cipher(text, key):
    result = ""
    for char in text:
        if char.isupper():
            result += chr((ord(char) - 65 + key) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) - 97 + key) % 26 + 97)
        else:
            result += char
    return result


message = input("Enter the message: ")
key = int(input("Enter the key: "))

encryption = caesper_cipher(message, key)
print("The encrypted message is:\n", encryption)

decryption = caesper_cipher(encryption, -key)
print("The decrypted message is:\n", decryption)


