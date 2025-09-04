magnitud= float(input("ingresar la magnitud de un terremoto: "))
if magnitud < 3:
    print("muy leve (inperseptible)")
elif magnitud >= 3 and magnitud <4:
    print("leve (ligeramente perseptible)")
elif magnitud >=4 and magnitud< 5:
    print(" Moderado (sentido por personas, pero generalmente no causa daños)")
elif magnitud >= 5 and magnitud <6:
    print("Fuerte (puede causar daños en estructuras débiles)")
elif magnitud >=6 and magnitud<7:
    print("Muy Fuerte (puede causar daños significativos)")
elif magnitud>=7 :
    print("Extremo (puede causar graves daños a gran escala)")
