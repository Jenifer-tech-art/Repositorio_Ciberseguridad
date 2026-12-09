Prácticas y ejercicios de la materia de Ciberseguridad, desarrollados en Python.

Autora: Jenifer López Hidalgo

Descripción

Este repositorio reúne los programas que realicé para entender cómo funcionan los principales mecanismos de protección de la información: cifrado, funciones hash, firmas digitales y comunicación segura entre un cliente y un servidor.

Temas incluidos
Cifrado clásico: cifrado polialfabético (clave repetida sobre el mensaje).
Cifrado simétrico: uso de una misma clave para cifrar y descifrar.
Cifrado asimétrico: generación de llaves pública y privada y su uso para cifrar.
Funciones hash: comprobación de la integridad de la información.
Firma digital: firma y verificación de archivos.
Comunicación cliente-servidor: servidor y cliente con sockets, y pruebas con TLS.

Ajusta esta lista a lo que realmente contiene tu carpeta.

Requisitos
Python 3.13 o superior
Las librerías que usen tus scripts (por ejemplo cryptography), que se instalan con:
pip install cryptography
Cómo ejecutar

Desde la terminal, dentro de la carpeta del proyecto:

python nombre_del_script.py

Por ejemplo:

python polialfabetico.py
Estructura del proyecto
.
├── polialfabetico.py        # Cifrado polialfabético
├── simetrico.py             # Cifrado simétrico
├── simetricochacha.py       # Cifrado simétrico con ChaCha
├── analisis.py              # Análisis
├── TLS/                     # Servidor y cliente con TLS
└── README.md

Modifica esta estructura según los archivos que tengas en tu repositorio.

Seguridad

Las llaves privadas (private_key*.pem) no se incluyen en el repositorio y están excluidas mediante .gitignore. Nunca subas llaves privadas ni contraseñas a un repositorio.

Propósito

Proyecto con fines educativos. Los programas están hechos para aprender y no deben usarse para proteger información real.
