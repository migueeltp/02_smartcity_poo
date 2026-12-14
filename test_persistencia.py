import os

from vehiculo import CocheElectrico, PatineteElectrico
from simulador import Flota

# Usamos un archivo aparte para no pisar el flota.json real de la demo
RUTA = "flota_test.json"

print("--- Prueba 1: Guardar una flota en disco ---")
f1 = Flota()
c1 = CocheElectrico("1234-BBB", "Sedan-E", 40.0, plazas=5)
p1 = PatineteElectrico("PAT-99", "ProKick", 0.6)
f1.agregar_vehiculo(c1)
f1.agregar_vehiculo(p1)
c1.conducir(20.0)
f1.guardar_en_archivo(RUTA)
print(f"Guardados {len(f1.vehiculos)} vehículos en {RUTA}")

print("\n--- Prueba 2: Recuperar la flota en otra instancia ---")
f2 = Flota()
cargados = f2.cargar_de_archivo(RUTA)
print(f"Vehículos recuperados: {cargados}")
for vehiculo in f2.vehiculos:
    print(vehiculo.obtener_estado())

originales = [v.obtener_estado() for v in f1.vehiculos]
recuperados = [v.obtener_estado() for v in f2.vehiculos]
if originales == recuperados:
    print("✅ ÉXITO: Los datos sobreviven entre ejecuciones.")
else:
    print("❌ FALLO: Los datos recuperados no coinciden.")

if type(f2.vehiculos[0]) is CocheElectrico and type(f2.vehiculos[1]) is PatineteElectrico:
    print("✅ ÉXITO: Cada vehículo se reconstruye con su clase correcta.")
else:
    print("❌ FALLO: Las clases no se han reconstruido bien.")

print("\n--- Prueba 3: Archivo inexistente ---")
f3 = Flota()
resultado = f3.cargar_de_archivo("no_existe.json")
print("✅ ÉXITO: No se rompe y devuelve 0." if resultado == 0 else "❌ FALLO")

print("\n--- Prueba 4: JSON corrupto ---")
with open(RUTA, mode="w", encoding="utf-8") as archivo:
    archivo.write("{esto no es json")
f4 = Flota()
resultado = f4.cargar_de_archivo(RUTA)
print("✅ ÉXITO: No se rompe y devuelve 0." if resultado == 0 else "❌ FALLO")

os.remove(RUTA)  # Limpiamos el archivo temporal
