Horas_adicionales = 3000
Hora_inicial = 5000
Total = 0

Horas = int(input("Porfavor dime cuantas horas estuvo tu carro en el parqueadero: "))

if Horas <= 1: print("El valor a pagar es de:", Hora_inicial)

elif Horas >= 2:
    Total = (Horas_adicionales * (Horas - 1)) + Hora_inicial
    print("El total a pagar por tus horas es un total de", Total)