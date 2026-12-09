import rsa
import hashlib

def llave_publica():
    with open("public_key1.pem", "rb") as file:
        public_key = rsa.PublicKey.load_pkcs1(file.read())
        return public_key

def llave_privada():
    with open("private_key1.pem", "rb") as file:
        private_key = rsa.PrivateKey.load_pkcs1(file.read())
        return private_key

# Obteniendo hash de documentos
def hash_documento(documento_path):
    sha = hashlib.sha256()
    with open(documento_path, "rb") as file:
        for blokes in iter(lambda: file.read(2048), b""):
            sha.update(blokes)
    return sha.digest()

# Firmar documento con llave privada
def firma_documento(documento_path, llave_privada):
    hash_doc = hash_documento(documento_path)
    firma = rsa.sign(hash_doc, llave_privada, 'SHA-256')
    with open("firma_documento.bin", "wb") as f:
        f.write(firma)
    print("Documento firmado correctamente.")

# Verificar firma con llave pública
def verificar_firma(documento_path, llave_publica):
    hash_doc = hash_documento(documento_path)
    try:
        with open("firma_documento.bin", "rb") as file:
            firma = file.read()
            rsa.verify(hash_doc, firma, llave_publica)
            print("La firma es válida. El documento no ha sido alterado.")
    except rsa.VerificationError:
        print(" La firma NO es válida. El documento ha sido alterado.")
    except Exception as e:
        print(f"Error al verificar la firma: {e}")

# Menú interactivo
def menu():
    documento_path = "Kitty.jpg"
    pub = llave_publica()
    priv = llave_privada()

    while True:
        print("\n--- MENÚ ---")
        print("1. Firmar documento")
        print("2. Verificar firma")
        print("3. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            firma_documento(documento_path, priv)
        elif opcion == "2":
            verificar_firma(documento_path, pub)
        elif opcion == "3":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida, intenta de nuevo.")

if __name__ == "__main__":
    menu()
