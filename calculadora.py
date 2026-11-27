def ejercicio_1():
    print("\nEjercicio 1:")
    print("Ejemplo: 3072 KB a MB")
    kb = 3072
    mb = kb / 1024
    print(f"3072 KB ÷ 1024 = {mb} MB")

def ejercicio_2():
    print("\nEjercicio 2:")
    print("Ejemplo: 2 GB a MB")
    gb = 2
    mb = gb * 1024
    print(f"2 GB × 1024 = {mb} MB")
def calculadora_conversion():
    print("\nCalculadora de Conversión")
    valor = float(input("Ingrese el valor: "))
    print("1) KB a MB")
    print("2) MB a GB")
    opcion = input("Seleccione opción: ")


    if opcion == "1":
        resultado = valor / 1024
        print(f"{valor} KB = {resultado} MB")
    elif opcion == "2":
        resultado = valor / 1024
        print(f"{valor} MB = {resultado} GB")
    else:
        print("Opción inválida")

def menu():
    while True:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1) Ejercicio 1")
        print("2) Ejercicio 2")
        print("3) Calculadora de conversión")
        print("4) Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            ejercicio_1()
        elif opcion == "2":
            ejercicio_2()
        elif opcion == "3":
            calculadora_conversion()
        elif opcion == "4":
            print("Saliendo del programa...")
            break
        else:
            print("Opción incorrecta")
            

menu()
