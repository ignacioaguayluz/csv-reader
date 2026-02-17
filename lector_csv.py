def leer_csv(ruta):
    """
    Lee un archivo CSV y devuelve una lista de diccionarios,
    donde cada diccionario representa una fila del archivo.

    Args:
        ruta (str): Ruta del archivo CSV.

    Returns:
        list: Lista de diccionarios con los datos del CSV.

    Raises:
        ValueError: Si una fila no tiene el mismo número de columnas que el header.
    """

    lista_datos = []

    with open(ruta, encoding="utf-8") as archivo:
        header = archivo.readline().strip().split(",")

        for linea in archivo:
            fila = linea.strip().split(",")

            if len(header) != len(fila):
                raise ValueError(
                    "Fila con número incorrecto de columnas."
                )

            diccionario = {}

            for clave, valor in zip(header, fila):
                diccionario[clave] = valor

            lista_datos.append(diccionario)

    return lista_datos


def main():
    try:
        datos = leer_csv("ventas_ejemplo.csv")
        print(datos[:2])  # mostramos solo las primeras 2 filas
    except ValueError as e:
        print("Error:", e)


if __name__ == "__main__":
    main()
