def calculadora():
    print("=== Calculadora Básica ===")
    
    while True:
        print("\nOpciones:")
        print("1. Sumar")
        print("2. Restar")
        print("3. Multiplicar")
        print("4. Dividir")
        print("5. Salir")
        
        opcion = input("Elige una opción (1-5): ")
        
        if opcion == "5":
            print("¡Hasta luego!")
            break
        
        if opcion in ["1", "2", "3", "4"]:
            try:
                num1 = float(input("Ingresa el primer número: "))
                num2 = float(input("Ingresa el segundo número: "))
                
                if opcion == "1":
                    resultado = num1 + num2
                    print(f"Resultado: {resultado}")
                
                elif opcion == "2":
                    resultado = num1 - num2
                    print(f"Resultado: {resultado}")
                
                elif opcion == "3":
                    resultado = num1 * num2
                    print(f"Resultado: {resultado}")
                
                elif opcion == "4":
                    if num2 == 0:
                        print("Error: No se puede dividir entre cero.")
                    else:
                        resultado = num1 / num2
                        print(f"Resultado: {resultado}")
            
            except ValueError:
                print("Error: Ingresa valores numéricos válidos.")
        else:
            print("Opción no válida.")
calculadora()