class TarjetaCredito:
    #atributo de clase
    banco = "banco estado"
    def __init__ (self,limite_credito, saldo):
        self.limite_credito = limite_credito
        self.saldo = saldo

        TarjetaCredito.Todas_las_tarjetas.append (self)
    @classmethod
    def cambiar_banco (cls, nuevo_banco):
        cls.banco = nuevo_banco

    def todos_los_saldos (cls):
        total = 0
        for tarjeta in cls.Todas_las_tarjetas:
            total += tarjeta.saldo
        return total