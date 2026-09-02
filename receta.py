# Importamos la función que devolverá una instancia de una conexión
from mysqlconnection import connectToMySQL

# Creamos la clase basada en la tabla
class recetas:
   def __init__( self , data ):
       self.id = data['id']
       self.nombre = data['nombre']
       self.categoria = data['categoria']
       self.instruccione = data['instruccione']
       self.fecha = data['fecha']
       self.created_at = data['created_at']
       self.updated_at = data['updated_at']

   # Creamos un método de clase para consultar nuestra base de datos
   @classmethod
   def get_all(cls):
       query = "SELECT * FROM recetas;"

       # Llamamos a función connectToMySQL con el esquema al que te diriges
       resultados = connectToMySQL('practica1').query_db(query)

       # Creamos una lista vacía para agregar nuestras instancias de la tabla
       recetas = []

       # Iteramos sobre los resultados de la base de datos y crear instancias de receta con cls
       for  receta in resultados: # receta es un elemento
           recetas.append( cls(receta) )
       return recetas 

   @classmethod #metodos que se va encargar de crear nuevos registros
   def save(cls, datos):
    query = "INSERT INTO recetas (nombre, categoria, instruccione, fecha, created_at, updated_at) VALUES (%(nombre)s, %(categoria)s, %(instruccione)s, %(fecha)s, NOW(), NOW());"
    return connectToMySQL('practica1').query_db(query, datos)