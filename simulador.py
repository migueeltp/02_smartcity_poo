import json

from vehiculo import Vehiculo, CocheElectrico, PatineteElectrico


class Flota:
    """Gestiona la lista de vehículos de la ciudad."""

    def __init__(self):
        self._vehiculos: list = []

    def agregar_vehiculo(self, vehiculo: Vehiculo) -> None:
        """Añade un vehículo si su matrícula no está repetida."""
        for v in self._vehiculos:
            if v.matricula == vehiculo.matricula:
                raise ValueError(f"Ya existe un vehículo con matrícula {vehiculo.matricula}")

        self._vehiculos.append(vehiculo)

    def simular_jornada(self, distancia_km: float) -> dict:
        """Todos los vehículos intentan recorrer la misma distancia."""
        total_ok = 0
        total_fallos = 0

        for vehiculo in self._vehiculos:
            if vehiculo.conducir(distancia_km):
                total_ok += 1
            else:
                total_fallos += 1

        return {
            "exitosos": total_ok,
            "fallidos": total_fallos
        }

    def recargar_flota_critica(self, umbral_bateria: float = 20.0,
                               kwh_carga: float = 15.0) -> int:
        """Recarga los vehículos con poca batería y devuelve cuántos se han recargado."""
        total_recargados = 0
        for vehiculo in self._vehiculos:
            if vehiculo.nivel_bateria <= umbral_bateria:
                vehiculo.recargar(kwh_carga)
                total_recargados += 1

        return total_recargados

    def guardar_en_archivo(self, ruta: str = "flota.json") -> None:
        """Guarda todos los vehículos en un archivo JSON."""
        lista_datos = []
        for vehiculo in self._vehiculos:
            lista_datos.append(vehiculo.a_diccionario())

        with open(ruta, mode="w", encoding="utf-8") as archivo:
            json.dump(lista_datos, archivo, indent=4)

    def cargar_de_archivo(self, ruta: str = "flota.json") -> int:
        """Carga los vehículos desde un archivo JSON y devuelve cuántos ha cargado."""
        try:
            with open(ruta, mode="r", encoding="utf-8") as archivo:
                lista_datos = json.load(archivo)
        except FileNotFoundError:
            print(f"No existe el archivo {ruta}. Se empieza con la flota vacía.")
            return 0
        except json.JSONDecodeError:
            print(f"El archivo {ruta} está dañado. Se empieza con la flota vacía.")
            return 0

        self._vehiculos = []
        for datos in lista_datos:
            if datos["tipo"] == "coche":
                vehiculo = CocheElectrico(datos["matricula"], datos["modelo"],
                                          datos["capacidad_kwh"], datos["plazas"])
            else:
                vehiculo = PatineteElectrico(datos["matricula"], datos["modelo"],
                                             datos["capacidad_kwh"], datos["velocidad_maxima_kmh"])
            # Recuperamos la batería y los km que tenía al guardarse
            vehiculo.nivel_bateria = datos["nivel_bateria"]
            vehiculo.kilometros_totales = datos["kilometros_totales"]
            self.agregar_vehiculo(vehiculo)

        return len(self._vehiculos)
