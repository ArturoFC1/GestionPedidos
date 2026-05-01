from metodo_pago import Pago

class PagoTranferencia(Pago):
    from random import randint
    numerotransferencia = randint(1111,9999)
    def __init__(self,deuda, pago):
        super().__init__(deuda, pago)
        self.__numero_transferencia = PagoTranferencia.numerotransferencia
    
    def pagar(self):
        return f"Pago con Transferencia numero: {self.__numero_transferencia}\n" + super().pagar()