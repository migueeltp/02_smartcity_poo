from vehiculo import CocheElectrico, PatineteElectrico
from simulador import Flota

RUTA_DATOS = "flota.json"


def mostrar_menu() -> None:
    """Imprime las opciones disponibles."""
    print("\n" + "=" * 45)
    print(" 🏙 SMART CITY: GESTIÓN DE FLOTA ELÉCTRICA")
    print("=" * 45)
    print("1. Listar estado de la flota")
    print("2. Registrar nuevo vehículo (Coche / Patinete)")
    print("3. Simular jornada urbana (desplazamiento general)")
    print("4. Recargar vehículos con batería crítica")
    print("5. Guardar estado en disco y Salir")


def listar_flota(flota: Flota) -> None:
    """Opción 1: muestra la ficha de cada vehículo."""
    if not flota.vehiculos:
        print("No hay vehículos registrados en la flota.")
        return
    for vehiculo in flota.vehiculos:
        print(vehiculo.obtener_estado())


def registrar_vehiculo(flota: Flota) -> None:
    """Opción 2: pide los datos y crea un coche o un patinete."""
    tipo = input("Tipo de vehículo (coche/patinete): ").strip().lower()
    if tipo not in ("coche", "patinete"):
        print("❌ Tipo no válido. Escribe 'coche' o 'patinete'.")
        return

    matricula = input("Matrícula: ").strip().upper()
    modelo = input("Modelo: ").strip()
    if not matricula or not modelo:
        print("❌ La matrícula y el modelo no pueden estar vacíos.")
        return

    # 1) Leer números: ValueError aquí significa que el usuario no escribió un número
    try:
        capacidad = float(input("Capacidad de la batería (kWh): "))
        if tipo == "coche":
            extra = int(input("Número de plazas: "))
        else:
            extra = float(input("Velocidad máxima (km/h): "))
    except ValueError:
        print("❌ Debes introducir un número válido.")
        return

    # 2) Crear y registrar: ValueError aquí viene de las validaciones de las clases
    try:
        if tipo == "coche":
            vehiculo = CocheElectrico(matricula, modelo, capacidad, extra)
        else:
            vehiculo = PatineteElectrico(matricula, modelo, capacidad, extra)
        flota.agregar_vehiculo(vehiculo)
    except ValueError as error:
        print(f"❌ No se pudo registrar: {error}")
        return

    print(f"✅ Vehículo {matricula} registrado correctamente.")


def simular_jornada(flota: Flota) -> None:
    """Opción 3: todos los vehículos recorren la misma distancia."""
    try:
        distancia = float(input("Distancia de la jornada (km): "))
    except ValueError:
        print("❌ Debes introducir un número.")
        return
    if distancia <= 0:
        print("❌ La distancia debe ser un número positivo.")
        return

    resultado = flota.simular_jornada(distancia)
    print(f"🚗 Viajes completados: {resultado['exitosos']} | "
          f"Fallidos por batería: {resultado['fallidos']}")


def recargar_criticos(flota: Flota) -> None:
    """Opción 4: recarga los vehículos con batería baja."""
    recargados = flota.recargar_flota_critica()
    print(f"🔌 Vehículos recargados: {recargados}")


def main() -> None:
    flota = Flota()
    cargados = flota.cargar_de_archivo(RUTA_DATOS)
    print(f"✅ Sistema iniciado. {cargados} vehículos recuperados de {RUTA_DATOS}")

    while True:
        mostrar_menu()
        opcion = input("\nSelecciona una opción (1-5): ").strip()

        if opcion == "1":
            listar_flota(flota)
        elif opcion == "2":
            registrar_vehiculo(flota)
        elif opcion == "3":
            simular_jornada(flota)
        elif opcion == "4":
            recargar_criticos(flota)
        elif opcion == "5":
            flota.guardar_en_archivo(RUTA_DATOS)
            print("💾 Cambios guardados correctamente. ¡Hasta pronto!")
            break
        else:
            print("❌ Opción inválida. Introduce un número del 1 al 5.")


if __name__ == "__main__":
    main()
