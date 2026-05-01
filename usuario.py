from cliente import Cliente

class Usuario(Cliente):
    def __init__(self, nombre):
        super.__init__(nombre)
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
            for i, pedidos in enumerate(self.__historial_pedidos,start=1):
                print(f"{i} - {pedidos.mostrar}")
        else:
            print("Error: No se ha realizado ningun pedido")