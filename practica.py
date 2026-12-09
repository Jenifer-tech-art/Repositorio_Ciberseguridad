from flask import Flask, request, render_template_string, flash, redirect
import rsa
import hashlib
import os

app = Flask(__name__)
app.secret_key = "12345"

# Carpeta para guardar archivos
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

if not os.path.exists("private_key1.pem"):
    public_key, private_key = rsa.newkeys(2048)

    with open("private_key1.pem", "wb") as f:
        f.write(private_key.save_pkcs1())

    with open("public_key1.pem", "wb") as f:
        f.write(public_key.save_pkcs1())


def llave_publica():
    with open("public_key1.pem", "rb") as f:
        return rsa.PublicKey.load_pkcs1(f.read())


def llave_privada():
    with open("private_key1.pem", "rb") as f:
        return rsa.PrivateKey.load_pkcs1(f.read())


# -----------------------------
# HASH DEL DOCUMENTO
# -----------------------------

def hash_documento(archivo):
    sha = hashlib.sha256()
    with open(archivo, "rb") as f:
        for bloque in iter(lambda: f.read(2048), b""):
            sha.update(bloque)
    return sha.digest()


# -----------------------------
# FIRMAR DOCUMENTO
# -----------------------------

def firmar_documento(archivo):
    privada = llave_privada()
    with open(archivo, "rb") as f:
        contenido = f.read()
    firma = rsa.sign(contenido, privada, "SHA-256")
    with open(archivo + ".firma", "wb") as f:
        f.write(firma)


# -----------------------------
# VERIFICAR DOCUMENTO
# -----------------------------

def verificar_documento(archivo):
    if not os.path.exists(archivo + ".firma"):
        return False
    publica = llave_publica()
    with open(archivo, "rb") as f:
        contenido = f.read()
    with open(archivo + ".firma", "rb") as f:
        firma = f.read()
    try:
        rsa.verify(contenido, firma, publica)
        return True
    except rsa.VerificationError:
        return False


# -----------------------------
# HTML + CSS
# -----------------------------

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Firma de documentos</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://fonts.googleapis.com/css2?family=Coiny&family=DynaPuff:wght@400..700&display=swap" rel="stylesheet">
    <style>
        body {
            background: #222;
            font-family: "Coiny", system-ui;
        }
        .contenedor {
            max-width: 800px;
            margin: 80px auto;
            background: #DBCEC3;
            border-radius: 30px;
            padding: 60px;
        }
        .titulo {
            text-align: center;
            margin-bottom: 35px;
            text-transform: uppercase;
            text-decoration: underline;
        }
        .titulo h1, .titulo p {
            font-family: "DynaPuff", system-ui;
        }
        .area-archivo {
            border: 2px dashed #2878bd;
            padding: 35px;
            text-align: center;
            margin-bottom: 25px;
        }
        .botones {
            text-align: center;
            margin-top: 25px;
        }
        /* Botones personalizados */
        .btn-primary {
            background-color: #B87333;
            border: none;
            color: #fff;
        }
        .btn-primary:hover, .btn-primary:active {
            background-color: #8B4513;
        }
        .btn-success {
            background-color: #CD853F;
            border: none;
            color: #fff;
        }
        .btn-success:hover, .btn-success:active {
            background-color: #A0522D;
        }
        .btn-danger {
            background-color: #A0522D;
            border: none;
            color: #fff;
        }
        .btn-danger:hover, .btn-danger:active {
            background-color: #7B3F00;
        }
        .form-control {
            border-radius: 30px;
            color: #222;
        }
    </style>
</head>
<body>
<div class="container">
    <div class="contenedor">
        <div class="titulo">
            <h1 class="fw-bold">Firma de documentos</h1>
            <p>Sistema de firma y verificación digital</p>
        </div>
        <form method="POST" enctype="multipart/form-data">
            <div class="area-archivo">
                <h5>Selecciona un documento</h5>
                <input type="file" name="archivo" class="form-control mt-3" required>
            </div>
            <div class="botones">
                <button type="submit" name="accion" value="firmar" class="btn btn-primary btn-lg">Firmar documento</button>
                <button type="submit" name="accion" value="verificar" class="btn btn-success btn-lg">Verificar documento</button>
            </div>
        </form>
        {% with mensajes = get_flashed_messages() %}
            {% for mensaje in mensajes %}
                <div class="alert alert-info text-center mt-4">{{ mensaje }}</div>
            {% endfor %}
        {% endwith %}
        <div class="text-center mt-4">
            <a href="/" class="btn btn-danger">Salir</a>
        </div>
    </div>
</div>
</body>
</html>
"""

# -----------------------------
# RUTA PRINCIPAL
# -----------------------------

@app.route("/", methods=["GET", "POST"])
def inicio():
    if request.method == "POST":
        accion = request.form["accion"]
        archivo = request.files.get("archivo")

        if archivo and archivo.filename:
            ruta = os.path.join(UPLOAD_FOLDER, archivo.filename)
            archivo.save(ruta)

            if accion == "firmar":
                firmar_documento(ruta)
                flash("Documento firmado correctamente.")

            elif accion == "verificar":
                resultado = verificar_documento(ruta)
                if resultado:
                    flash("La firma es válida. El documento no ha sido alterado.")
                else:
                    flash("La firma NO es válida. El documento pudo haber sido alterado.")
        else:
            flash("Selecciona un archivo válido.")
            return redirect("/")

    return render_template_string(HTML)


if __name__ == "__main__":
    app.run(debug=True)
