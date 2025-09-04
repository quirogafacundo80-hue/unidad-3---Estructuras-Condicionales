frase=input("ingresar una frase o palabra: ")
# el ultimo caracter se obtiene [-1]
ultima_letra= frase[-1]
if ultima_letra.lower() in "aeiou":
    frase= frase +"!"
    print(frase)

