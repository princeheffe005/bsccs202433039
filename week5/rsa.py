from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

key = RSA.generate(2048)

cipher_public = PKCS1_OAEP.new(key.publickey())
cipher_private = PKCS1_OAEP.new(key)

messages = [b"TEST1", b"TEST2", b"SECURE DATA"]

for msg in messages:
    encrypted = cipher_public.encrypt(msg)
    decrypted = cipher_private.decrypt(encrypted)

    print("Original:", msg.decode())
    print("Decrypted:", decrypted.decode())
    print("---")