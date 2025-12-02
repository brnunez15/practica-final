import json
from importar_datos import obtener_universidades
from typing import Tuple

def filtrar_universidad(uni_ingresada: str) -> Tuple[list[dict], str]:
    """
    Filtra las universidades que coincida con la universidad que ingreso el usuario.
    Las universidades que coincidan se guardan todos los datos (diccionarios), en una lista.
    Tambien guarda la institucion que fue filtrada y coincidida.

    Pre:
        -uni_ingresada: string de la universidad que ingreso el usuario.

    Post:
        - filtrado: lista de diccionarios con los datos de la universidad filtrada. Retorna lista vacia si no coincidio.
        - institucion_filtrada: string con el nombre de la institucion que fue filtrada.
    """
    datos_universidades = obtener_universidades()
    filtrado = []
    institucion_filtrada = ""
    for uni in datos_universidades[0]:
        institucion = uni['INSTITUCION'].lower()
        if uni_ingresada.strip().lower() in institucion:
            filtrado.append(uni)
            institucion_filtrada = institucion
    return filtrado, institucion_filtrada

def exportar(universidad: list[dict], nombre: str) -> None:
    """
    Toma los datos de las universidades que fueron filtradas y los guarda en un archivo json.
    El nombre del archivo corresponde a la institucion que fue filtrada.
    Si no existe el archivo lo crea.

    Pre:
        - universidad: es una lista de diccionarios con todos los datos de determinada universidad.
        - nombre: es el nombre de la institucion que fue filtrada para luego usarla como nombre del archivo.
    """
    nombre = nombre.strip().replace(" ", "_") + ".json"
    try:
        with open(nombre, "wt", encoding="utf-8") as archivo:
            json.dump(universidad, archivo, ensure_ascii=False, indent=4)
    except FileNotFoundError as e:
        print(e)

def main() -> None:
    """
    Es la funcion principal del programa.
    """
    universidades, cant = obtener_universidades()

    if not universidades:
        print("Aun no hay datos cargados.")

    print(f"\n--UNIVERSIDADES DISPONIBLES ({cant})--\n")
    for uni in universidades:
        print("-" * 40)
        print(f"Institucion: {uni['INSTITUCION']}")

    while True:
        universidad = input("\nIngrese la universidad que desee: ")
        datos, institucion = filtrar_universidad(universidad)
        if datos:
            exportar(datos, institucion)
            print("Archivo creado con exito!")
            break
        print(f"'{universidad}' no coincide con las universidades cargadas. Intente de nuevo.")

    input("\nENTER para salir: ")

if __name__ == "__main__":
    main()