print("BIENVENIDO A LA HELADERIA")

total_vendido = 0
clientes = 0

cono_cont = 0
vaso_cont = 0
banana_cont = 0

seguir = "si"

while seguir == "si":

    producto = input("Que producto quieres (cono, vaso, banana split): ")
    cantidad = int(input("Cuantos quieres: "))

    if producto == "cono":
        total = 3000 * cantidad
        cono_cont += cantidad

    elif producto == "vaso":
        total = 4000 * cantidad
        vaso_cont += cantidad

    elif producto == "banana split":
        total = 9000 * cantidad
        banana_cont += cantidad

    print("Total a pagar:", total)

    total_vendido += total
    clientes += 1

    seguir = input("Desea registrar otro cliente (si/no): ")

print("Total vendido:", total_vendido)
print("Clientes atendidos:", clientes)

if cono_cont > vaso_cont and cono_cont > banana_cont:
    print("El producto mas pedido fue: cono")

elif vaso_cont > cono_cont and vaso_cont > banana_cont:
    print("El producto mas pedido fue: vaso")

else:
    print("El producto mas pedido fue: banana split")