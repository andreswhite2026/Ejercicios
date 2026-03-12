print("BIENVENIDO AL CINE")

capacidad = int(input("Ingrese la capacidad total de la sala: "))

ninos = 0
adultos = 0
adultos_mayores = 0

for i in range(capacidad):
    print("\nPersona", i+1)
    edad = int(input("Ingrese la edad de la persona: "))

    if edad < 18:
        ninos += 1
        categoria = "niño"
    elif edad < 60:
        adultos += 1
        categoria = "adulto"
    else:
        adultos_mayores += 1
        categoria = "adulto mayor"

    print("Clasificación:", categoria)

total_ingresadas = ninos + adultos + adultos_mayores
print("\nTotal de personas ingresadas:", total_ingresadas)
print("Niños:", ninos)
print("Adultos:", adultos)
print("Adultos mayores:", adultos_mayores)

if total_ingresadas == capacidad:
    print("La sala se llenó")
else:
    print("La sala NO se llenó")