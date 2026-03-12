print("BIENVENIDO A LA CAFETERÍA")

cafe = 4000
capuchino = 7000
pastel = 6000

total_dia = 0

seguir = "si"

while seguir == "si":
    pedido = input("\n¿Qué desea pedir? (cafe, capuchino, pastel): ").lower()
    cantidad = int(input("¿Cuántos quiere?: "))

    if pedido == "cafe":
        total_cliente = cafe * cantidad
    elif pedido == "capuchino":
        total_cliente = capuchino * cantidad
    elif pedido == "pastel":
        total_cliente = pastel * cantidad
    else:
        print("Producto no válido")
        continue  

    if total_cliente > 20000:
        total_cliente = total_cliente * 0.9  

    print("Total a pagar por este cliente:", int(total_cliente))
    total_dia += total_cliente  

    seguir = input("¿Desea registrar otro cliente? (si/no): ").lower()

print("\nTotal acumulado del día:", int(total_dia))