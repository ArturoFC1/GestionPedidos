from metodo_pago import Pago

class PagoEfectivo(Pago):
    def __init__(self,deuda, pago):
        super().__init__(deuda, pago)
    
    def pagar(self):
        return "Pago en Efectivo\n" + super().pagar()