mensaje = "Hola mi amor te quiero mucho"
clave = "perro"
clave_repetida = (clave * len(mensaje) // len(clave))[:len(mensaje)]
print(clave_repetida)