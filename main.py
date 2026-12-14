from vehiculo import CocheElectrico, PatineteElectrico
from simulador import Flota


def mostrar_menu() -> None:
    """Muestra las opciones del menú."""
    print("\n" + "=" * 45)
    print(" 🏙 SMART CITY: GESTIÓN DE FLOTA ELÉCTRICA")
    print("=" * 45)
    print("1. Listar estado de la flota")
    print("2. Registrar nuevo vehículo (Coche / Patinete)")
    print("3. Simular jornada urbana (desplazamiento general)")
    print("4. Recargar vehículos con batería crítica")
    print("5. Guardar estado en disco y Salir")


def main() -> None:
    flota = Flota()
    cargados = flota.cargar_de_archivo("flota.json")
    print(f"✅ Sistema iniciado. {cargados} vehículos recuperados de flota.json")

    while True:
        mostrar_menu()
        opcion = input("\nSelecciona una opción (1-5): ").strip()

        if opcion == "1":
            if len(flota._vehiculos) == 0:
                print("No hay vehículos registrados en la flota.")
            else:
                for vehiculo in flota._vehiculos:
                    print(vehiculo.obtener_estado())

        elif opcion == "2":
            tipo = input("¿Coche o patinete? (coche/patinete): ").strip()
            if tipo != "coche" and tipo != "patinete":
                print("Tipo no válido.")
            else:
                matricula = input("Matrícula: ").strip()
                modelo = input("Modelo: ").strip()
                try:
                    capacidad = float(input("Capacidad de la batería (kWh): "))
                    if tipo == "coche":
                        plazas = int(input("Número de plazas: "))
                        vehiculo = CocheElectrico(matricula, modelo, capacidad, plazas)
                    else:
                        velocidad = float(input("Velocidad máxima (km/h): "))
                        vehiculo = PatineteElectrico(matricula, modelo, capacidad, velocidad)
                    flota.agregar_vehiculo(vehiculo)
                    print(f"Vehículo {matricula} registrado.")
                except ValueError as error:
                    print(f"Error: {error}")

        elif opcion == "3":
            try:
                distancia = float(input("Distancia de la jornada (km): "))
                if distancia <= 0:
                    print("La distancia tiene que ser un número positivo.")
                else:
                    resultado = flota.simular_jornada(distancia)
                    print(f"Viajes completados: {resultado['exitosos']} | Viajes fallidos: {resultado['fallidos']}")
            except ValueError:
                print("Error: tienes que escribir un número.")

        elif opcion == "4":
            recargados = flota.recargar_flota_critica()
            print(f"Vehículos recargados: {recargados}")

        elif opcion == "5":
            flota.guardar_en_archivo("flota.json")
            print("💾 Cambios guardados correctamente. ¡Hasta pronto!")
            break

        else:
            print("❌ Opción inválida. Introduce un número del 1 al 5.")


if __name__ == "__main__":
    main()
