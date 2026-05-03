from platillo import Platillos

class Pedido():
    id_pedido = 0
    def __init__(self):
        Pedido.id_pedido += 1
        self.__lista_pedido = []
        self.__total = 0
        self.__estado = True
        self.__id_pedido = Pedido.id_pedido
        
    def agregar_platillo(self, platillo):
        self.__lista_pedido.append(platillo)
        return True
     
    def eliminar_platillo(self, posicion):
        posicion -= 1
        if posicion >= 0 and posicion <= len(self.__lista_pedido):
            self.__lista_pedido.pop(posicion)
           
    def cerrar_pedido(self):
        self.__estado = False
        
    @property    
    def obtener_estado(self):
        return self.__estado
    
    @property
    def existencia_articulos(self):
        if len(self.__lista_pedido) > 0:
            return True
        return False
    
    @property
    def obtener_idpedido(self):
        return self.__id_pedido
    
    @property 
    def calcular_total(self):
        total = 0
        for precio in self.__lista_pedido:
            total += precio[1]
        self.__total = total
        return self.__total
           
    def lista_pedido(self):
        if len(self.__lista_pedido) > 0:
            print("N°  |  Nombre  |  Precio")
            for i, platillo in enumerate(self.__lista_pedido,start=1):
                print(f"{i} -> {platillo[0]} | ${platillo[1]}")
            print(f"Subtotal: ${self.calcular_total}")
                
    def resumen_pedido(self):
        return (self.__id_pedido,self.calcular_total,len(self.__lista_pedido))
    
    def vaciar_pedido(self):
        self.__lista_pedido = []