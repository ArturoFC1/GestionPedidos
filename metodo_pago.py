class Pago():
    def __init__(self, deuda, pago):
        self.__deuda = deuda
        self.__pago = pago
        self.__pagado = False
    
    def pagar(self):
        cambio = 0
        if self.__pago < self.__deuda:
            return f"Error: Pago incompleto total a pagar: ${self.__deuda}"
        elif self.__pago > self.__deuda:
            self.__pagado = True
            cambio = self.__pago - self.__deuda
            return f"Pago exitosos, cambio ${cambio}"
        elif self.__pago == self.__deuda:
            self.__pagado = True
            return "Pago exitoso"
    
    @property
    def estatus_pago(self):
        return self.__pagado