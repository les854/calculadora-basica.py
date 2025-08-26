# calculadora.py
print("=== Calculadora ===")
print("1) Suma")
print("2) Resta")
print("3) Multiplicación")
print("4) División")

# Pedimos la opción al usuario
opcion = input("Elige una opción (1/2/3/4): ")

try:
    # Pedimos los números y los convertimos a float
    num1 = float(input("Ingresa el primer número: "))
    num2 = float(input("Ingresa el segundo número: "))

    # Operaciones según la opción elegida
    if opcion == "1":
        print(f"Resultado: {num1 + num2}")
    elif opcion == "2":
        print(f"Resultado: {num1 - num2}")
    elif opcion == "3":
        print(f"Resultado: {num1 * num2}")
    elif opcion == "4":
        if num2 != 0:
            print(f"Resultado: {num1 / num2}")
        else:
            print("Error: No se puede dividir entre cero")
    else:
        print("Opción no válida")

except ValueError:
    print("Error: Debes ingresar solo números")

