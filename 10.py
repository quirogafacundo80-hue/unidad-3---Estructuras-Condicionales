hemisferio = input("Ingrese el hemisferio en el que se encuentra (N para Norte / S para Sur): ").upper()
mes = int(input("Ingrese el número del mes (1-12): "))
dia = int(input("Ingrese el día del mes (1-31): "))

# Determinar estación según mes y día
if (mes == 12 and dia >= 21) or (mes in [1, 2]) or (mes == 3 and dia <= 20):
    # 21 diciembre - 20 marzo
    if hemisferio == "N":
        estacion = "Invierno"
    else:
        estacion = "Verano"

elif (mes == 3 and dia >= 21) or (mes in [4, 5]) or (mes == 6 and dia <= 20):
    # 21 marzo - 20 junio
    if hemisferio == "N":
        estacion = "Primavera"
    else:
        estacion = "Otoño"

elif (mes == 6 and dia >= 21) or (mes in [7, 8]) or (mes == 9 and dia <= 20):
    # 21 junio - 20 septiembre
    if hemisferio == "N":
        estacion = "Verano"
    else:
        estacion = "Invierno"

else:
    # 21 septiembre - 20 diciembre
    if hemisferio == "N":
        estacion = "Otoño"
    else:
        estacion = "Primavera"

# Mostrar resultado
print(f"Usted se encuentra en {estacion}.")
