from Crypto.Cipher import AES
import os
import turtle
import pyfiglet
import hashlib
import base64
import zlib  # For decompression

def unobfuscate_string(data):
    """Reverses basic string obfuscation."""
    unobfuscated = ''.join([chr(ord(c) - 5) for c in data])  # Reverse Caesar cipher
    return unobfuscated

def decrypt_and_run(file_name, key):
    """Decrypts a file and executes it."""
    try:
        with open(file_name, 'r') as f_enc:
            obfuscated_string = f_enc.read()

        # Deobfuscate the string
        encrypted_string = unobfuscate_string(obfuscated_string)

        # Decode from base64
        encrypted_data = base64.b64decode(encrypted_string)

        # Extract nonce, ciphertext and tag
        nonce = encrypted_data[:16]
        ciphertext = encrypted_data[16:-16]
        tag = encrypted_data[-16:]

        # Initialize AES cipher for decryption
        cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)

        # Decrypt ciphertext
        compressed_plaintext = cipher.decrypt_and_verify(ciphertext, tag)

        # Decompress plaintext
        plaintext = zlib.decompress(compressed_plaintext)

        # Execute the decrypted code
        exec(plaintext.decode('utf-8'))

        print(f"Successfully decrypted and executed '{file_name}'")
    except FileNotFoundError:
        print(f"Error: File '{file_name}' not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

def generate_key_from_password(password, salt):
    """Generates a secure key from a password using PBKDF2."""
    password = password.encode()
    kdf = hashlib.pbkdf2_hmac('sha256', password, salt, 100000)
    return kdf

# Load salt from file
try:
    with open('salt.bin', 'rb') as salt_file:
        salt = salt_file.read()
except FileNotFoundError:
    print("Error: 'salt.bin' not found. Please encrypt a file first.")
    exit()

# Ask the user for the password
password = input("Enter the password used to encrypt the file: ")

# Generate a key from the password and the salt
key = generate_key_from_password(password, salt)

# Ask the user for the filename to decrypt
filename_to_decrypt = input("Enter the filename to decrypt: ")

# Decrypt and run the specified file
decrypt_and_run(filename_to_decrypt, key)
