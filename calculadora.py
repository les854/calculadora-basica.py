def leer_numero(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Ingresa un número válido.")

def calculadora():
    while True:
        print("\n=== CALCULADORA BÁSICA ===")
        print("1) Suma")
        print("2) Resta")
        print("3) Multiplicación")
        print("4) División")
        print("5) Salir")
        op = input("Opción: ").strip()

        if op == "5":
            print(" Hasta luego")
            break

        if op in {"1", "2", "3", "4"}:
            print(" Esta operación aún no está implementada en esta rama.")
        else:
            print(" Opción no válida")

if __name__ == "__main__":
    calculadora()
