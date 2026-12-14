from vehiculo import CocheElectrico, PatineteElectrico
from simulador import Flota

print("--- FASE 1: CREAR, CONDUCIR Y GUARDAR EN DISCO ---")
f1 = Flota()
c1 = CocheElectrico("1234-BBB", "Sedan-E", 40.0, plazas=5)
p1 = PatineteElectrico("PAT-99", "ProKick", 0.6)
f1.agregar_vehiculo(c1)
f1.agregar_vehiculo(p1)
c1.conducir(20.0)
f1.guardar_en_archivo("flota.json")
print(c1.obtener_estado())
print(p1.obtener_estado())

print("\n--- FASE 2: RECUPERAR EN UNA NUEVA INSTANCIA LIMPIA ---")
f2 = Flota()
restaurados = f2.cargar_de_archivo("flota.json")
print(f"Vehículos restaurados: {restaurados}")
for vehiculo in f2._vehiculos:
    print(vehiculo.obtener_estado())
