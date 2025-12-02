from typing import Tuple
def obtener_universidades() -> Tuple[list[str], int]:
    """
    Lee un archivo y obtiene los insitutos donde solo cominecen con la palabra 'universidad'.

    Post:
        universidades: una lista de diccionarios con todos los datos de los institutos filtrados.
        cantidad: entero que devuelve la cantidad de universidades que fueron cargadas o filtradas.
    """
    universidades = []
    cantidad = 0
    try:
        with open ("mujeres_programadoras_270320218.csv", "rt", encoding= "utf-8-sig") as archivo:
            encabezado = archivo.readline().strip().split(",")
            linea = archivo.readline()

            while linea:
                partes = linea.strip().split(",")

                datos = dict(zip(encabezado, partes))

                instituto = partes[1].strip().lower().split()
                if instituto[0] == "universidad":
                    universidades.append(datos)
                    cantidad += 1
                linea = archivo.readline()

        return universidades, cantidad

    except FileNotFoundError as e:
        print(e)
        return [], 0

def main() -> None:
    """
    Funcion principal del programa.
    """
    unis, cant = obtener_universidades()
    if unis:
        print("Archivo cargado con éxito!")
        print(f"Se cargaron {cant} Universidades\n")
        print("Universidades cargadas:")

        for uni in unis:
            print("-" * 40)
            for clave, valor in uni.items():
                print(f"{clave}: {valor}")
    else:
        print("No se cargaron universidades.")
    
    input("\nENTER para salir: ")

if __name__ == "__main__":
    main()