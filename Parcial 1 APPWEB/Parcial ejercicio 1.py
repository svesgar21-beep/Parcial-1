while True:
    dato = input("ingresa un numero entero positivo (N): ").strip()
    if dato.isdigit() and int(dato) > 0:
        N = int(dato)
        break
    print("Numero no valido, solo enteros positivos")

    print("\n===Tablas===\n")
Tablas_Mas_Largas = []
mayor_largo = -1
for numero in range(1, N+1):
    encabezado = f"-tabla del {numero}-"
    print(encabezado)
    
    largo = len(encabezado)+1

    for factor in range(1, 11):
        linea = f"{numero} x {factor} = {numero*factor}"
        print(linea)
        largo += len(linea)
    print()

    if largo > mayor_largo:
        mayor_largo = largo
        Tablas_Mas_Largas=[numero]
    elif largo == mayor_largo:
        Tablas_Mas_Largas.append(numero)
if len(Tablas_Mas_Largas) == 1:
    print(f"La tabla mas larga fue la del {Tablas_Mas_Largas[0]}(≈ {mayor_largo}caracteres)")
else:
    juntas = ", ".join(map(str, Tablas_Mas_Largas))
    print(f"hubo empate, las tablas mas largas son: {juntas}(≈ {mayor_largo}caracteres)")


    
