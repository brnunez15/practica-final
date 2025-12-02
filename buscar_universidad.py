from typing import List

def buscar(termino: str) -> List[dict]:
    """
    Busca una coincidencia entre la palabra que ingreso el usuario y las universidades cargadas. 
    Si existe alguna coincidencia, guarda todos los datos (diccionarios) de las universidades que coincidieron en una lista.

    Pre:
        termino: un string ingresado por el usuario que representa una referencia del nombre del instituto a comparar.
    
    Post:
        universidades_datos: es una lista de diccionarios, donde se guardan los datos de los institutos que fueron encontrados.
    """
    universidades_datos = []
    try:
        with open("mujeres_programadoras_270320218.csv", "rt", encoding= "utf-8-sig") as archivo:
            encabezado = archivo.readline().strip().split(",")
            linea = archivo.readline()

            while linea:
                partes = linea.strip().lower().split(",")

                datos = dict(zip(encabezado, partes))

                instituto = partes[1].split()
                for palabra in instituto:
                    if termino.lower().strip() in palabra:
                        universidades_datos.append(datos)
                        break
                linea = archivo.readline()
        return universidades_datos

    except FileNotFoundError as e:
        print(e)

def main() -> None:
    """
    La funcion principal del programa.
    """
    universidad = input("Ingrese una palabra que coincida con la universidad que desea: ")
    institutos_filtrados = buscar(universidad)

    if institutos_filtrados:
        print("| AÑO | INSTITUCION | TITULO | EGRESADOS MUJERES |")
        for instituto in institutos_filtrados:
            print(f"{instituto['AÑO']} | {instituto['INSTITUCION']} | {instituto['TITULO']} | {instituto['EGRESADOS MUJERES']} |")
    else:
        print("No se encontraron coincidencias.")
    
    return institutos_filtrados

if __name__ == "__main__":
    main()