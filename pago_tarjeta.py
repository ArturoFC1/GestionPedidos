from metodo_pago import Pago

class PagoTarjeta(Pago):
    from random import randint
    numerotarjeta = randint(1111111111111111,9999999999999999)
    def __init__(self,deuda, pago):
        super().__init__(deuda, pago)
        self.__numero_tarjeta = PagoTarjeta.numerotarjeta
    
    def pagar(self):
        return f"Pago con Tarjeta numero: {self.__numero_tarjeta}\n" + super().pagar()