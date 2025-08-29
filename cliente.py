import os
import socket
import json

HOST = "127.0.0.1"
PORT = 12345

def mostrar_menu():
    print("\n--- MENÚ DE CLIENTE ---")
    print("1. Registrar nuevo satélite")
    print("2. Registrar nueva misión")
    print("3. Registrar nuevo dato recolectado")
    print("4. Consultar satélites")
    print("5. Consultar misiones")
    print("6. Consultar datos")
    print("7. Salir")

def registrar_satelite():
    return {
        "accion": "registrar_satelite",
        "nombre": input("Nombre del satélite: "),
        "tipo": input("Tipo de satélite (terrestre/espacial): "),
        "sensores": input("Sensores a bordo (separados por coma): ").split(","),
        "fecha_lanzamiento": input("Fecha de lanzamiento (YYYY-MM-DD): "),
        "orbita": input("Órbita: "),
        "estado": input("Estado (activo/inactivo/en mantenimiento): ")
    }

def registrar_mision():
    return {
        "accion": "registrar_mision",
        "satelite": input("Nombre del satélite asignado: "),
        "objetivo": input("Objetivo de la misión: "),
        "zona": input("Zona de observación: "),
        "duracion": input("Duración estimada: "),
        "estado": input("Estado de la misión (pendiente/en curso/finalizada): ")
    }

def registrar_dato():
    return {
        "accion": "registrar_dato",
        "satelite": input("Nombre del satélite: "),
        "tipo": input("Tipo de dato (imagen/lectura/medición): "),
        "contenido": input("Contenido del dato: ")
    }

def consultar(tipo):
    return {
        "accion": f"consultar_{tipo}",
        "filtro": input(f"Ingrese filtro para {tipo} (o deje vacío): ")
    }

def enviar_solicitud(data):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:
        cliente.connect((HOST, PORT))
        cliente.send(json.dumps(data).encode())
        respuesta = cliente.recv(4096).decode()
        print("\n Respuesta del servidor:")
        print(json.loads(respuesta))

while True:
    mostrar_menu()
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        enviar_solicitud(registrar_satelite())
    elif opcion == "2":
        enviar_solicitud(registrar_mision())
    elif opcion == "3":
        enviar_solicitud(registrar_dato())
    elif opcion == "4":
        enviar_solicitud(consultar("satelites"))
    elif opcion == "5":
        enviar_solicitud(consultar("misiones"))
    elif opcion == "6":
        enviar_solicitud(consultar("datos"))
    elif opcion == "7":
        print("Cerrando cliente...")
        break
    else:
        print("Opción inválida. Intente nuevamente.")

os.system("pause")
