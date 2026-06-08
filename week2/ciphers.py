def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            shift_base = 65 if char.isupper() else 97
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            result += char
    return result


def vigenere_encrypt(text, key):
    result = ""
    key_index = 0

    for char in text:
        if char.isalpha():
            shift = ord(key[key_index % len(key)].lower()) - 97
            base = 65 if char.isupper() else 97
            result += chr((ord(char) - base + shift) % 26 + base)
            key_index += 1
        else:
            result += char
    return result


print("\n--- TESTING RESULTS ---")

print("Caesar Test 1:", caesar_encrypt("HELLO", 3))
print("Caesar Test 2:", caesar_encrypt("CRYPTO", 5))

print("Vigenere Test 1:", vigenere_encrypt("HELLO", "KEY"))
print("Vigenere Test 2:", vigenere_encrypt("TEST", "ABC"))