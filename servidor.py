import socket
import json
from datetime import datetime

HOST = "127.0.0.1"
PORT = 12345


class Satelite:
    def __init__(self, nombre, tipo, sensores, fecha_lanzamiento, orbita, estado):
        self.nombre = nombre
        self.tipo = tipo
        self.sensores = sensores
        self.fecha_lanzamiento = fecha_lanzamiento
        self.orbita = orbita
        self.estado = estado

    def to_dict(self):
        return self.__dict__


class Mision:
    def __init__(self, satelite, objetivo, zona, duracion, estado):
        self.satelite = satelite
        self.objetivo = objetivo
        self.zona = zona
        self.duracion = duracion
        self.estado = estado

    def to_dict(self):
        return self.__dict__


class Dato:
    def __init__(self, satelite, tipo, contenido):
        self.satelite = satelite
        self.tipo = tipo
        self.contenido = contenido
        self.timestamp = datetime.now().isoformat()

    def to_dict(self):
        return self.__dict__


class GestorSatelites:
    def __init__(self):
        self.satelites = []
        self.misiones = []
        self.datos = []

    
    def validar_fecha(self, fecha):
        try:
            datetime.strptime(fecha, "%Y-%m-%d")
            return True
        except ValueError:
            return False

    def validar_estado_satelite(self, estado):
        return estado.lower() in ["activo", "inactivo", "en mantenimiento"]

    def validar_estado_mision(self, estado):
        return estado.lower() in ["pendiente", "en curso", "finalizada"]

    
    def registrar_satelite(self, datos):
        if not self.validar_fecha(datos["fecha_lanzamiento"]):
            return {"status": "error", "mensaje": "Formato de fecha inválido (YYYY-MM-DD)"}
        if not self.validar_estado_satelite(datos["estado"]):
            return {"status": "error", "mensaje": "Estado de satélite no válido"}
        sat = Satelite(
            datos["nombre"],
            datos["tipo"],
            datos["sensores"],
            datos["fecha_lanzamiento"],
            datos["orbita"],
            datos["estado"]
        )
        self.satelites.append(sat)
        return {"status": "ok", "mensaje": "Satélite registrado correctamente."}

    def registrar_mision(self, datos):
        if not self.validar_estado_mision(datos["estado"]):
            return {"status": "error", "mensaje": "Estado de misión no válido"}
        mis = Mision(
            datos["satelite"],
            datos["objetivo"],
            datos["zona"],
            datos["duracion"],
            datos["estado"]
        )
        self.misiones.append(mis)
        return {"status": "ok", "mensaje": "Misión registrada correctamente."}

    def registrar_dato(self, datos):
        dat = Dato(
            datos["satelite"],
            datos["tipo"],
            datos["contenido"]
        )
        self.datos.append(dat)
        return {"status": "ok", "mensaje": "Dato recolectado registrado correctamente."}

    
    def consultar_satelites(self, filtro):
        filtro = filtro.lower()
        resultado = [
            s.to_dict() for s in self.satelites
            if filtro in s.tipo.lower() or filtro in s.estado.lower() or filtro in s.nombre.lower()
        ]
        return {"status": "ok", "resultado": resultado}

    def consultar_misiones(self, filtro):
        filtro = filtro.lower()
        resultado = [
            m.to_dict() for m in self.misiones
            if filtro in m.estado.lower() or filtro in m.objetivo.lower() or filtro in m.satelite.lower()
        ]
        return {"status": "ok", "resultado": resultado}

    def consultar_datos(self, filtro):
        filtro = filtro.lower()
        resultado = [
            d.to_dict() for d in self.datos
            if filtro in d.tipo.lower() or filtro in d.satelite.lower()
        ]
        return {"status": "ok", "resultado": resultado}


gestor = GestorSatelites()

def procesar_solicitud(data):
    accion = data.get("accion")

    if accion == "registrar_satelite":
        return gestor.registrar_satelite(data)
    elif accion == "registrar_mision":
        return gestor.registrar_mision(data)
    elif accion == "registrar_dato":
        return gestor.registrar_dato(data)
    elif accion == "consultar_satelites":
        return gestor.consultar_satelites(data.get("filtro", ""))
    elif accion == "consultar_misiones":
        return gestor.consultar_misiones(data.get("filtro", ""))
    elif accion == "consultar_datos":
        return gestor.consultar_datos(data.get("filtro", ""))
    else:
        return {"status": "error", "mensaje": "Acción no reconocida."}

def iniciar_servidor():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
        servidor.bind((HOST, PORT))
        servidor.listen()
        print(f"Servidor escuchando en {HOST}:{PORT}...")

        while True:
            conn, addr = servidor.accept()
            with conn:
                print(f"Conexión establecida con {addr}")
                datos = conn.recv(4096).decode()
                if not datos:
                    continue
                try:
                    solicitud = json.loads(datos)
                    respuesta = procesar_solicitud(solicitud)
                except Exception as e:
                    respuesta = {"status": "error", "mensaje": f"Error procesando solicitud: {str(e)}"}

                conn.send(json.dumps(respuesta).encode())

iniciar_servidor()
