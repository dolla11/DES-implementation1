# main.py - Test my DES

from des_encrypt import des_encrypt
from des_decrypt import des_decrypt

print("MY DES TEST")
print("-" * 30)

plaintext = "12344321DECAF123"
key = "BEEFCAFE12345678"

print(f"Plaintext:  {plaintext}")
print(f"Key:        {key}")

encrypted = des_encrypt(plaintext, key)
print(f"Encrypted:  {encrypted}")

decrypted = des_decrypt(encrypted, key)
print(f"Decrypted:  {decrypted}")

if decrypted == plaintext:
    print("WORKING")
else:
    print("BROKEN")

print("-" * 30)
print("DONE")