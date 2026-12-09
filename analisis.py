
import matplotlib.pyplot as plt

def leer_archivo(nombre_archivo):
    with open(nombre_archivo, 'r', encoding='utf-8', errors='ignore') as archivo:
        contenido = archivo.read()

    contenidolimpio = contenido.lower()
    contenidolimpio = contenidolimpio.replace(" ","")
    contenidolimpio = contenidolimpio.replace("\n","")
    contenidolimpio = contenidolimpio.replace("\t","")
    contenidolimpio = contenidolimpio.replace("é","e")
    contenidolimpio = contenidolimpio.replace("á","a")
    contenidolimpio = contenidolimpio.replace("í","i")
    contenidolimpio = contenidolimpio.replace("ó","o")
    contenidolimpio = contenidolimpio.replace("ú","u")
    return contenidolimpio

def contar_letras(contenidolimpio):
    diccionario = {}
    if contenidolimpio is None:
        return None
    for letra in contenidolimpio:
        if letra in diccionario:
            diccionario[letra] += 1
        else:
            diccionario[letra] = 1
    return diccionario

def graficar_frecuencias(frecuencias):
    if frecuencias is None:
        return

    caracteres = list(frecuencias.keys())
    valores = list(frecuencias.values())

    plt.bar(caracteres, valores)
    plt.xlabel('Caracteres')
    plt.ylabel('Frecuencia')
    plt.title('Frecuencia de caracteres en el archivo')
    plt.show()

def Identifica_moda(frecuencias):
    max_frecuencia = max(frecuencias.values())
    moda = [letra for letra, frecuencia in frecuencias.items() if frecuencia == max_frecuencia]
    return moda
if __name__ == "__main__":
    nombre_archivo = input("Ingrese el nombre del archivo: ")
    archivo = leer_archivo(nombre_archivo)
    frecuencias = contar_letras(archivo)
    print("Frecuencia de caracteres:", frecuencias)
    graficar_frecuencias(frecuencias)
    moda, max_frecuencia = Identifica_moda(frecuencias)
    print("La letra con mayor frecuencia es:", moda)