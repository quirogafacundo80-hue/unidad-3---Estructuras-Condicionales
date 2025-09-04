contraseña= input("ingresar contraseña: ")
longcontraseña= len(contraseña)
if longcontraseña <7 or longcontraseña >15:
    print("Por favor, ingrese una contraseña de entre 8 y 14 caracteres")
