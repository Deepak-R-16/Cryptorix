try:
    from Crypto.Cipher import AES
except ImportError:
    import subprocess
    import sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pycryptodome"])
    from Crypto.Cipher import AES

from Crypto.Cipher import AES
import os
import hashlib
import base64
import zlib  # For basic compression

def obfuscate_string(data):
    """Basic string obfuscation."""
    obfuscated = ''.join([chr(ord(c) + 5) for c in data])  # Simple Caesar cipher
    return obfuscated

def encrypt_file(file_name, key):
    """Encrypts a file using AES encryption."""
    try:
        cipher = AES.new(key, AES.MODE_EAX)
        with open(file_name, 'rb') as f:
            plaintext = f.read()

        # Compress plaintext
        compressed_plaintext = zlib.compress(plaintext)
        ciphertext, tag = cipher.encrypt_and_digest(compressed_plaintext)

        # Store nonce, ciphertext, and tag
        encrypted_data = cipher.nonce + ciphertext + tag
        encrypted_string = base64.b64encode(encrypted_data).decode('utf-8')

        # Obfuscate the encrypted string (basic obfuscation)
        obfuscated_string = obfuscate_string(encrypted_string)

        with open(file_name + '.enc', 'w') as f_enc:
            f_enc.write(obfuscated_string)

        print(f"Successfully encrypted '{file_name}' to '{file_name}.enc'")

    except FileNotFoundError:
        print(f"Error: File '{file_name}' not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

def generate_key_from_password(password, salt):
    """Generates a secure key from a password using PBKDF2."""
    password = password.encode()
    kdf = hashlib.pbkdf2_hmac('sha256', password, salt, 100000)
    return kdf

# Prompt user for filename
filename_to_encrypt = input("Enter the filename to encrypt: ")

# Generate a salt
salt = os.urandom(16)

# Prompt the user for a password
password = input("Enter a password to encrypt the key: ")

# Generate a key from the password
key = generate_key_from_password(password, salt)

# Save the salt
with open('salt.bin', 'wb') as salt_file:
    salt_file.write(salt)

# Encrypt the file
encrypt_file(filename_to_encrypt, key)
