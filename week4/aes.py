from Crypto.Cipher import AES
import time

key = b'1234567890123456'
cipher = AES.new(key, AES.MODE_EAX)

# Large data for testing performance
data = b"AES PERFORMANCE TEST " * 10000

start = time.time()

ciphertext, tag = cipher.encrypt_and_digest(data)

end = time.time()

print("Encryption completed")
print("Time taken:", end - start, "seconds")