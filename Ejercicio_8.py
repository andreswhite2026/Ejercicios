print("BIENVENIDO")

contador = 0

for precio in range (6):
    precio = int(input("Porfavor ingresa el valor del producto: "))

    if precio >= 100000:
        contador += 1
    
Result = print("Este es el total de veces que ingesastes un producto con un valor por encima de 100000", contador)