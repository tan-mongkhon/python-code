from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
from Crypto.Random import get_random_bytes

def rsa_encrypt_decrypt():
    
    data = input("Enter the data to be encrypted (RSA): ").encode()

    
    key = RSA.generate(2048)
    public_key = key.publickey()

    
    cipher = PKCS1_OAEP.new(public_key)
    ciphertext = cipher.encrypt(data)
    print(f"Encrypted (RSA): {ciphertext}")

   
    decipher = PKCS1_OAEP.new(key)
    plaintext = decipher.decrypt(ciphertext)
    print(f"Decrypted (RSA): {plaintext.decode()}")

rsa_encrypt_decrypt()