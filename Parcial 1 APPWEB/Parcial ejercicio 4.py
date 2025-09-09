def cajero():
    try:
        dinero = int(input("Ingresa tu saldo actual: "))
    except:
        print("Caracter invalido, debe ser un numero entero")
        return

    while True:
        print("\n--- Cajero Automático ---")
        print("1. Retirar ")
        print("2. saldo disponible")
        print("0. Salir")

        eleccion = input("Seleccione una opción: ")

        if eleccion == "0":
            print(f"Saliendo... Su saldo final es de {dinero}")
            break

        elif eleccion == "1":
            try:
                retiro = int(input("Digite la cantidad a retirar: "))
                if retiro < 0:
                    print("No se aceptan valores negativos.")
                elif retiro > dinero:
                    print("Fondos insuficientes.")
                else:
                    dinero -= retiro
                    print(f"Ha retirado {retiro}. Saldo actual: {dinero}")
            except:
                print("Debe ingresar un número válido.")

        elif eleccion == "2":
            print(f"Su saldo disponible es: {dinero}")

        else:
            print("Opción incorrecta, intente nuevamente.")

cajero()