from clientes_motos import buscar_cliente, buscar_moto
from validaciones import validar_placa


def consultar_estado_por_placa(datos):
    print("\n--- Consultar estado por placa ---")
    placa = input("Placa de la moto: ").strip().upper()

    if not validar_placa(placa):
        print("La placa no es válida. Debe tener 3 letras, 2 números y 1 letra, por ejemplo ABC12D.")
        return

    moto = buscar_moto(datos, placa)
    if not moto:
        print("Esa placa no está registrada en el taller.")
        return

    cliente = buscar_cliente(datos, moto["cedula_cliente"])
    ordenes = [o for o in datos["ordenes"] if o["placa"] == placa]

    print(f"\nMoto: {moto['marca']} {moto['modelo']} ({placa})")
    print(f"Cliente: {cliente['nombre'] if cliente else 'Sin datos'}")

    if not ordenes:
        print("Esta moto no tiene órdenes de servicio abiertas.")
        return

    orden = ordenes[-1] 
    print(f"Estado: {orden['estado']}")
    print(f"Mecánico asignado: {orden['mecanico']}")