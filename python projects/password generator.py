
import random
import string

def generate_password(length=12, use_letters=True, use_digits=True, use_symbols=True):
    characters = ''
    if use_letters:
        characters += string.ascii_letters  # a-zA-Z
    if use_digits:
        characters += string.digits         # 0-9
    if use_symbols:
        characters += string.punctuation    # !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~

    if not characters:
        raise ValueError("At least one character set must be selected!")

    password = ''.join(random.choice(characters) for _ in range(length))
    return password

if __name__ == "__main__":
    print("Generated password:", generate_password(length=16))