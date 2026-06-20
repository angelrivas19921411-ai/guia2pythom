def precio_final(precio, cantidad):
    total = precio * cantidad

    if cantidad >= 10:
        total = total * 0.90
    elif cantidad >= 5:
        total = total * 0.95

    return total


precio = float(input("Precio unitario: "))
cantidad = int(input("Cantidad: "))

print("Total a pagar: $", round(precio_final(precio, cantidad), 2))