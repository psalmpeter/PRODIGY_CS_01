def caesar_cipher(text, shift, mode):
    result = ""
    if mode == "decode":
        shift = -shift
    
    for char in text:
        if char.isalpha():
            # Determine ASCII base (uppercase or lowercase)
            start = ord('A') if char.isupper() else ord('a')
            # Shift character and wrap around alphabet using modulo 26
            new_char = chr((ord(char) - start + shift) % 26 + start)
            result += new_char
        else:
            # Keep non-alphabetical characters as they are
            result += char
    return result

# User Input
mode = input("Type 'encode' to encrypt, 'decode' to decrypt:\n").lower()
message = input("Type your message:\n")
shift = int(input("Type the shift number:\n"))

# Execution
output = caesar_cipher(message, shift, mode)
print(f"Here is the {mode}d result: {output}")

