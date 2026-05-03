## Sistema de Gestión de Pedidos (Consola)

## Descripción

Este proyecto es un sistema de gestión de pedidos para un restaurante desarrollado en Python utilizando Programación Orientada a Objetos (POO).

Permite a un usuario:

* Registrarse
* Consultar el menú
* Crear pedidos
* Agregar productos al carrito
* Realizar pagos
* Consultar historial de pedidos

---

## 🚀 Tecnologías utilizadas

* Python 3
* Programación Orientada a Objetos (POO)

---

## 🧠 Conceptos aplicados

* Clases y objetos
* Encapsulamiento (`__atributos`)
* Propiedades (`@property`)
* Herencia
* Polimorfismo (métodos de pago)
* Manejo de excepciones

---

## 🏗️ Estructura del proyecto

```
├── usuario.py
├── cliente.py
├── platillo.py
├── pedido.py
├── carrito.py
├── metodo_pago.py
├── pago_efectivo.py
├── pago_tarjeta.py
├── pago_transferencia.py
├── validaciones.py
├── main.py
```

---

## ⚙️ Funcionalidades principales

### 👤 Usuario

* Crear usuario
* Consultar historial de pedidos

### 🍽️ Menú

* Visualizar lista de platillos disponibles

### 🧾 Pedido

* Agregar platillos
* Eliminar platillos
* Cerrar pedido

### 🛒 Carrito

* Agregar pedidos
* Visualizar pedidos
* Calcular total

### 💳 Pago

* Pago en efectivo
* Pago con tarjeta
* Pago por transferencia

---

## ▶️ Ejecución

1. Clona el repositorio:

```
git clone <tu-repo>
```

2. Entra al proyecto:

```
cd nombre-del-proyecto
```

3. Ejecuta el programa:

```
python main.py
```

---

## 🧪 Ejemplo de uso

```
1. Crear cliente
2. Ver menú
3. Hacer pedido
4. Ver carrito
5. Pagar
6. Ver historial
```

---

## 📈 Mejoras futuras

* Implementar base de datos (SQLite o PostgreSQL)
* Convertir el sistema en API con FastAPI
* Agregar autenticación más segura
* Mejorar validaciones de entrada
* Interfaz gráfica o web

---

## 👨‍💻 Autor

Desarrollado por [Arturo Figueroa Chino]

---

## 📌 Notas

Este proyecto fue desarrollado como práctica para reforzar conceptos de POO y simular un flujo real de negocio tipo restaurante.

## 🧩 Diagrama del sistema

![Diagrama del sistema](assets/diagrama.png)
