# Version inicial - Laboratorio virtual del pendulo simple
mediciones = []

def agregar_medicion():
    L = float(input("Longitud L (m): "))
    T = float(input("Periodo T (s): "))
    mediciones.append((L, T))
    print("Medicion agregada.")

while True:
    print("\n1. Agregar medicion | 8. Salir")
    op = input("Elige una opcion: ")
    if op == "1":
        agregar_medicion()
    elif op == "8":
        break
