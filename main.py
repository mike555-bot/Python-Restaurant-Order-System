# Clase que representa un pedido en el sistema
class Pedido:
    def __init__(self, id_pedido, descripcion, estado="Pendiente"):
        self.id_pedido = id_pedido  # Identificador único del pedido
        self.descripcion = descripcion  # Descripción del pedido
        self.estado = estado  # Estado del pedido, por defecto es "Pendiente"

    def actualizar_estado(self, nuevo_estado):
        # Actualizamos el estado del pedido
        self.estado = nuevo_estado

    def __str__(self):
        # Representación en texto del pedido, mostrando su ID, descripción y estado
        return f'Pedido {self.id_pedido}: {self.descripcion} - Estado: {self.estado}'


# Clase que gestiona el sistema de pedidos del restaurante
class Restaurante:
    def __init__(self):
        self.pedidos = {}  # Diccionario para almacenar los pedidos

    def nuevo_pedido(self, id_pedido, descripcion):
        # Comprobamos si el pedido ya existe antes de agregarlo
        if id_pedido in self.pedidos:
            print(f'Error: El pedido {id_pedido} ya existe en el sistema.')
        else:
            # Añadimos el nuevo pedido al diccionario
            self.pedidos[id_pedido] = Pedido(id_pedido, descripcion)
            print(f'Pedido {id_pedido} agregado correctamente.')

    def actualizar_pedido(self, id_pedido, nuevo_estado):
        # Verificamos si el pedido existe antes de intentar actualizarlo
        if id_pedido not in self.pedidos:
            print(f'Error: El pedido {id_pedido} no se encuentra en el sistema.')
        else:
            self.pedidos[id_pedido].actualizar_estado(nuevo_estado)
            print(f'Pedido {id_pedido} actualizado al estado "{nuevo_estado}".')

    def eliminar_pedido(self, id_pedido):
        # Verificamos si el pedido existe antes de intentar eliminarlo
        if id_pedido not in self.pedidos:
            print(f'Error: El pedido {id_pedido} no se encuentra en el sistema.')
        else:
            del self.pedidos[id_pedido]
            print(f'Pedido {id_pedido} eliminado del sistema.')

    def consultar_pedidos(self):
        # Si no hay pedidos, informamos al usuario
        if not self.pedidos:
            print("No hay pedidos en el sistema actualmente.")
        else:
            # Mostramos todos los pedidos
            print("\n--- Lista de Pedidos ---")
            for pedido in self.pedidos.values():
                print(pedido)

    def guardar_pedidos(self, archivo):
        # Intentamos guardar los pedidos en un archivo
        try:
            with open(archivo, 'w') as f:
                for pedido in self.pedidos.values():
                    # Escribimos cada pedido en el archivo, en formato CSV (id, descripcion, estado)
                    f.write(f'{pedido.id_pedido},{pedido.descripcion},{pedido.estado}\n')
            print(f'Pedidos guardados exitosamente en {archivo}.')
        except IOError as e:
            # Capturamos y mostramos errores relacionados con el archivo
            print(f'Error al guardar en el archivo: {e}')


# Función principal que maneja el menú interactivo del sistema
def main():
    restaurante = Restaurante()  # Creamos una instancia de Restaurante

    while True:
        print("\n--- Menú de Pedidos ---")
        print("1. Nuevo pedido")
        print("2. Actualizar pedido")
        print("3. Eliminar pedido")
        print("4. Consultar pedidos")
        print("5. Guardar pedidos en archivo")
        print("6. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            # Opción para agregar un nuevo pedido
            id_pedido = input("ID del pedido: ")
            descripcion = input("Descripción del pedido: ")
            restaurante.nuevo_pedido(id_pedido, descripcion)

        elif opcion == "2":
            # Opción para actualizar el estado de un pedido existente
            id_pedido = input("ID del pedido a actualizar: ")
            nuevo_estado = input("Nuevo estado del pedido (Ej: En preparación, Completado): ")
            restaurante.actualizar_pedido(id_pedido, nuevo_estado)

        elif opcion == "3":
            # Opción para eliminar un pedido del sistema
            id_pedido = input("ID del pedido a eliminar: ")
            restaurante.eliminar_pedido(id_pedido)

        elif opcion == "4":
            # Opción para consultar todos los pedidos actuales
            restaurante.consultar_pedidos()

        elif opcion == "5":
            # Opción para guardar los pedidos en un archivo de texto
            archivo = input("Nombre del archivo para guardar (incluye .txt): ")
            restaurante.guardar_pedidos(archivo)

        elif opcion == "6":
            # Opción para salir del sistema
            print("Saliendo del sistema de pedidos. ¡Gracias por usar el servicio!")
            break

        else:
            # Mensaje para opciones inválidas
            print("Opción inválida. Por favor, selecciona una opción del 1 al 6.")


# Ejecutamos la función principal si este archivo es el principal
if __name__ == "__main__":
    main()
