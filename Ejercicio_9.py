Masaje = "En este momento no lo tenemos disponible"
Facial= "Esta disponible ahora mismo"
Manicure = "Este servicio si existe y esta disponible para un rato"

print("BIENVENIDO A EL MEJOR SERVICIO DE SPA")

print("\nMasaje \nFacial \nManicure")

spa = input("Porfavor diganos que servicio quiere de esos 3: ")

if spa == "Masaje": 
    print(Masaje) 
elif spa == "Facial": 
    print(Facial)
elif spa == "Manicure": 
    print(Manicure)
else: 
    print("No tenemos ese servicio")