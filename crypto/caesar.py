import string

ALPHABET = string.ascii_uppercase

def decrypt_caesar(text, key):
    result = ""
    for c in text.upper():
        if c in ALPHABET:
            index = (ALPHABET.index(c) - key) % 26
            result += ALPHABET[index]
        else:
            result += c
    return result
