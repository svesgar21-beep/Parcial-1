def analizar_numeros(*args, **kwargs):
    resultados = []

    for num in args:
        analisis = {"numero": num}

        if num > 0:
            analisis["signo"] = "positivo"
        elif num < 0:
            analisis["signo"] = "negativo"
        else:
            analisis["signo"] = "cero"

        if kwargs.get("paridad", False):
            analisis["paridad"] = "par" if num % 2 == 0 else "impar"

        if kwargs.get("cuadrado", False):
            analisis["cuadrado"] = num ** 2

        resultados.append(analisis)

    return resultados

print("=== Análisis 1 ===")
print(analizar_numeros(3, -2, 0, paridad=True))

print("\n=== Análisis 2 ===")
print(analizar_numeros(5, 3, 15, cuadrado=True, paridad=True))