#Menú

def mostrar_menu():
    """Imprime las opciones del menú."""
    print("\n---  Gestión de Clientes  ---")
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
    time.sleep(1)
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
                print("\n Error: Todos los campos son obligatorios.")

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
                print("\n Error: El ID debe ser un número entero.")

        elif opcion == '4':
            # Salir
            print("\n Saliendo del programa...")
            break

        else:
            print("\n Opción no válida. Intente de nuevo.")

# --- Punto de entrada del programa ---
if _name_ == "_main_":
    main()