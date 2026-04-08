#guadar y convertir lista

import json

alumnos = [{"nombre":"martina","promedio":6.5},
           {"nombre":"jose","promedio":5.8}]


with open("./fundamentos/intro/alumnos.json","w") as archivo:
    json.dump(alumnos, archivo)
alumnos_nuevos = json.load(archivo)
print("Nuevos_alumnos")
print(alumnos_nuevos)

