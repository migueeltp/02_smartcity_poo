class Vehiculo:
    """Molde que representa un vehículo eléctrico en el simulador municipal."""

    # Atributo de CLASE: lo comparten todos los objetos de la clase.
    # Las subclases pueden redefinirlo para cambiar el consumo sin tocar conducir().
    CONSUMO_KWH_KM: float = 0.15

    def __init__(self, matricula: str, modelo: str, capacidad_kwh: float):
        if capacidad_kwh <= 0:
            raise ValueError("La capacidad de la batería debe ser mayor que 0 kWh.")
        # Guardamos los datos recibidos dentro del propio objeto usando self
        self.matricula: str = matricula
        self.modelo: str = modelo
        self.capacidad_kwh: float = capacidad_kwh
        self._nivel_bateria: float = 100.0  # Comienza con la carga completa (%)
        self._kilometros_totales: float = 0.0

    # ---------- Encapsulamiento: getters y setters ----------

    @property
    def nivel_bateria(self) -> float:
        """Getter: Devuelve el porcentaje de batería actual."""
        return self._nivel_bateria

    @nivel_bateria.setter
    def nivel_bateria(self, nuevo_nivel: float) -> None:
        """Setter: Valida que el nivel se encuentre siempre en el rango [0.0, 100.0]."""
        if nuevo_nivel < 0.0 or nuevo_nivel > 100.0:
            raise ValueError(f"Nivel de batería inválido: {nuevo_nivel}%. Debe estar entre 0 y 100.")
        self._nivel_bateria = nuevo_nivel

    @property
    def kilometros_totales(self) -> float:
        """Getter: Devuelve los kilómetros acumulados en el odómetro."""
        return self._kilometros_totales

    @kilometros_totales.setter
    def kilometros_totales(self, nuevos_km: float) -> None:
        """Setter: El odómetro nunca puede retroceder."""
        if nuevos_km < self._kilometros_totales:
            raise ValueError("Los kilómetros no pueden disminuir (fraude de odómetro).")
        self._kilometros_totales = nuevos_km

    # ---------- Comportamiento ----------

    def conducir(self, distancia_km: float) -> bool:
        """Simula un trayecto. Consume CONSUMO_KWH_KM kWh por cada km recorrido."""
        if distancia_km < 0:
            return False

        # self.CONSUMO_KWH_KM se busca primero en la clase del objeto:
        # un PatineteElectrico encuentra 0.02 y un CocheElectrico hereda 0.15.
        energia_necesaria = distancia_km * self.CONSUMO_KWH_KM
        porcentaje_consumido = (energia_necesaria / self.capacidad_kwh) * 100.0

        # Comprobamos si la batería actual cubre el consumo
        if self.nivel_bateria >= porcentaje_consumido:
            self.nivel_bateria -= porcentaje_consumido
            self.kilometros_totales += distancia_km
            return True  # Trayecto realizado
        return False  # Batería insuficiente: no se mueve

    def recargar(self, energia_kwh: float) -> float:
        """Recarga la batería sin pasar del 100 %. Devuelve el nivel final (%)."""
        if energia_kwh < 0:
            raise ValueError("La energía de recarga no puede ser negativa.")

        porcentaje_recarga = (energia_kwh / self.capacidad_kwh) * 100.0
        # min() actúa de freno: nunca se pasa de 100.0
        self.nivel_bateria = min(self.nivel_bateria + porcentaje_recarga, 100.0)
        return self.nivel_bateria

    def obtener_estado(self) -> str:
        """Devuelve una ficha legible con la telemetría del vehículo."""
        return (f"[{self.matricula}] {self.modelo} | Batería: {self.nivel_bateria:.1f}% "
                f"| Total: {self.kilometros_totales} km")

    def a_diccionario(self) -> dict:
        """Convierte el objeto en un diccionario serializable a JSON."""
        return {
            "matricula": self.matricula,
            "modelo": self.modelo,
            "capacidad_kwh": self.capacidad_kwh,
            "nivel_bateria": self.nivel_bateria,
            "kilometros_totales": self.kilometros_totales
        }


class CocheElectrico(Vehiculo):
    """Subclase que representa un automóvil eléctrico de pasajeros."""

    # No redefine CONSUMO_KWH_KM: hereda los 0.15 kWh/km de Vehiculo.

    def __init__(self, matricula: str, modelo: str, capacidad_kwh: float, plazas: int = 5):
        # 1. Delegamos en la superclase para inicializar los atributos comunes
        super().__init__(matricula, modelo, capacidad_kwh)
        # 2. Inicializamos el atributo exclusivo de esta subclase
        self.plazas: int = plazas

    def obtener_estado(self) -> str:
        """Sobrescribe obtener_estado() añadiendo las plazas del vehículo."""
        estado_base = super().obtener_estado()
        return f"{estado_base} | Plazas: {self.plazas}"

    def a_diccionario(self) -> dict:
        """Amplía el diccionario de Vehiculo con el tipo y las plazas."""
        datos = super().a_diccionario()
        datos["tipo"] = "coche"
        datos["plazas"] = self.plazas
        return datos


class PatineteElectrico(Vehiculo):
    """Subclase que representa un patinete eléctrico urbano."""

    CONSUMO_KWH_KM: float = 0.02  # Sobrescribe el consumo de Vehiculo

    VELOCIDAD_MAXIMA_LEGAL: float = 25.0

    def __init__(self, matricula: str, modelo: str, capacidad_kwh: float,
                 velocidad_maxima_kmh: float = 25.0):
        # Validamos ANTES de construir: si no es legal, el objeto no llega a existir
        if velocidad_maxima_kmh > self.VELOCIDAD_MAXIMA_LEGAL:
            raise ValueError("La velocidad máxima legal en ciudad es 25 km/h.")
        # 1. Delegamos en la superclase para inicializar los atributos comunes
        super().__init__(matricula, modelo, capacidad_kwh)
        # 2. Inicializamos el atributo exclusivo de esta subclase
        self.velocidad_maxima_kmh: float = velocidad_maxima_kmh

    def obtener_estado(self) -> str:
        """Sobrescribe obtener_estado() añadiendo la velocidad máxima."""
        estado_base = super().obtener_estado()
        return f"{estado_base} | Vel. Máx: {self.velocidad_maxima_kmh} km/h"

    def a_diccionario(self) -> dict:
        """Amplía el diccionario de Vehiculo con el tipo y la velocidad máxima."""
        datos = super().a_diccionario()
        datos["tipo"] = "patinete"
        datos["velocidad_maxima_kmh"] = self.velocidad_maxima_kmh
        return datos
