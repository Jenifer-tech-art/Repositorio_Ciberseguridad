import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding

key_chacha = os.urandom(32)  # Generate a random 256-bit key for ChaCha20
nonce_chacha = os.urandom(16)   # Generate a random 96-bit IV for ChaCha20
data ="Mensaje a encriptar"
data2 = data.encode("UTF-8")

cipher_chacha = Cipher(algorithms.ChaCha20(key_chacha, nonce_chacha), None)
encriptador_chacha = cipher_chacha.encryptor()
cifrado_chacha = encriptador_chacha.update(data2) + encriptador_chacha.finalize()
desencriptador_chacha = cipher_chacha.decryptor()
descifrado_chacha = desencriptador_chacha.update(cifrado_chacha) + desencriptador_chacha.finalize()


print("Llave")
print(key_chacha)
print("Cifrado")
print(cifrado_chacha)
print("Descifrado")
print(descifrado_chacha.decode("UTF-8"))
