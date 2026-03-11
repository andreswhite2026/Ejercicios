Age = int(input("Porfavor ingresa tu edad y te recomiendo una clase segun tu edad: "))

if Age < 13: 
    print("No puedes ingresar")
elif Age >= 13 and Age <= 17: 
    print("Puedes ingresar a la clase juvenil")
elif Age >= 18 and Age <= 59: 
    print("Puedes ingresar a la clase general")
elif Age >= 60: 
    print("Puedes ingresar a clase senior")