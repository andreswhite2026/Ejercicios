
Cafe = 4000
Te = 3500
Jugo = 5000
Total = 0

n = int(input("Porfavor dinos cuantos pedidos vas a hacer: "))

for i in range (0,n,1): 
        Bebidas = input("Porfavor dime que quieres pedir, Tenemos \nCafe=4000$ \nTe=3500$ \nJugo=5000$ ")
        
        if Bebidas == "Cafe":
                Total += 4000
        elif Bebidas == "Te":
                Total += 3500
        elif Bebidas == "Jugo":
                Total += 5000
print("El total a pagar es:", Total)