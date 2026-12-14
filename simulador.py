import json

from vehiculo import Vehiculo, CocheElectrico, PatineteElectrico


class Flota:
    """Gestiona una colección de vehículos de cualquier tipo (polimorfismo)."""

    def __init__(self):
        self._vehiculos: list = []

    @property
    def vehiculos(self) -> list:
        """Devuelve una copia de la lista para que nadie la modifique desde fuera."""
        return list(self._vehiculos)

    def agregar_vehiculo(self, vehiculo: Vehiculo) -> None:
        """Añade un vehículo. Lanza ValueError si la matrícula ya existe."""
        for v in self._vehiculos:
            if v.matricula == vehiculo.matricula:
                raise ValueError(f"Ya existe un vehículo con matrícula {vehiculo.matricula}")

        self._vehiculos.append(vehiculo)

    def simular_jornada(self, distancia_km: float) -> dict:
        """Hace conducir a todos los vehículos y cuenta éxitos y fallos."""
        total_ok = 0
        total_fallos = 0

        for vehiculo in self._vehiculos:
            # Polimorfismo: cada objeto usa SU consumo sin necesidad de if/elif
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
        """Recarga los vehículos con batería <= umbral. Devuelve cuántos se recargaron."""
        total_recargados = 0
        for vehiculo in self._vehiculos:
            if vehiculo.nivel_bateria <= umbral_bateria:
                vehiculo.recargar(kwh_carga)
                total_recargados += 1

        return total_recargados

    # ---------- Persistencia JSON ----------

    def guardar_en_archivo(self, ruta: str = "flota.json") -> None:
        """Guarda toda la flota en un archivo JSON."""
        lista_datos = [vehiculo.a_diccionario() for vehiculo in self._vehiculos]
        with open(ruta, mode="w", encoding="utf-8") as archivo:
            json.dump(lista_datos, archivo, indent=4, ensure_ascii=False)

    def cargar_de_archivo(self, ruta: str = "flota.json") -> int:
        """Reconstruye la flota desde un JSON. Devuelve cuántos vehículos se cargaron."""
        try:
            with open(ruta, mode="r", encoding="utf-8") as archivo:
                lista_datos = json.load(archivo)
        except FileNotFoundError:
            print(f"ℹ️ No existe {ruta}: se empieza con una flota vacía.")
            return 0
        except json.JSONDecodeError:
            print(f"⚠️ {ruta} está dañado (JSON no válido): se empieza con una flota vacía.")
            return 0

        # Construimos en una lista nueva: si algo falla, la flota actual no se pierde
        nuevos: list = []
        try:
            for datos in lista_datos:
                vehiculo = self._crear_desde_diccionario(datos)
                nuevos.append(vehiculo)
        except (KeyError, TypeError, ValueError) as error:
            print(f"⚠️ Datos incorrectos en {ruta} ({error}): se empieza con una flota vacía.")
            return 0

        self._vehiculos = []
        for vehiculo in nuevos:
            self.agregar_vehiculo(vehiculo)  # Reutiliza el control de duplicados
        return len(self._vehiculos)

    @staticmethod
    def _crear_desde_diccionario(datos: dict) -> Vehiculo:
        """Crea el objeto de la clase correcta según la clave "tipo"."""
        tipo = datos.get("tipo")
        if tipo == "coche":
            vehiculo = CocheElectrico(datos["matricula"], datos["modelo"],
                                      datos["capacidad_kwh"], datos["plazas"])
        elif tipo == "patinete":
            vehiculo = PatineteElectrico(datos["matricula"], datos["modelo"],
                                         datos["capacidad_kwh"], datos["velocidad_maxima_kmh"])
        else:
            vehiculo = Vehiculo(datos["matricula"], datos["modelo"], datos["capacidad_kwh"])

        # Pasamos por los setters: si el JSON trae valores imposibles, saltará ValueError
        vehiculo.nivel_bateria = datos["nivel_bateria"]
        vehiculo.kilometros_totales = datos["kilometros_totales"]
        return vehiculo
