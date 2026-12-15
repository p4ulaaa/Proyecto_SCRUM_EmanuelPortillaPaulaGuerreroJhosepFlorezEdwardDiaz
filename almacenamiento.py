import json

ARCHIVO = "datos.json"


def _datos_vacios():
    return {"clientes": [], "motos": [], "ordenes": []}


def cargar_datos():
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
    except FileNotFoundError:
        return _datos_vacios()
    except json.JSONDecodeError:
        # El archivo está dañado: se guarda una copia para no perderlo
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()
        with open("datos_danado.json", "w", encoding="utf-8") as copia:
            copia.write(contenido)
        print("El archivo de datos estaba dañado. Se guardó una copia en datos_danado.json.")
        return _datos_vacios()

    for clave in ("clientes", "motos", "ordenes"):
        datos.setdefault(clave, [])
    return datos


def guardar_datos(datos):
    try:
        with open(ARCHIVO, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, ensure_ascii=False, indent=4)
        return True
    except OSError:
        print("No se pudo guardar la información. Revise que el archivo no esté abierto en otro programa.")
        return False