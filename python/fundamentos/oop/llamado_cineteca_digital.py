#Define la clase CinetecaDigital, que debe incluir:
# Aributos:
#nombre
#ubicacion
#catalogo (lista de películas con sus detalles)
#peliculas_prestadas (lista que registra qué usuario tiene cada película)
#Métodos:
#agregar_pelicula(self, id_pelicula, titulo, director, genero, anio) agrega una película al catálogo.
#prestar_pelicula(self, id_pelicula, usuario) registra el préstamo de una película a un usuario.
#devolver_pelicula(self, id_pelicula) marca una película como disponible nuevamente.
#buscar_por_genero(self, genero) muestra las películas de un género específico.
#buscar_por_director(self, director) muestra las películas de un director específico.
#mostrar_catalogo_completo(self) muestra todas las películas en el catálogo con su estado.


class CinetecaDigital:
   def __init__(self, nombre, ubicacion):
       self.nombre = nombre
       self.ubicacion = ubicacion
       # {id_pelicula: {"titulo": titulo, "director": director, "genero": genero, "año": año}}
       self.catalogo = [] 
       # {id_pelicula: nombre_usuario}
       self.peliculas_prestadas = [] 
       self.generol = []

   def agregar_pelicula(self, id_pelicula, titulo, director, genero, año):
       #peliculas prestadas es una lista de diccionarios
#Agrega una nueva película al catálogo de la cineteca."""
       nueva_pelicula = { "id_pelicula" : id_pelicula,
                         "titulo" : titulo, 
                         "director" : director,
                         "genero" : genero, 
                         "año": año, 
                         "Disponibilidad" : True} #con el true demuestra lo disponible                                                                                  
       self.catalogo.append(nueva_pelicula)
       return self#encadenar
   
   def genero_n (self, terror, comedia, fantasia):
    nuevo_genero = { "terror":terror,
                  "comedia":comedia,
                  "fantasia":fantasia,}
    self.generol.append(nuevo_genero)

def prestar_pelicula(self, id_pelicula, usuario):
#Registra el préstamo de una película a un usuario."""
    for pelicula in self.catalogo: #la pelicula es una variable, recorre la lista del catalogo para verificar si esta o no 
        if pelicula["id_pelicula"] == id_pelicula:
           if pelicula.disponibilidad == True:
              #puedo prestar la pelicula
                pelicula.disponibilidad = False
                
                pelicula_prestada = { "id_pelicula": id_pelicula,
                                       "usuario": usuario}
                self.peliculas_prestadas.append (pelicula_prestada)
        else:
             print ("la pelicula no esta disponible")
    print ("el id ingresado no esta en el catalogo") #validacion, buscamos datos        

    def devolver_pelicula(self, id_pelicula): 
       for pelicula in self.catalogo: 
           if pelicula ["id_pelicula"] == id_pelicula:
                pelicula["disponibilidad"] == True
                return self
       for pelicula in self.peliculas_prestadas: 
           if pelicula ["id_pelicula"] == id_pelicula:
            self.peliculas_prestadas.remove(pelicula)
            return self

#Marca una película como disponible tras ser devuelta."""


def buscar_por_genero(self, genero):
       for genero in self.generol:
        if genero["terror"] ==  terror:
               if genero.disponibilidad == True:
                   genero.disponibilidad = False
            
       
#Muestra las películas disponibles de un género específico."""
    
def buscar_por_director(self, director):
       for pelicula in self.catalogo:
           if pelicula ["director"] == director :
               if pelicula.es ==True:
                   pelicula.es =False

#Muestra las películas disponibles de un director específico."""
       pass

def agregar_pelicula (self, id_pelicula, titulo, director, genero, año):
    peliculas_prestadas= [{"pelicula":1,
                        "titulo":"pinocho",
                        "directo":"nose",
                        "genero":"fantasia",
                        "año":1900,
                        "dispomibilidad": True }]
#Muestra el catálogo completo con el estado de cada película."""