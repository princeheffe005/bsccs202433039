from cryptography.fernet import Fernet

# Generate a key
key = Fernet.generate_key()

# Create cipher object
cipher = Fernet(key)

# Message to encrypt
message = b"Cryptography"

# Encrypt
encrypted = cipher.encrypt(message)

# Decrypt
decrypted = cipher.decrypt(encrypted)

print("Original Message:", message.decode())
print("Encrypted Message:", encrypted.decode())
print("Decrypted Message:", decrypted.decode())