def contar_productos(lista):
    return len(lista)

def promedio_precios(lista):
    if not lista:
        return 0
    total = sum(item["precio"] for item in lista)
    return total / len(lista)

def mas_caro(lista):
    if not lista:
        return None
    caro = max(lista, key=lambda x: x["precio"])
    return caro

def mas_barato(lista):
    if not lista:
        return None
    barato = min(lista, key=lambda x: x["precio"])
    return barato

articulos = []

while True:
    nombre = input("Producto (escriba 'fin' para terminar): ").strip()
    if nombre.lower() == "fin":
        break
    try:
        precio = float(input(f"Precio de {nombre}: "))
        articulos.append({"nombre": nombre, "precio": precio})
    except:
        print("El precio no es válido")

print("\n===== REPORTE =====")
print(f"Cantidad de productos: {contar_productos(articulos)}")
print(f"Precio promedio: {promedio_precios(articulos):.2f}")

caro = mas_caro(articulos)
if caro:
    print(f"Más caro: {caro['nombre']} - ${caro['precio']:.2f}")

barato = mas_barato(articulos)
if barato:
    print(f"Más barato: {barato['nombre']} - ${barato['precio']:.2f}")

print("\nProductos ordenados (de más caro a más barato):")
ordenados = sorted(articulos, key=lambda x: x["precio"], reverse=True)
for item in ordenados:
    print(f"- {item['nombre']} : ${item['precio']:.2f}")
