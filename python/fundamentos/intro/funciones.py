def nombreFuntion (Parametro1, Parametro2):
#acciones que se van A ejecutar cuando invoque la fuicion
    print (Parametro1)
    print (Parametro2)

nombreFuntion ("alejandro", "miriam") #el valor asignando se llama argumento 

def sumarTresNumeros (num1, nun2, num3):
    total= num1 + nun2 + num3
    return total
print (sumarTresNumeros(3,7,10))

superTotal = sumarTresNumeros (3,7,10) + 5
print (superTotal)