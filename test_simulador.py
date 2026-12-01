from vehiculo import CocheElectrico, PatineteElectrico
from simulador import Flota

mi_flota = Flota()
mi_flota.agregar_vehiculo(CocheElectrico("1111-AAA", "Coche-1", 40.0, plazas=4))
mi_flota.agregar_vehiculo(CocheElectrico("2222-BBB", "Coche-2", 50.0, plazas=5))
mi_flota.agregar_vehiculo(PatineteElectrico("PAT-01", "Patin-A", 0.5))
mi_flota.agregar_vehiculo(PatineteElectrico("PAT-02", "Patin-B", 0.6))

print("--- SIMULACIÓN DE JORNADA: VIAJE DE 20 KM ---")
resultado = mi_flota.simular_jornada(20.0)
print(f"Resultados: {resultado['exitosos']} viajes con éxito | {resultado['fallidos']} fallos")

print("--- RECARGA DE VEHÍCULOS CRÍTICOS (<= 25% batería) ---")
recargados = mi_flota.recargar_flota_critica(umbral_bateria=25.0, kwh_carga=10.0)
print(f"Vehículos recargados: {recargados}")

print("--- PRUEBA DEFENSIVA: MATRÍCULA DUPLICADA ---")
try:
    mi_flota.agregar_vehiculo(PatineteElectrico("PAT-01", "Patin-Clon", 0.5))
    print("❌ FALLO: Permitió registrar matrícula repetida.")
except ValueError as err:
    print(f"✅ ÉXITO: Duplicado bloqueado -> {err}")