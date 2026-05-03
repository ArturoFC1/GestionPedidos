from cliente import Cliente

class Usuario(Cliente):

    def __init__(self, nombre):
        super().__init__(nombre)
        self.__tipo_cliente = "Usuario"
        self.__historial_pedidos = []
        
    @property
    def tipo_cliente(self):
        return self.__tipo_cliente
    
    
    def agregar_historial(self,pedido):
        self.__historial_pedidos.append(pedido)
        print("Agregado al historial")
        
    def ver_historial(self):
        if len(self.__historial_pedidos) > 0:
            print("N°  |  Total")
            for pedidos in self.__historial_pedidos:
                print(f"{pedidos[0]} | {pedidos[1]}")
        else:
            print("Error: No se ha realizado ningun pedido")