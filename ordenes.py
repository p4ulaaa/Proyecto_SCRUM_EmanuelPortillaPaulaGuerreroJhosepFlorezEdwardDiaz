
from almacenamiento import guardar_datos
from clientes_motos import buscar_moto
from validaciones import validar_placa



MECANICOS = ["Mecanico 1", "Mecanico 2", "Mecanico 3"]


ESTADOS = ["Recibida", "Diagnóstico", "Reparación", "Lista", "Entregada"]


def abrir_orden(datos):
    print("\n--- Abrir orden de servicio ---")

    placa = input("Ingrese la placa de la moto: ").strip().upper()

    if not validar_placa(placa):
        print("La placa no tiene un formato válido.")
    else:
        moto = buscar_moto(datos, placa)

        if moto is None:
            print(f"No existe una moto registrada con la placa {placa}.")
        else:
            falla = input("Describa la falla de la moto: ").strip()

            while not falla:
                print("La falla es obligatoria.")
                falla = input("Describa la falla de la moto: ").strip()

            print("\nSeleccione un mecánico:")

            for numero, mecanico in enumerate(MECANICOS, start=1):
                print(f"{numero}. {mecanico}")

            while True:
                opcion = input("Seleccione una opción: ").strip()

                if opcion in ("1", "2", "3"):
                    mecanico = MECANICOS[int(opcion) - 1]
                    break

                print("Opción inválida. Seleccione 1, 2 o 3.")

            orden = {
                "placa": placa,
                "falla": falla,
                "mecanico": mecanico,
                "estado": "Recibida"
            }

            datos["ordenes"].append(orden)

            print("\n¡Orden registrada correctamente!")
            print(f"Placa: {placa}")
            print(f"Mecánico: {mecanico}")
            print("Estado: Recibida")

    guardar_datos(datos)


def cambiar_estado(datos):
    print("\n--- Cambiar estado de una orden ---")

    placa = input("Ingrese la placa de la moto: ").strip().upper()

    orden = None

    # Buscar la orden más reciente de esa moto
    for elemento in reversed(datos["ordenes"]):
        if elemento["placa"] == placa:
            orden = elemento
            break

    if orden is None:
        print(f"No se encontró una orden para la placa {placa}.")

    else:
        estado_actual = orden["estado"]
        posicion = ESTADOS.index(estado_actual)

        print(f"\nEstado actual: {estado_actual}")

        if posicion == len(ESTADOS) - 1:
            print("La orden ya fue entregada. No puede avanzar más.")

        else:
            nuevo_estado = ESTADOS[posicion + 1]

            orden["estado"] = nuevo_estado

            print(f"Estado actualizado: {nuevo_estado}")

    guardar_datos(datos)
