from almacenamiento import cargar_datos, guardar_datos
from clientes_motos import buscar_moto, registrar_cliente_y_moto
from consultas import consultar_estado_por_placa
from validaciones import validar_placa


ESTADOS_ORDEN = ["recibida", "diagnóstico", "reparación", "lista", "entregada"]
MECANICOS = ["Mecánico 1", "Mecánico 2", "Mecánico 3"]


def _elegir_mecanico():
    print("\nMecánicos disponibles:")
    for indice, mecanico in enumerate(MECANICOS, start=1):
        print(f"{indice}. {mecanico}")

    while True:
        opcion = input("Seleccione el mecánico (1-3): ").strip()
        if opcion.isdigit():
            numero = int(opcion)
            if 1 <= numero <= len(MECANICOS):
                return MECANICOS[numero - 1]
        print("Opción no válida. Elija 1, 2 o 3.")


def _elegir_estado():
    print("\nEstados disponibles:")
    for indice, estado in enumerate(ESTADOS_ORDEN, start=1):
        print(f"{indice}. {estado}")

    while True:
        opcion = input(f"Seleccione el nuevo estado (1-{len(ESTADOS_ORDEN)}): ").strip()
        if opcion.isdigit():
            numero = int(opcion)
            if 1 <= numero <= len(ESTADOS_ORDEN):
                return ESTADOS_ORDEN[numero - 1]
        print(f"Opción no válida. Elija un número del 1 al {len(ESTADOS_ORDEN)}.")


def abrir_orden_servicio(datos):
    print("\n--- Abrir orden de servicio ---")
    placa = input("Placa de la moto: ").strip().upper()

    if not validar_placa(placa):
        print("La placa no es válida. Debe tener 3 letras, 2 números y 1 letra, por ejemplo ABC12D.")
        return

    moto = buscar_moto(datos, placa)
    if not moto:
        print("Esa placa no está registrada. Primero registre al cliente y la moto.")
        return

    mecanico = _elegir_mecanico()
    motivo = input("Motivo o falla reportada: ").strip()
    if not motivo:
        motivo = "Sin detalle registrado"

    nueva_orden = {
        "id": len(datos["ordenes"]) + 1,
        "placa": placa,
        "mecanico": mecanico,
        "estado": "recibida",
        "motivo": motivo,
    }
    datos["ordenes"].append(nueva_orden)

    if guardar_datos(datos):
        print(f"Orden #{nueva_orden['id']} creada para la moto {placa} con {mecanico} en estado 'recibida'.")


def actualizar_estado_mecanico(datos):
    print("\n--- Actualizar estado de moto asignada ---")
    mecanico = _elegir_mecanico()
    placa = input("Placa de la moto: ").strip().upper()

    if not validar_placa(placa):
        print("La placa no es válida. Debe tener 3 letras, 2 números y 1 letra, por ejemplo ABC12D.")
        return

    ordenes_moto = [o for o in datos["ordenes"] if o["placa"] == placa]
    if not ordenes_moto:
        print("No hay órdenes registradas para esa placa.")
        return

    orden_actual = ordenes_moto[-1]
    if orden_actual["mecanico"] != mecanico:
        print(f"Solo el mecánico asignado ({orden_actual['mecanico']}) puede cambiar el estado de esta moto.")
        return

    print(f"Estado actual de la moto {placa}: {orden_actual['estado']}")
    nuevo_estado = _elegir_estado()
    orden_actual["estado"] = nuevo_estado

    if guardar_datos(datos):
        print(f"Estado actualizado a '{nuevo_estado}' para la moto {placa}.")


def mostrar_menu():
    print("\n=== MOTORÁPIDO - MENÚ PRINCIPAL (SPRINT 1) ===")
    print("1. Registrar cliente y moto")
    print("2. Abrir orden de servicio y asignar mecánico")
    print("3. Actualizar estado de moto asignada (Mecánico)")
    print("4. Consultar estado de una moto por placa")
    print("5. Salir")


def main():
    datos = cargar_datos()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-5): ").strip()

        if opcion == "1":
            registrar_cliente_y_moto(datos)
        elif opcion == "2":
            abrir_orden_servicio(datos)
        elif opcion == "3":
            actualizar_estado_mecanico(datos)
        elif opcion == "4":
            consultar_estado_por_placa(datos)
        elif opcion == "5":
            guardar_datos(datos)
            print("Información guardada en datos.json. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Por favor ingrese un número del 1 al 5.")


if __name__ == "__main__":
    main()
