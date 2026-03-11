Vainilla = 0
Fresa = 0
Chocolate = 0

for i in range (0,5,1):
    Sabores = print("\n1.vainilla \n2.fresa \n3.chocolate ")
    elegir = input("Elige uno de esos 3 sabores: ")

    if (elegir == "Vainilla"):
        Vainilla += 1
        print("seleccionastes vainilla")
    elif (elegir == "Fresa"):
        Fresa += 1
        print("seleccionastes fresa")
    elif (elegir == "chocolate"):
        Chocolate += 1
        print("seleccionastes chocolate")
print("Cantidad de vainilla", Vainilla ,"Cantidad de Fresa", Fresa ,"Cantidad de chocolate", Chocolate)