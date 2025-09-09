def calcular_impuesto(valor, impuesto=19):
    return valor + (valor * impuesto / 100)

while True:
    print("\n--- Cálculo de impuestos ---")
    print("Ingrese 0 para salir.")
    
    try:
        cantidad = int(input("cuantos productos va a ingresar: "))
    except ValueError:
        print("Ingrese un valor valido")
        continue

    if cantidad == 0:
        print("Adios.")
        break
    
    productos = []
    i = 0
    while i < cantidad:
        try:
            precio = float(input(f"Ingrese el precio del producto {i+1}: "))
            productos.append(precio)
            i += 1
        except ValueError:
            print("ingrese un valor valido")

    total = 0
    j = 0
    while j < len(productos):
        precio_con_impuesto = calcular_impuesto(productos[j])
        print(f"Producto {j+1}: Precio = {productos[j]} | Con impuesto = {precio_con_impuesto}")
        total += precio_con_impuesto
        j += 1

    print(f"\nTotal con impuestos incluidos: {total}")


