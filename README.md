# Python Restaurant Order System

A complete order management system for restaurant operations. This project demonstrates OOP principles through real-world business logic including order creation, state management, and data persistence.

## 📋 Overview

This system enables restaurant staff to manage customer orders from creation through completion. Orders track state changes (Pending → In Progress → Completed) and support persistence to file for historical records.

## ✨ Features

- ➕ **Create Orders** - Register new customer orders with descriptions
- ✏️ **Update Order Status** - Track order progress through states
- 🗑️ **Delete Orders** - Remove orders from system
- 📋 **View All Orders** - Display complete order list
- 💾 **Save Orders** - Export orders to file for records

## 🏗️ Object-Oriented Programming Concepts

### 1. **Class Hierarchy & Specialization**
Two distinct classes with clear responsibilities:
- **Pedido** - Represents individual order
- **Restaurante** - Manages order collection and operations

### 2. **Encapsulation**
Order data protected within class:
```python
class Pedido:
    def __init__(self, id_pedido, descripcion, estado="Pendiente"):
        self.id_pedido = id_pedido
        self.descripcion = descripcion
        self.estado = estado
```
- State accessed through methods, not direct attribute manipulation
- Default values for sensible defaults

### 3. **State Management**
Orders maintain state throughout lifecycle:
- **Initial State:** "Pendiente" (Pending)
- **State Transitions:** Updated via `actualizar_estado()`
- **Final States:** "Completado", "Cancelado", etc.

### 4. **Composition Pattern**
Restaurante contains multiple Pedido objects:
```python
self.pedidos = {}  # Dictionary of Order objects
```

### 5. **Method Specialization**

**Pedido methods:**
- `actualizar_estado()` - Change order status
- `__str__()` - Formatted order display

**Restaurante methods:**
- `nuevo_pedido()` - Create new order
- `actualizar_pedido()` - Update order status
- `eliminar_pedido()` - Remove order
- `consultar_pedidos()` - List all orders
- `guardar_pedidos()` - Export to file

### 6. **Data Validation**
- Duplicate ID prevention
- Existence checking before operations
- Error reporting for invalid operations

## 🚀 How to Run

```bash
python main.py
```

## 📦 Requirements

- Python 3.6+
- No external dependencies

## 📊 Export Format

Orders are saved in CSV format:
```
id_pedido,descripcion,estado
PED001,Hamburguesa con papas,Completado
PED002,2 Pizzas medianas,En preparación
PED003,Ensalada César,Pendiente
```

## 💡 Use Case

Perfect for:
- Restaurant order tracking
- Kitchen management
- Order history records
- Staff coordination
- Customer service

## 📚 Concepts Demonstrated

- **Object Design** - Clear separation between Order and Manager
- **Composition** - Restaurant contains Orders
- **State Pattern** - Orders transition through states
- **Dictionary-based Storage** - Efficient order lookup by ID
- **File I/O** - CSV export for persistence
- **Error Handling** - Validation and user feedback
- **Real-world Business Logic** - Practical application modeling
