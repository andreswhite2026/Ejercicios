Age = int(input("Porfavor dime cuantos años tienes: "))

if Age < 12: 
    print("Tu entrada al cine tiene un costo de: 8000$")
elif Age >= 12 and Age <= 59: 
    print("Tu entrada al cine tiene un costo de: 12000$")
elif Age >= 60: 
    print("Tu entrada al cine tiene un costo de: 9000$")