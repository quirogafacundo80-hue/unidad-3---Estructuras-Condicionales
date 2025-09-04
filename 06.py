#se usa random para que genere numeros aleatorios
# statistics para calcular los parametors estadisticos
import random
from statistics import mode , median , mean
# se crea una lista de 50 enteros entre 1 y 100 que se eligen al azar
numeros_aleatprios= [random.randint(1,100) for i in range(50)]
# se calculan los datos estadisticos
media= mean(numeros_aleatprios)
mediana= median( numeros_aleatprios)
moda= mode( numeros_aleatprios)
# imprimir los valores
print (" lista generada: ", numeros_aleatprios)
print("media: ", media)
print ("mediana: " , mediana)
print("moda: ", moda)
# comparar los valores segun los sesgos
if media> mediana > moda :
    print("la distribucion tiene SESGO POSITIVO (a la derecha)")
elif media < mediana < moda:
    print(" la distribucion tiene SESGO NEGATIVO(a la izquierda)")
elif media== mediana== moda:
    print("la distribucion NO TIENE SESGO.")
else:
    print("La distribución no cumple exactamente con los criterios de sesgo definidos.")