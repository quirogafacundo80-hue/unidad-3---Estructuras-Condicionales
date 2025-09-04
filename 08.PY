nombre= input("ingresasr nombre: ")
print("elija una opcion")
print ("1 convertir el nombre en MAYUSCULAS")
print("2 convertir nombre en minuscula")
print("3 convertir nombre con la primera letra en mayuscula")

opcion= input ("opcion: ")

if opcion=="1":
    print(nombre.upper())
elif opcion== "2":
    print (nombre.lower())
elif opcion=="3":
    print ( nombre.title())
