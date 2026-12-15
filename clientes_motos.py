from almacenamiento import guardar_datos
from validaciones import validar_placa


def _pedir_texto(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Este dato es obligatorio. Por favor escríbalo.")


def _pedir_numeros(mensaje, nombre):
    while True:
        valor = input(mensaje).strip()
        if valor.isdigit():
            return valor
        print(f"El {nombre} debe tener solo números, sin puntos ni espacios.")


def _pedir_kilometraje():
    while True:
        valor = input("Kilometraje con el que llega la moto: ").strip()
        if valor.isdigit():
            return int(valor)
        print("El kilometraje debe ser un número entero, por ejemplo 15000.")


def buscar_cliente(datos, cedula):
    for cliente in datos["clientes"]:
        if cliente["cedula"] == cedula:
            return cliente
    return None


def buscar_moto(datos, placa):
    placa = placa.strip().upper()
    for moto in datos["motos"]:
        if moto["placa"] == placa:
            return moto
    return None


def registrar_cliente_y_moto(datos):
    print("\n--- Registrar cliente y moto ---")

    while True:
        placa = input("Placa de la moto (ejemplo ABC12D): ").strip().upper()
        if not validar_placa(placa):
            print("La placa no es válida. Debe tener 3 letras, 2 números y 1 letra, por ejemplo ABC12D.")
            continue
        if buscar_moto(datos, placa):
            print("Esa placa ya está registrada. No se puede registrar dos veces.")
            return
        break

    cedula = _pedir_numeros("Cédula del cliente: ", "número de cédula")
    cliente = buscar_cliente(datos, cedula)
    if cliente:
        print(f"El cliente {cliente['nombre']} ya estaba registrado. Se usarán sus datos.")
    else:
        nombre = _pedir_texto("Nombre del cliente: ")
        celular = _pedir_numeros("Celular del cliente: ", "número de celular")
        cliente = {"nombre": nombre, "cedula": cedula, "celular": celular}
        datos["clientes"].append(cliente)

    moto = {
        "placa": placa,
        "marca": _pedir_texto("Marca de la moto: "),
        "modelo": _pedir_texto("Modelo de la moto: "),
        "kilometraje": _pedir_kilometraje(),
        "cedula_cliente": cedula,
    }
    datos["motos"].append(moto)

    if guardar_datos(datos):
        print(f"Listo: la moto {placa} quedó registrada a nombre de {cliente['nombre']}.")