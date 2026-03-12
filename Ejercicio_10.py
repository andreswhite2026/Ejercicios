clases_asistidas = 0

asistencias = int(input("Porfavor dime cuantas clases has asistido en un mes: "))

if asistencias < 5 and asistencias >= 0: 
    print("llevas un promedio de asistencias bajas")
elif asistencias >= 5 and asistencias <= 8: 
    print("llevas un promedio de asistencias medias")
elif asistencias >= 9 and asistencias <=31: 
    print("llevas un promedio de asistencias alta")
else: 
    print("Eso no es posible calcular debido a la cantidad de dias de mes")