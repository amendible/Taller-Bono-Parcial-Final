# --- Definición de Clases ---

class Cliente:
    """
    Clase para almacenar la información del cliente.
    Esta será la 'data' dentro de cada Nodo.
    """
    def __init__(self, id, nombre, apellido, telefono):
        self.id = id
        self.nombre = nombre
        self.apellido = apellido
        self.telefono = telefono
        self.activo = True  # Para la eliminación lógica

    def __str__(self):
        """Representación en string del cliente."""
        # Define el estado basado en el booleano 'activo'
        status = "Activo" if self.activo else "Inactivo"
        return f"[ID: {self.id:03d}] {self.nombre} {self.apellido} | Tel: {self.telefono} | Estado: {status}"

class Nodo:
    """
    Clase Nodo para la lista doblemente enlazada.
    """
    def __init__(self, data, next=None, prev=None):
        self.data = data  # Almacenará un objeto de tipo Cliente
        self.next = next  # Referencia al siguiente nodo
        self.prev = prev  # Referencia al nodo anterior

    def __str__(self):
        """La representación del nodo es la de sus datos."""
        return str(self.data)

class ListaDobleEnlazada:
    """
    Clase para gestionar la lista doblemente enlazada de clientes.
    """
    def __init__(self):
        self.head = None  # Primer nodo de la lista
        self.tail = None  # Último nodo de la lista
        self.cliente_id_counter = 1  # Autoincremental para IDs de cliente

    def esta_vacia(self):
        """Verifica si la lista no tiene nodos."""
        return self.head is None

    def registrar_cliente(self, nombre, apellido, telefono):
        """
        (Opción 1) Registra un nuevo cliente al final de la lista.
        """
        # 1. Crear el objeto Cliente con un ID único
        nuevo_cliente = Cliente(self.cliente_id_counter, nombre, apellido, telefono)
        self.cliente_id_counter += 1
        
        # 2. Crear el Nodo que contendrá al cliente
        nuevo_nodo = Nodo(nuevo_cliente)

        # 3. Insertar el nodo en la lista
        if self.esta_vacia():
            # Si la lista está vacía, el nuevo nodo es cabeza y cola
            self.head = nuevo_nodo
            self.tail = nuevo_nodo
        else:
            # Si no está vacía, se añade al final (tail)
            self.tail.next = nuevo_nodo  # El 'next' del antiguo tail apunta al nuevo
            nuevo_nodo.prev = self.tail  # El 'prev' del nuevo apunta al antiguo tail
            self.tail = nuevo_nodo       # El nuevo nodo es ahora el tail
        
        print(f"\nCliente '{nombre} {apellido}' registrado con éxito (ID: {nuevo_cliente.id}).")

    def listar_clientes(self):
        """
        (Opción 2) Muestra todos los clientes iterando desde la cabeza (head).
        """
        print("\n--- Listado de Clientes ---")
        if self.esta_vacia():
            print("No hay clientes registrados.")
            print("---------------------------")
            return

        # Iteramos desde la cabeza (head) hasta el final
        current = self.head
        while current:
            # Imprime la data del nodo (usará el __str__ de la clase Cliente)
            print(current.data)
            current = current.next  # Avanza al siguiente nodo
        print("---------------------------")

    def buscar_nodo_por_id(self, cliente_id):
        """
        Helper: Busca un NODO en la lista basado en el ID del cliente
        que contiene.
        """
        current = self.head
        while current:
            # Comparamos el ID del cliente dentro del nodo
            if current.data.id == cliente_id:
                return current  # Retorna el Nodo completo
            current = current.next
        return None  # No se encontró

    def eliminar_cliente_logico(self, cliente_id):
        """
        (Opción 3) Realiza una eliminación lógica.
        Busca al cliente y cambia su estado 'activo' a False.
        """
        # 1. Buscar el nodo que contiene al cliente
        nodo_cliente = self.buscar_nodo_por_id(cliente_id)

        if nodo_cliente:
            # 2. Verificar si ya está inactivo
            if not nodo_cliente.data.activo:
                print(f"\nEl cliente (ID: {cliente_id}) ya se encontraba inactivo.")
            else:
                # 3. Marcar como inactivo (Eliminación Lógica)
                nodo_cliente.data.activo = False
                print(f"\nCliente (ID: {cliente_id}) marcado como Inactivo.")
        else:
            print(f"\nError: No se encontró un cliente con ID {cliente_id}.")


# --- Función Principal (Menú) ---

def mostrar_menu():
    """Imprime las opciones del menú."""
    print("\n--- Gestión de Clientes (ED I) ---")
    print("1. Registrar un cliente")
    print("2. Listar clientes")
    print("3. Eliminar (lógicamente) un cliente")
    print("4. Salir")
    return input("Seleccione una opción: ")

def main():
    """Función principal que ejecuta el bucle del menú."""
    lista_principal = ListaDobleEnlazada()
    
    # --- Datos de ejemplo (Opcional) ---
    print("Cargando datos de ejemplo...")
    lista_principal.registrar_cliente("Ana", "Gomez", "3001234567")
    lista_principal.registrar_cliente("Luis", "Perez", "3109876543")
    lista_principal.registrar_cliente("Sara", "Mora", "3201112233")
    # ------------------------------------

    while True:
        opcion = mostrar_menu()

        if opcion == '1':
            # Registrar
            nombre = input("Ingrese el nombre: ")
            apellido = input("Ingrese el apellido: ")
            telefono = input("Ingrese el teléfono: ")
            if nombre and apellido and telefono:
                lista_principal.registrar_cliente(nombre, apellido, telefono)
            else:
                print("\nError: Todos los campos son obligatorios.")

        elif opcion == '2':
            # Listar
            lista_principal.listar_clientes()

        elif opcion == '3':
            # Eliminar (lógico)
            lista_principal.listar_clientes() # Mostramos la lista para que elija ID
            try:
                id_eliminar = int(input("Ingrese el ID del cliente a marcar como inactivo: "))
                lista_principal.eliminar_cliente_logico(id_eliminar)
            except ValueError:
                print("\nError: El ID debe ser un número entero.")

        elif opcion == '4':
            # Salir
            print("\nSaliendo del programa...")
            break

        else:
            print("\nOpción no válida. Intente de nuevo.")

# --- Punto de entrada del programa ---
if __name__ == "__main__":
    main()