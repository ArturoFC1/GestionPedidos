from pedido import Pedido
from platillo import Platillos

class Carrito():
    def __init__(self):
        self.__carrito = []
        self.__total_carrito = 0
        
    def agregar_pedido(self, pedido):
        self.__carrito.append(pedido)
        
    def eliminar_pedido(self, posicion):
        posicion -= 1
        if posicion >= 0 and posicion <= len(self.__lista_pedido):
            self.__carrito.pop(posicion)
        
    def lista_pedido(self):
        if len(self.__carrito) > 0:
            for carro in self.__carrito:
                print(carro)
    
    def calcular_total(self):
        total = 0
        if len(self.__carrito) > 0:
            for pedido in self.__carrito:
                total += pedido[1]
            return total
        else:
            print("Error: No hay productos en el carrito")
    

platillo = Platillos()
ped = Pedido()
carr = Carrito()
ped.agregar_platillo(platillo.obtener_platillo(2))
ped.agregar_platillo(platillo.obtener_platillo(8))
ped.cerrar_pedido()
ped.lista_pedido()
ped.calcular_total

pod = Pedido()
carr = Carrito()
pod.agregar_platillo(platillo.obtener_platillo(1))
pod.agregar_platillo(platillo.obtener_platillo(9))
pod.cerrar_pedido()
pod.lista_pedido()
pod.calcular_total


carr.agregar_pedido(ped.resumen_pedido())
carr.agregar_pedido(pod.resumen_pedido())
carr.lista_pedido()
print(carr.calcular_total())