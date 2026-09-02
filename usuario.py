from mysqlconnection import connectToMySQL
from receta import recetas

# Creamos la clase basada en la tabla
class usuarios:
   def __init__( self , data ):
       self.id = data['id']
       self.nombre = data['nombre']
       self.email = data['email']
       self.apellido = data['apellido']
       self.contrasenia = data['contrasenia']
       self.created_at = data['created_at']
       self.updated_at = data['updated_at']

   # Creamos un método de clase para consultar nuestra base de datos
   @classmethod
   def get_all(cls):
       query = "SELECT * FROM usuarios;"

       # Llamamos a función connectToMySQL con el esquema al que te diriges
       resultados = connectToMySQL('practica1').query_db(query)

       # Creamos una lista vacía para agregar nuestras instancias de la tabla
       usuarios = []

       # Iteramos sobre los resultados de la base de datos y crear instancias de receta con cls
       for  usuario in resultados: # usuario es un elemento
           usuarios.append( cls(usuario) )
       return usuarios 

   @classmethod #metodos que se va encargar de crear nuevos registros
   def save(cls, datos):
    query = "INSERT INTO usuarios (nombre, email, apellido, contrasenia, created_at, updated_at) VALUES (%(nombre)s, %(email)s, %(apellido)s, %(contrasenia)s, NOW(), NOW());"
    return connectToMySQL('practica1').query_db(query, datos)