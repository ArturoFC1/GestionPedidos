class Platillos:
    def __init__(self):
        self.lista_platillos = [
            ("Enchiladas Verdes", 120.00),
            ("Tacos al Pastor", 85.50),
            ("Chiles en Nogada", 250.00),
            ("Pozole Rojo", 110.00),
            ("Mole Poblano", 180.00),
            ("Ceviche de Pescado", 145.00),
            ("Sopa de Lima", 95.00),
            ("Pibil de Cerdo", 160.00),
            ("Aguachile Verde", 195.00),
            ("Tlayuda Clásica", 130.00),
            ("Chilaquiles con Huevo", 105.00),
            ("Tamales de Elote", 45.00),
            ("Arroz a la Tumbada", 210.00),
            ("Cabrito Asado", 320.00),
            ("Gorditas de Chicharrón", 60.00),
            ("Sopa de Médula", 85.00),
            ("Esquites con Tuétano", 75.00),
            ("Flautas de Pollo", 90.00),
            ("Pescado a la Talla", 280.00),
            ("Birria de Res", 140.00),
            ("Tacos de Canasta", 50.00),
            ("Molletes Sencillos", 70.00),
            ("Sopes de Chorizo", 80.00),
            ("Panuchos Yucatecos", 95.00),
            ("Caldo de Camarón", 130.00),
            ("Arrachera Marinada", 240.00),
            ("Camarones al Mojo de Ajo", 220.00),
            ("Huarache con Costilla", 115.00),
            ("Torta Ahogada", 85.00),
            ("Flan Napolitano", 55.00)
        ]
    
    @property
    def platillos(self):
        print("--> Menu <--")
        print("N° | Nombre   |   Precio")
        for i, platillo in enumerate(self.lista_platillos,start=1):
            print(f"{i} -> {platillo[0]} | ${platillo[1]}")
         
    def obtener_platillo(self, posicion):
        posicion -= 1
        if posicion >= 0  and  posicion < len(self.lista_platillos):
            return self.lista_platillos[posicion]
        else:
            return False