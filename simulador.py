from vehiculo import Vehiculo


class Flota:

    def __init__(self):
        self._vehiculos: list = []

    def agregar_vehiculo(self, vehiculo: Vehiculo) -> None:
        for v in self._vehiculos:
            if v.matricula == vehiculo.matricula:
                raise ValueError(f"Ya existe un vehículo con matrícula {vehiculo.matricula}")

        self._vehiculos.append(vehiculo)

    def simular_jornada(self, distancia_km: float) -> dict:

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
        total_recargados = 0
        for vehiculo in self._vehiculos:
            if vehiculo.nivel_bateria <= umbral_bateria:
                vehiculo.recargar(kwh_carga)
                total_recargados += 1

        return total_recargados