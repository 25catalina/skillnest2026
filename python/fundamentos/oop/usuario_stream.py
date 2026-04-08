class UsuarioStreaming:
#Agrega un contenido a la lista de reproducción del usuario
    def __init__ (self,nombre, email, sucripcion):
        self.nombre=nombre
        self.email=email
        self.sucripcion=sucripcion
        self.lista_reproduccion = []
        print(f"se a craedo usuario {nombre}")
    def agregar_a_lista (self,titulo):
        self.lista_reproduccion.append (titulo)
        print(f"{titulo} se agrego a la lista de reproduccion")
        return self

#Simula que el usuario reproduce un contenido.
    def ver_contenido (self):
        for elemento in self.lista_reproduccion:
            print(f"Se esta reproduciendo {elemento}")
            return self

#Cambia el tipo de suscripción del usuario.
def cambiar_sucripcion(self, nueva_sucripcion):
    print(f"El usuario {self.nombre} ha cambiado de suscripcion")
    self.sucripcion = nueva_sucripcion
    return self 

#Muestra la información del usuario y su lista de reproducción.

    def mostrar_info_usuario(self, nombre, email):
       print(f"usuario: {self.nombre},email:{self.email}, Suscripcion: {self.sucripcion}" )
       print("lista reproduccion")
       print(self.lista_reproduccion)
u1=UsuarioStreaming("carolina","caro.@gmail.com","gratis")
u2=UsuarioStreaming("Benjamin","benjamin@gmail.com","premium")
u1.agregar_a_lista ("volver al futuro").agregar_a_lista ("silent hill").agregar_a_lista("kingsman")
u1.agregar_a_lista("mmamamia")
u1.mostrar_info_usurio ()



