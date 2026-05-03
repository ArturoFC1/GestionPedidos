from pedido import Pedido
from platillo import Platillos

class Carrito():
    id_carrito = 0
    def __init__(self):
        Carrito.id_carrito += 1
        self.__carrito = []
        self.__total_carrito = 0
        self.__idcarrito = Carrito.id_carrito
        
    def agregar_pedido(self, pedido):
        self.__carrito.append(pedido)
         
    def tupla_carrito(self):
        return (self.__idcarrito, self.calcular_total)
        
    def eliminar_pedido(self, posicion):
        posicion -= 1
        if posicion >= 0 and posicion <= len(self.__lista_pedido):
            self.__carrito.pop(posicion)
        
    def lista_pedido(self):
        if len(self.__carrito) > 0:
            print("N° | Subtotal | Cantidad de Productos")
            for carro in self.__carrito:
                print(f"{carro[0]}  |   ${carro[1]}   |    {carro[2]}")
            print(f"Total: ${self.calcular_total}")
    
    def vaciar_carrito(self):
        self.__carrito = []
    
    @property
    def calcular_total(self):
        total = 0
        if len(self.__carrito) > 0:
            for pedido in self.__carrito:
                total += pedido[1]
            self.__total_carrito = total
        return self.__total_carrito