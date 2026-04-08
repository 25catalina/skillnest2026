#class Usuario:  #singular
    #def __init__(self, nombre, email, edad, activo):
       # self.nombre = nombre
       # self.email = email
        #self.edad = edad
       # self.activo = activo
 
#u1 = Usuario("miau", "miau@gmail.com", 80, (True))
#u2 = Usuario("pan", "gmail.com")


class Poleron:
    def __init__ (self, color, material, modelo):
        self.color = color
        self.material = material
        self.modelo = modelo
        self.uso = False
        print(f"se ha creado un poleron {self.color} de {self.material} de tipo {self.modelo}")
    def usar(self):
        self.uso = True
        print(f"el poleron {self.color} esta siendo usado")
    def teñir (self, nuevo_color):
        print(f"el poleron {self.color} se tiño de {nuevo_color}")
        self.color = nuevo_color

Poleron1 = Poleron("azul","algodon","gato")
Poleron2 = Poleron("crimson", "poliester","gorro")

print(Poleron1.material)

Poleron2 .teñir ("peru")


