class Pago():
    def __init__(self, deuda, pago):
        self.__deuda = deuda
        self.__pago = pago
    
    def pagar(self):
        cambio = 0
        if self.__pago < self.__deuda:
            return f"Error: Pago incompleto total a pagar: ${self.__deuda}"
        elif self.__pago > self.__deuda:
            cambio = self.__pago - self.__deuda
            return f"Pago exitosos, cambio ${cambio}"
        elif self.__pago == self.__deuda:
            return "Pago exitoso"