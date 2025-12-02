from tabulate import tabulate
from typing import List

def mostrar_egresadas() -> List[tuple[list[str], list[int]]]:
    """
    Lee un archivo csv donde estan todos los datos cargados.
    Guarda en una lista, tuplas de los nombres de las universidades y la cantidad de egresadas que hay en cada una de ellas.

    Post:
        datos: retorna una lista de tuplas:
        universidad: nombres de las universidades.
        cant_egresadas: enteros de la cantidad de egresadas que hay en la universidad.
    """
    datos = []
    try:
        with open("mujeres_programadoras_270320218.csv", "rt", encoding="utf-8-sig") as archivo:
            archivo.readline()

            linea = archivo.readline()

            while linea:
                partes = linea.strip().lower().split(",")

                try:
                    cant_egresadas = int(partes[3])
                except ValueError:
                    print("No se pudo castear a entero.")
                universidad = partes[1]

                datos.append((universidad, cant_egresadas))
                linea = archivo.readline()
        return datos
                
    except FileNotFoundError as e:
        print(e)
        return []

def main() -> None:
    """
    Funcion principal del programa.
    Muestra en una tabla de forma descendente las universidades junto con su cantidad de mujeres egresadas.
    """
    datos = mostrar_egresadas()

    datos_ordenados = sorted(datos, key=lambda x: x[1], reverse= True)

    print(tabulate(datos_ordenados, headers= ["Universidad", "Egresadas"], tablefmt= 'fancy_gryd', colalign= ("center", "left")))

    input("\nENTER para salir: ")

if __name__ == "__main__":
    main()