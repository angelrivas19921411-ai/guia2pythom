def ahorro_futuro(ahorro_mensual, meses, interes):
    total = 0

    for i in range(meses):
        total = (total + ahorro_mensual) * (1 + interes)

    return total


ahorro = float(input("Ahorro mensual: "))
meses = int(input("Cantidad de meses: "))
interes = float(input("Interés mensual (ejemplo 0.02): "))

resultado = ahorro_futuro(ahorro, meses, interes)

print("Monto acumulado: $", round(resultado, 2))