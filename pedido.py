from platillo import Platillos

class Pedido():
    id_pedido = 0
    def __init__(self):
        Pedido.id_pedido += 1
        self.__lista_pedido = []
        self.__total = 0
        self.__estado = False
        self.__id_pedido = Pedido.id_pedido
        
    def agregar_platillo(self, platillo):
        self.__lista_pedido.append(platillo)
        return True
    
    def eliminar_platillo(self, posicion):
        posicion -= 1
        if posicion >= 0 and posicion <= len(self.__lista_pedido):
            self.__lista_pedido.pop(posicion)
           
    def cerrar_pedido(self):
        self.__estado = True
        print("Pedido finalizado !")
    
    @property 
    def calcular_total(self):
        total = 0
        for precio in self.__lista_pedido:
            total += precio[1]
        self.__total = total
        return total
           
    def lista_pedido(self):
        if len(self.__lista_pedido) > 0:
            print("N°  |  Nombre  |  Precio")
            for i, platillo in enumerate(self.__lista_pedido,start=1):
                print(f"{i} -> {platillo[0]} | ${platillo[1]}")
                
    def resumen_pedido(self):
        return (self.__id_pedido,self.__total,len(self.__lista_pedido))