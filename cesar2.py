# Cifrado César con menú
import unicodedata

# Función para limpiar texto (quita acentos y deja solo letras y espacios)
def limpiar_texto(texto):
    texto = texto.lower()
    texto = ''.join(
        c for c in unicodedata.normalize('NFD', texto)
        if unicodedata.category(c) != 'Mn'
    )
    return texto

# Función genérica que desplaza las letras según la llave
def cifrar(texto, llave):
    resultado = ""
    for letra in texto:
        if letra.isalpha():
            base = ord('a') if letra.islower() else ord('A')
            nuevo_codigo = (ord(letra) - base + llave) % 26 + base
            resultado += chr(nuevo_codigo)
        else:
            resultado += letra  # deja espacios y símbolos igual
    return resultado

def encriptar(texto, llave):
    return cifrar(texto, llave)

def desencriptar(texto, llave):
    return cifrar(texto, -llave)

# Programa principal
print("=== CIFRADO CÉSAR ===")
print("1. Encriptar")
print("2. Desencriptar")
opcion = input("Elija una opción (1/2): ")

mensaje = input("Ingrese el mensaje: ")
llave = int(input("Ingrese la llave: "))

mensaje = limpiar_texto(mensaje)

if opcion == "1":
    print("Texto encriptado:", encriptar(mensaje, llave))
elif opcion == "2":
    print("Texto desencriptado:", desencriptar(mensaje, llave))
else:
    print("Opción no válida")
