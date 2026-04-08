# Ranking de puntajes de un torneo de eSports
puntajes = [ [1000, 1500, 2000], [300, 700, 1400] ] 

puntajes[1][0]=600

print(puntajes)




# Lista de creadores de contenido en una plataforma de streaming
streamers = [
   {"nombre": "GameNinjaPro", "seguidores": 250000},
   {"nombre": "PixelWarrior", "seguidores": 180000}
]

streamers[0]["nombre"] = "EliteGamerX" 

print(streamers)



def obtener_valores(clave, lista):
    for index in lista:
        if clave in index:
            print(index.get(clave))

obtener_valores("nombre", streamers)
obtener_valores("seguidores", streamers)


# Eventos en distintas ciudades del mundo
eventos = {
   "Estados Unidos": ["Los Ángeles", "Nueva York", "Las Vegas"],
   "España": ["Madrid", "Barcelona", "Valencia"]
}

eventos ["Estados Unidos"] [2] = "San francisco"
print (eventos)

# Coordenadas de la sede de un torneo internacional
ubicacion = [
   {"latitud": 34.052235, "longitud": -118.243683}
]

ubicacion [0] = 40712776

print (ubicacion)
#En puntajes, cambia el valor 300 por 600 (ajuste en los puntajes de la primera ronda). Resultado esperado: puntajes = [[1000, 1500, 2000], [600, 700, 1400]]
#En streamers, cambia el nombre de ”GameNinjaPro” a ”EliteGamerX”.
#En eventos, cambia la ciudad “Las Vegas” por “San Francisco”.
#En ubicacion, cambia el valo de ”latitud” a 40.712776 (cambiando la sede del torneo a Nueva York).



categorias = {
   "juegos_populares": [
      "Fortnite", 
      "Minecraft", 
      "Valorant", 
      "GTA V",
   ],
   "ciudades_eventos": [
      "Nueva York",
      "Madrid",
      "Tokio",
   ]
}

def mostrar_informacion (diccionario):
    for clave, lista in diccionario.items():
        print (f"{len(lista)} {clave.upper()}")
        for elemento in  lista:
            print(elemento)
            print()
mostrar_informacion(categorias)
