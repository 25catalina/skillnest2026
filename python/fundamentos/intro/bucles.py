#argumento fin
for i in range (4) :
    print(i)



#argumento inicio y fin
for i in  range(2, 8):
    print(i)



#argumento inicio, fin y paso
for i in range(2,10,3):
    print(i)


#
for i in range(10):
    print(i)
    print("hola")
print("bye")


#

for repeticion in range(2, 6):
    print(repeticion)


#
print("___________________________________________________")
print("incremento")
for i in range(0,15,3):
    print(i)

print("___________________________________________________")
print("descremento")
for i in range(20,0,-5):
    print(i)

#cadenas

print("___________________________________________________")
print("String")
for letra in "python":
    print(letra)

#
for letra in "python":
    if letra == "i":
        print("python se escribe con y")
    else: 
        print("muy bien")

#LISTA

lista = ["lapiz","papel","plumones"]
print("le (lista):")
print(len(lista))
for indice in range (len (lista)):
    print (indice, lista [indice])
#
for elemento in lista:
    print(elemento)


#listas  

print("___________________________________")
print("diccionarios")

estudiantes={"nombre": "carolina", "edad":31, "color favorito":"naranjo"}

print (estudiantes.keys())

#listas  

print("___________________________________")
print("diccionarios")

estudiantes={"nombre": "carolina", "edad":31, "color favorito":"naranjo"}

print (estudiantes.values())

#listas  

print("___________________________________")
print("diccionarios")

estudiantes={"nombre": "carolina", "edad":31, "color favorito":"naranjo"}

print (estudiantes.items())