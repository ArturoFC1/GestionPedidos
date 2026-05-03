from usuario import Usuario
from platillo import Platillos
from pedido import Pedido
from carrito import Carrito
from pago_efectivo import PagoEfectivo
from pago_tarjeta import PagoTarjeta
from pago_transferencia import PagoTranferencia
from validaciones import validar_nombre



registro_usuario = None
lista_platillos = Platillos()
solicitud_pedido = Pedido()
carrito_compra = Carrito()
p_tarjeta = None
p_transferencia = None
p_efectivo = None

def salto_lineas():
    print("------------------")

while(True):
    salto_lineas()
    print("1. Crear clientes")
    print("2. Ver menu")
    print("3. Hacer pedido")
    print("4. Ver pedido")
    print("5. Ver carrito")
    print("6. Pagar carrito")    
    print("7. Ver historial")
    print("8. Salir")
    try:
        opc_menu = int(input("Ingrese una opcion del menu: "))
        salto_lineas()
        
        if opc_menu == 1:
            nombre_usuario = input("Ingrese nombre de usuario: ")
            if validar_nombre(nombre_usuario):
                registro_usuario = Usuario(nombre_usuario)
                print("Usuario registrado correctamente !")
            else:
                print("Error: Revise estructura del nombre")
            continue
        
        elif opc_menu == 2:
            lista_platillos.platillos
            continue
        
        elif opc_menu == 3:
            if registro_usuario:
                while(True):
                    print("1. Agregar articulos al pedido")
                    print("2. Cerrar pedido actual")
                    print("3. Volver al menu")
                    opc_menu_pedido = int(input("Ingrese una opcion: "))
                    
                    if opc_menu_pedido == 1:
                        if not solicitud_pedido.obtener_estado:
                            solicitud_pedido = Pedido()
                            
                        lista_platillos.platillos
                        print(f"N° Pedido: {solicitud_pedido.obtener_idpedido}")
                        seleccion_platillo = int(input("Ingrese numero platillo a escojer: "))
                        platillo = lista_platillos.obtener_platillo(seleccion_platillo)
                        if platillo:
                            solicitud_pedido.agregar_platillo(platillo)
                            print("Platillo agregado !")
                        else:
                            print("Error: No existe el platillo")
                        continue
                    
                    elif opc_menu_pedido == 2:
                        if solicitud_pedido.existencia_articulos:
                            solicitud_pedido.cerrar_pedido()
                            carrito_compra.agregar_pedido(solicitud_pedido.resumen_pedido())
                            print("Pedido cerrado !")
                        else:
                            print("Error: No hay articulos en el pedido")
                        continue
                    
                    elif opc_menu_pedido == 3:
                        break
                    else:
                        print("Error: Ingrese una opcion correcta")       
            else:
                print("Error: Cree un usuario primero")
            continue
        
        elif opc_menu == 4:
            if registro_usuario:
                if solicitud_pedido.existencia_articulos:
                    solicitud_pedido.lista_pedido()
                else:
                    print("Error: No hay artiulos en el pedido")
            else:
                print("Error: Cree un usuario primero")
            continue
        
        elif opc_menu == 5:
            if registro_usuario:
                carrito_compra.lista_pedido()
            else:
                print("Error: Cree un usuario primero")
            continue
        
        elif opc_menu == 6:
            if registro_usuario:
                if carrito_compra.calcular_total > 0:
                    print(f"Total a pagar: {carrito_compra.calcular_total}")
                    pago = float(input("Ingrese el total a pagar: "))
                    while (True):
                        print("1. Efectivo")
                        print("2. Transferencia")
                        print("3. Tarjeta")
                        print("4. Volver")
                        opc_menupago = int(input("Ingrese una opcion de pago: "))
                        
                        if opc_menupago == 1:
                            p_efectivo = PagoEfectivo(carrito_compra.calcular_total, pago)
                            print(p_efectivo.pagar())
                            if p_efectivo.estatus_pago:
                                registro_usuario.agregar_historial(carrito_compra.tupla_carrito())
                                solicitud_pedido.vaciar_pedido()
                                carrito_compra.vaciar_carrito()
                                
                        elif opc_menupago == 2:
                            p_transferencia = PagoTranferencia(carrito_compra.calcular_total, pago)
                            print(p_transferencia.pagar())
                            if p_transferencia.estatus_pago:
                                registro_usuario.agregar_historial(carrito_compra.tupla_carrito())
                                solicitud_pedido.vaciar_pedido()
                                carrito_compra.vaciar_carrito()
                                  
                        elif opc_menupago == 3:
                            p_tarjeta = PagoTarjeta(carrito_compra.calcular_total, pago)
                            print(p_tarjeta.pagar())
                            if p_tarjeta.estatus_pago:
                                registro_usuario.agregar_historial(carrito_compra.tupla_carrito())
                                solicitud_pedido.vaciar_pedido()
                                carrito_compra.vaciar_carrito()
                                
                        elif opc_menupago == 4:
                            break
                        else:
                            print("Error: Ingrese una opcion correcta")
            else:
                print("Error: Cree un usuario primero")
            continue

        elif opc_menu == 7:
            if registro_usuario:
                print("Historial de pedidos")
                registro_usuario.ver_historial()
                continue
            else:
                print("Error: Cree un usuario primero")
            continue
        
        elif opc_menu == 8:
            print("Saliendo....")
            break
        else:
            print("Error: Ingrese una opcion correcta")
    except ValueError:
        print("Error: Ingrese datos validos")
