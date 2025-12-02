from tabulate import tabulate
from importar_datos import main as importar_main
from buscar_universidad import main as buscar_main
from exportar_alumnos import main as exportar_main
from estadisticas import main as estadisticas_main

def mostrar_opciones() -> str:
    """
    Muestra las opciones del menu en formato tabla.

    Post: retorna la tabla de opciones junto con su descripcion.
    """
    opciones = [
        ["a", "Importar Datos"],
        ["b", "Buscar Universidad"],
        ["c", "Exportar Alumnos por Universidad"],
        ["d", "Estadísticas de total de Mujeres Egresadas por universidad"],
        ["z", "Salir"]
    ]

    return tabulate(opciones, headers= ["Opcion", "Descripcion"], tablefmt='fancy_grid', colalign=("center", "left"))

def exportar(lista_filtrada: list[dict]) -> None:
    """
    Crea un archivo csv en donde se guardaran los datos que fueron filtrados en la opcion b.

    Pre:
        - lista_filtrada: recibe una lista de diccionarios con todos los datos de las universidades que han sido filtradas en la busqueda de la opcion 'b'.
    """
    try:
        with open("egresados_universidades.csv", "wt", encoding='utf-8') as arch:
            campos = ["AÑO", "INSTITUCION", "TITULO", "EGRESADOS MUJERES"]
            arch.write(",".join(campos) + "\n")
            for registro in lista_filtrada:
                fila = [registro[campo] for campo in campos]
                arch.write(",".join(fila) + "\n")
    except FileNotFoundError as e:
        print(e)

def menu() -> None:
    """
    Menu principal del programa.
    """
    lista = []
    while True:

        opciones = mostrar_opciones()
        print(opciones)

        op = input("Ingrese una opcion: ").strip().lower()
        if op == "z":
            if lista:
                exportar(lista)
                print("Datos guardados con exito!")
                print("\nSaliendo...")
                break
            print("Aun no hay datos cargados")
            print("\nSaliendo...")
            break
            
        if op == "a":
            importar_main()
        elif op == "b":
            lista = buscar_main()
            input("\nENTER para salir: ")
        elif op == "c":
            exportar_main()
        elif op == "d":
            estadisticas_main()
        else:
            print("Opción incorrecta. Intentelo de nuevo.")

def main() -> None:
    """
    Funcion principal. LLama al menu de opciones.
    """
    menu()

if __name__ == "__main__":
    main()