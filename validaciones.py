LETRAS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
NUMEROS = "0123456789"


def validar_placa(placa):
    placa = placa.strip().upper()

    if len(placa) != 6:
        return False

    for posicion in range(6):
        caracter = placa[posicion]
        if posicion == 3 or posicion == 4:
            if caracter not in NUMEROS:
                return False
        else:
            if caracter not in LETRAS:
                return False

    return True
