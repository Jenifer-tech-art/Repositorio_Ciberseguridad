import hashlib

texto = "prueba de hash"
hash_fijo = hashlib.sha1(texto.encode("UTF-8")).hexdigest()
print("Texto original:", texto)
print("Hash SHA1:", hash_fijo)
hash_fijo2 = hashlib.sha256(texto.encode("UTF-8")).hexdigest()
print("Hash SHA256:", hash_fijo2)

with open("Turtle.jpg", "rb") as file:
    turtle = file.read()
    hash_turtle = hashlib.sha256(turtle).hexdigest()
    file.close()
    print("Hash SHA256:", hash_turtle)