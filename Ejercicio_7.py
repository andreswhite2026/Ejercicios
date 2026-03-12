Llegada = int(input("Porfavor dime a que hora llegastes del dia de 0 a 23: "))

if Llegada >= 6 and Llegada <= 11:
    print("Estas de turno de mañana")
elif Llegada >= 12 and Llegada <= 17:
    print("Estas de turno de tarde")
elif Llegada >= 18 and Llegada <= 22:
    print("Estas de turno de noche")
elif Llegada >= 24: 
    print("Esto esta fuera de la hora del reloj no es calculable")
elif Llegada <= 0: 
    print("Esto esta fuera de la hora del reloj no es calculable")
else:
    print("Estas fuera del horario")
