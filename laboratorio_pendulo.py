"""
Proyecto Final: Laboratorio virtual del péndulo simple
Asignatura: Elementos Computacionales (Segundo semestre de Física)

Descripción:
Programa interactivo en consola que permite registrar mediciones experimentales
de longitud (L) y periodo (T) de un péndulo simple, calcular la aceleración de
la gravedad (g), realizar análisis estadístico, efectuar una regresión lineal
por mínimos cuadrados (T^2 vs L), detectar valores atípicos (outliers) y
guardar/cargar datos en formato CSV.
"""

import math
import statistics
import csv

# ==============================================================================
# VARIABLES Y CONSTANTES GLOBALES
# ==============================================================================

# Lista global que almacenará las mediciones como tuplas (L, T)
mediciones = []

# Nombre estándar del archivo CSV para persistencia de datos
NOMBRE_ARCHIVO_CSV = "datos_pendulo.csv"


# ==============================================================================
# FUNCIONES AUXILIARES DE VALIDACIÓN Y CÁLCULO FÍSICO
# ==============================================================================

def solicitar_numero_positivo(mensaje):
    """
    Solicita al usuario un número real positivo por consola.
    Valida que la entrada sea numérica, finita y estrictamente mayor que cero.
    Si la entrada es inválida, muestra un mensaje de error y vuelve a pedirla.

    Parámetros:
        mensaje (str): Texto que se mostrará al usuario al pedir el dato.

    Retorna:
        float: Número positivo validado.
    """
    while True:
        entrada = input(mensaje).strip()
        try:
            valor = float(entrada)
            # Verificamos que sea un número real válido (ni NaN ni infinito) y positivo
            if math.isnan(valor) or math.isinf(valor) or valor <= 0:
                print("Error: El valor debe ser un numero estrictamente positivo (> 0). Intente de nuevo.")
            else:
                return valor
        except ValueError:
            print("Error: Entrada no valida. Por favor ingrese un numero real positivo.")


def calcular_gravedad_individual(longitud, periodo):
    """
    Calcula la aceleración de la gravedad (g) para una medición individual
    mediante la fórmula del péndulo simple:
        g = (4 * pi^2 * L) / T^2

    Parámetros:
        longitud (float): Longitud del péndulo en metros (L > 0).
        periodo (float): Periodo de oscilación en segundos (T > 0).

    Retorna:
        float: Valor calculado de g en m/s^2.
    """
    return (4.0 * (math.pi ** 2) * longitud) / (periodo ** 2)


def mostrar_menu():
    """
    Imprime en consola el menú principal con las 8 opciones del laboratorio.
    """
    print("\n===== LABORATORIO VIRTUAL DEL PENDULO =====")
    print("1. Agregar medicion")
    print("2. Mostrar tabla de datos")
    print("3. Calcular g promedio e incertidumbre")
    print("4. Ajuste lineal T^2 vs L")
    print("5. Detectar posibles outliers")
    print("6. Guardar datos en CSV")
    print("7. Cargar datos desde CSV")
    print("8. Salir")


# ==============================================================================
# FUNCIONES DE LAS OPCIONES DEL MENÚ
# ==============================================================================

def agregar_medicion():
    """
    Opción 1: Solicita la longitud L (m) y el periodo T (s) al usuario,
    valida que ambos sean números positivos y almacena el par ordenado
    como una tupla (L, T) en la lista global 'mediciones'.
    """
    print("\n--- Agregar nueva medicion ---")
    longitud = solicitar_numero_positivo("Longitud L (m): ")
    periodo = solicitar_numero_positivo("Periodo T (s): ")

    # Se crea una tupla inmutable (L, T) y se añade a la lista global
    nueva_medicion = (longitud, periodo)
    mediciones.append(nueva_medicion)

    print("Medicion agregada correctamente.")


def mostrar_tabla_datos():
    """
    Opción 2: Muestra una tabla formateada con todas las mediciones registradas:
    número de medición, longitud L, periodo T y valor de g calculado,
    todos formateados a 4 cifras decimales.
    """
    print("\n--- Tabla de datos experimentales ---")
    if not mediciones:
        print("No hay mediciones registradas actualmente.")
        return

    # Encabezado alineado de la tabla
    print(f"{'No.':<6} | {'Longitud L (m)':<16} | {'Periodo T (s)':<15} | {'g calculado (m/s^2)':<20}")
    print("-" * 65)

    for indice, (longitud, periodo) in enumerate(mediciones, start=1):
        g_val = calcular_gravedad_individual(longitud, periodo)
        print(f"{indice:<6} | {longitud:<16.4f} | {periodo:<15.4f} | {g_val:<20.4f}")


def calcular_g_promedio_incertidumbre():
    """
    Opción 3: Calcula y muestra el análisis estadístico de g (requiere n >= 2):
    - Valor de g para cada medición
    - Media aritmética de los valores de g
    - Desviación estándar muestral (sigma)
    - Incertidumbre estándar de la media (sigma / sqrt(n))
    """
    print("\n--- Calculo de g promedio e incertidumbre ---")
    n = len(mediciones)
    if n < 2:
        print("Error: Se requieren al menos 2 mediciones para calcular la desviacion e incertidumbre.")
        return

    # Lista con el valor de g obtenido en cada medición
    valores_g = [calcular_gravedad_individual(L, T) for L, T in mediciones]

    media_g = statistics.mean(valores_g)
    desviacion_estandar = statistics.stdev(valores_g)  # Desviación estándar muestral (n - 1)
    incertidumbre_estandar = desviacion_estandar / math.sqrt(n)

    print(f"Numero de mediciones: {n}")
    print(f"g promedio: {media_g:.4f} m/s^2")
    print(f"Desviacion estandar: {desviacion_estandar:.4f} m/s^2")
    print(f"Incertidumbre estandar: {incertidumbre_estandar:.4f} m/s^2")
    print(f"Resultado: g = {media_g:.4f} +/- {incertidumbre_estandar:.4f} m/s^2")


def ajuste_lineal_t2_vs_l():
    """
    Opción 4: Realiza una regresión lineal por mínimos cuadrados para el modelo:
        T^2 = m * L + b
    donde x = L e y = T^2 (requiere al menos 2 mediciones).
    A partir de la pendiente m, estima la gravedad como:
        g_ajuste = (4 * pi^2) / m
    """
    print("\n--- Ajuste lineal T^2 vs L (Minimos Cuadrados) ---")
    n = len(mediciones)
    if n < 2:
        print("Error: Se requieren al menos 2 mediciones para realizar el ajuste lineal.")
        return

    # Variables independiente (x = L) y dependiente (y = T^2)
    valores_x = [L for L, _ in mediciones]
    valores_y = [T ** 2 for _, T in mediciones]

    media_x = statistics.mean(valores_x)
    media_y = statistics.mean(valores_y)

    # Cálculo de sumatorias centradas para mínimos cuadrados ordinarios:
    # m = sum((x_i - x_prom)*(y_i - y_prom)) / sum((x_i - x_prom)^2)
    numerador = sum((x - media_x) * (y - media_y) for x, y in zip(valores_x, valores_y))
    denominador = sum((x - media_x) ** 2 for x in valores_x)

    # Si todas las longitudes L son iguales, el denominador es cero (recta vertical)
    if math.isclose(denominador, 0.0, abs_tol=1e-12):
        print("Error: Todas las mediciones tienen la misma longitud L; no se puede calcular la pendiente.")
        return

    pendiente_m = numerador / denominador
    intercepto_b = media_y - (pendiente_m * media_x)

    # Formato limpio para el signo del intercepto en la ecuación
    signo_b = "+" if intercepto_b >= 0 else "-"
    print(f"Ecuacion ajustada: T^2 = {pendiente_m:.4f} * L {signo_b} {abs(intercepto_b):.4f}")
    print(f"Pendiente (m): {pendiente_m:.4f} s^2/m")
    print(f"Intercepto (b): {intercepto_b:.4f} s^2")

    # Verificar que la pendiente no sea prácticamente cero ni negativa antes de estimar g
    if math.isclose(pendiente_m, 0.0, abs_tol=1e-9):
        print("Aviso: La pendiente es practicamente cero, por lo que no se puede estimar g.")
    elif pendiente_m < 0:
        print("Aviso: La pendiente obtenida es negativa; fisicamente no es posible estimar g.")
    else:
        g_ajuste = (4.0 * (math.pi ** 2)) / pendiente_m
        print(f"Gravedad estimada (g_ajuste): {g_ajuste:.4f} m/s^2")


def detectar_outliers():
    """
    Opción 5: Detecta posibles mediciones atípicas (outliers) usando la puntuación
    estándar z (requiere al menos 3 mediciones):
        |z| = |(g_i - media) / desviacion| > 2
    """
    print("\n--- Deteccion de posibles outliers ---")
    n = len(mediciones)
    if n < 3:
        print("Error: Se requieren al menos 3 mediciones para detectar outliers.")
        return

    valores_g = [calcular_gravedad_individual(L, T) for L, T in mediciones]
    media_g = statistics.mean(valores_g)
    desviacion_g = statistics.stdev(valores_g)

    # Evitar división por cero si todas las mediciones arrojan exactamente el mismo g
    if math.isclose(desviacion_g, 0.0, abs_tol=1e-12):
        print("No hay outliers: todos los valores de g son identicos (desviacion = 0).")
        return

    outliers_encontrados = []
    for indice, ((longitud, periodo), g_val) in enumerate(zip(mediciones, valores_g), start=1):
        puntaje_z = (g_val - media_g) / desviacion_g
        if abs(puntaje_z) > 2.0:
            outliers_encontrados.append((indice, longitud, periodo, g_val, puntaje_z))

    if not outliers_encontrados:
        print("No se detectaron posibles outliers (ninguna medicion cumple |z| > 2).")
    else:
        print("Posibles mediciones atipicas detectadas (|z| > 2):")
        print(f"{'No.':<6} | {'L (m)':<12} | {'T (s)':<12} | {'g (m/s^2)':<14} | {'Puntaje z':<12}")
        print("-" * 66)
        for indice, longitud, periodo, g_val, puntaje_z in outliers_encontrados:
            print(f"{indice:<6} | {longitud:<12.4f} | {periodo:<12.4f} | {g_val:<14.4f} | {puntaje_z:<12.4f}")


def guardar_datos_csv():
    """
    Opción 6: Guarda las mediciones actuales en el archivo 'datos_pendulo.csv'
    con los encabezados 'L_m' y 'T_s' utilizando la librería estándar csv.
    """
    print("\n--- Guardar datos en CSV ---")
    if not mediciones:
        print("No hay mediciones para guardar en el archivo CSV.")
        return

    try:
        with open(NOMBRE_ARCHIVO_CSV, mode="w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            # Escribir encabezados solicitados
            escritor.writerow(["L_m", "T_s"])
            # Escribir cada tupla (L, T) como una fila
            escritor.writerows(mediciones)

        print(f"Se guardaron {len(mediciones)} mediciones en '{NOMBRE_ARCHIVO_CSV}' correctamente.")
    except OSError as error:
        print(f"Error al intentar guardar el archivo CSV: {error}")


def cargar_datos_csv():
    """
    Opción 7: Lee el archivo 'datos_pendulo.csv' si existe, valida que todos
    los registros contengan números positivos y reemplaza la lista global
    'mediciones' con los datos cargados.
    """
    print("\n--- Cargar datos desde CSV ---")
    try:
        with open(NOMBRE_ARCHIVO_CSV, mode="r", newline="", encoding="utf-8") as archivo:
            lector = csv.reader(archivo)
            encabezado = next(lector, None)

            if encabezado is None:
                print(f"Error: El archivo '{NOMBRE_ARCHIVO_CSV}' esta vacio.")
                return

            nuevas_mediciones = []
            for num_fila, fila in enumerate(lector, start=2):
                # Ignorar líneas completamente en blanco al final del archivo
                if not fila:
                    continue

                if len(fila) != 2:
                    raise ValueError(f"Fila {num_fila} no tiene exactamente 2 columnas.")

                longitud = float(fila[0].strip())
                periodo = float(fila[1].strip())

                if (
                    math.isnan(longitud) or math.isinf(longitud) or longitud <= 0
                    or math.isnan(periodo) or math.isinf(periodo) or periodo <= 0
                ):
                    raise ValueError(f"Fila {num_fila} contiene valores no positivos o invalidos.")

                # Almacenar cada medición válida como una tupla (L, T)
                nuevas_mediciones.append((longitud, periodo))

            if not nuevas_mediciones:
                print(f"Error: El archivo '{NOMBRE_ARCHIVO_CSV}' no contiene mediciones validas.")
                return

            # Reemplazar la lista global de mediciones una vez validado todo el archivo
            mediciones.clear()
            mediciones.extend(nuevas_mediciones)

            print(f"Se cargaron {len(mediciones)} mediciones desde '{NOMBRE_ARCHIVO_CSV}' correctamente.")

    except FileNotFoundError:
        print(f"Error: No se encontro el archivo '{NOMBRE_ARCHIVO_CSV}'.")
    except (ValueError, csv.Error) as error:
        print(f"Error de formato o datos invalidos en '{NOMBRE_ARCHIVO_CSV}': {error}")
    except OSError as error:
        print(f"Error al leer el archivo CSV: {error}")


# ==============================================================================
# BUCLE PRINCIPAL DE EJECUCIÓN
# ==============================================================================

def main():
    """
    Función principal que controla el ciclo while del menú interactivo
    hasta que el usuario seleccione la opción 8 (Salir).
    """
    while True:
        mostrar_menu()
        opcion = input("Elige una opcion: ").strip()

        if opcion == "1":
            agregar_medicion()
        elif opcion == "2":
            mostrar_tabla_datos()
        elif opcion == "3":
            calcular_g_promedio_incertidumbre()
        elif opcion == "4":
            ajuste_lineal_t2_vs_l()
        elif opcion == "5":
            detectar_outliers()
        elif opcion == "6":
            guardar_datos_csv()
        elif opcion == "7":
            cargar_datos_csv()
        elif opcion == "8":
            print("Saliendo del Laboratorio Virtual del Pendulo. ¡Hasta luego!")
            break
        else:
            print("Opcion no valida. Por favor elige un numero entre 1 y 8.")


if __name__ == "__main__":
    main()