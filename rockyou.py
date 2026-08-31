import time

ruta_archivo = "rockyou.txt"
password_buscada = "   000"
encontrada = False
linea_encontrada = 0

try:
    inicio = time.time()

    with open(ruta_archivo, "r", encoding="latin-1") as archivo:
        # enumerate(..., start=1) cuenta las líneas empezando desde el número 1
        for numero_linea, linea in enumerate(archivo, start=1):
            password = linea.rstrip('\n')

            if password == password_buscada:
                encontrada = True
                linea_encontrada = numero_linea
                break

    fin = time.time()
    tiempo_total = fin - inicio

    if encontrada:
        print(f"¡Contraseña '{password_buscada}' encontrada en la línea {linea_encontrada}!")
    else:
        print(f"No se encontró la contraseña '{password_buscada}'.")

    print(f"El programa tardó {tiempo_total:.4f} segundos.")

except FileNotFoundError:
    print("El archivo rockyou.txt no se encuentra en la ruta especificada.")