def calculadora():
    print("=== Calculadora Básica ===")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    
    try:
        opcion = int(input("Seleccione una operación (1-4): "))
        num1 = float(input("Ingrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))
        
        if opcion == 1:
            resultado = num1 + num2
            print(f"Resultado: {num1} + {num2} = {resultado}")
        elif opcion == 2:
            resultado = num1 - num2
            print(f"Resultado: {num1} - {num2} = {resultado}")
        elif opcion == 3:
            resultado = num1 * num2
            print(f"Resultado: {num1} * {num2} = {resultado}")
        elif opcion == 4:
            if num2 != 0:
                resultado = num1 / num2
                print(f"Resultado: {num1} / {num2} = {resultado}")
            else:
                print("Error: No se puede dividir entre cero")
        else:
            print("Opción no válida")
            
    except ValueError:
        print("Error: Por favor ingrese números válidos")
# Ejecutar la calculadora
if __name__ == "__main__":
    calculadora()