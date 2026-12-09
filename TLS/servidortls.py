import socket
import ssl

host = '192.168.31.10'
puerto = 5000

contexto = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)

# SOLO PARA PRUEBAS
contexto.check_hostname = False
contexto.verify_mode = ssl.CERT_NONE

try:
    with socket.create_connection((host, puerto)) as conexion:

        with contexto.wrap_socket(
            conexion,
            server_hostname=host
        ) as cliente:

            print("Conexión realizada con servidor TLS")

            mensaje = "Conexion segura!"
            cliente.sendall(mensaje.encode('utf-8'))

            print("Mensaje enviado al servidor TLS")

except Exception as e:
    print("Error al conectar con el servidor TLS:", e)