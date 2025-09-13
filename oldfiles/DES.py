from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

def des_encrypt_decrypt():
  
    data = input("Enter the data to be encrypted (DES): ").encode()

  
    key = get_random_bytes(8)

    
    cipher = DES.new(key, DES.MODE_ECB)
    ciphertext = cipher.encrypt(pad(data, DES.block_size))
    print(f"Encrypted (DES): {ciphertext}")

  
    decipher = DES.new(key, DES.MODE_ECB)
    plaintext = unpad(decipher.decrypt(ciphertext), DES.block_size)
    print(f"Decrypted (DES): {plaintext.decode()}")

des_encrypt_decrypt()