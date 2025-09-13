from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

def aes_encrypt_decrypt():
    
    data = input("Enter the data to be encrypted (AES): ").encode()

    
    key = get_random_bytes(16)

   
    cipher = AES.new(key, AES.MODE_CBC)
    ciphertext = cipher.encrypt(pad(data, AES.block_size))
    print(f"Encrypted (AES): {ciphertext}")

    decipher = AES.new(key, AES.MODE_CBC, iv=cipher.iv)
    plaintext = unpad(decipher.decrypt(ciphertext), AES.block_size)
    print(f"Decrypted (AES): {plaintext.decode()}")

aes_encrypt_decrypt()