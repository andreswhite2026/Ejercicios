# Precios de las bebidas
Cafe = 4000
Te = 3500
Jugo = 5000

# Mostrar menú
print("Bienvenido a la cafetería")
print("1. Cafe - 4000$")
print("2. Te - 3500$")
print("3. Jugo - 5000$")

# Pedir al usuario que elija una bebida
opcion = int(input("Elige la bebida que deseas (1, 2 o 3): "))

# Pedir cuántas unidades
unidades = int(input("¿Cuántas unidades quieres?: "))

# Calcular total según la opción
if opcion == 1:
    total = Cafe * unidades
elif opcion == 2:
    total = Te * unidades
elif opcion == 3:
    total = Jugo * unidades
else:
    total = 0
    print("Opción no válida")

# Mostrar total
print("El total a pagar es:", total)