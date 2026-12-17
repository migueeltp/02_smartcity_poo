from collections import deque


class Vehiculo:
    def __init__(self, nombre, capacidad_kwh, carga_actual_kwh):
        self.nombre = nombre
        self.capacidad_kwh = capacidad_kwh
        self.carga_actual_kwh = min(carga_actual_kwh, capacidad_kwh)

    @property
    def porcentaje(self):
        return (self.carga_actual_kwh / self.capacidad_kwh) * 100

    @property
    def esta_lleno(self):
        return self.carga_actual_kwh >= self.capacidad_kwh

    def recibir_energia(self, kwh):
        hueco = self.capacidad_kwh - self.carga_actual_kwh
        energia = min(kwh, hueco)
        self.carga_actual_kwh += energia
        return energia

    def __str__(self):
        return f"{self.nombre} -> {self.porcentaje:.1f}%"


class EstacionCarga:
    def __init__(self, conectores, potencia_kw):
        self.conectores = conectores
        self.potencia_kw = potencia_kw
        self.en_carga = []
        self.esperando = deque()

    def enchufar(self, vehiculo):
        if len(self.en_carga) < self.conectores:
            self.en_carga.append(vehiculo)
            print(f"{vehiculo.nombre} enchufado ({len(self.en_carga)}/{self.conectores} conectores en uso).")
        else:
            self.esperando.append(vehiculo)
            print(f"No hay conectores libres: {vehiculo.nombre} esta en cola.")

    def avanzar_ciclo(self, horas=0.5):
        if not self.en_carga:
            print("La estación está vacía.")
            return

        kw_por_vehiculo = self.potencia_kw / len(self.en_carga)
        kwh_por_vehiculo = kw_por_vehiculo * horas
        terminados = []

        print(f"\nCiclo de {horas}h a {kw_por_vehiculo:.1f}kW en el conector:")
        for vehiculo in self.en_carga:
            vehiculo.recibir_energia(kwh_por_vehiculo)
            print(f" -{vehiculo}")
            if vehiculo.esta_lleno:
                terminados.append(vehiculo)

        for vehiculo in terminados:
            self.en_carga.remove(vehiculo)
            print(f"{vehiculo.nombre} ha terminado de cargar.")
            if self.esperando:
                siguiente = self.esperando.popleft()
                self.en_carga.append(siguiente)
                print(f"{siguiente.nombre} entra a cargar.")


if __name__ == "__main__":
    estacion = EstacionCarga(conectores=2, potencia_kw=50.0)

    coche_a = Vehiculo("Coche A", capacidad_kwh=40.0, carga_actual_kwh=10.0)
    coche_b = Vehiculo("Coche B", capacidad_kwh=60.0, carga_actual_kwh=12.0)
    estacion.enchufar(coche_a)
    estacion.enchufar(coche_b)

    patinete = Vehiculo("Patinete", capacidad_kwh=1.5, carga_actual_kwh=0.3)
    estacion.enchufar(patinete)

    while patinete not in estacion.en_carga:
        estacion.avanzar_ciclo(horas=0.5)

    print("\nPatinete cargando.")