def mostrar_menu():
    """Muestra el menú principal del sistema de alquiler de vehículos"""
    print("\n" + "="*50)
    print("   SISTEMA DE ALQUILER DE VEHÍCULOS")
    print("="*50)
    print("1. Dar de alta vehículo")
    print("2. Alquilar vehículo")
    print("3. Devolver vehículo")
    print("4. Listar vehículos")
    print("5. Salir")
    print("="*50)


def dar_alta_vehiculo():
    """Registra un nuevo vehículo en el sistema (moto, coche o furgoneta)"""
    pass


def alquilar_vehiculo():
    """Alquila un vehículo disponible"""
    pass


def devolver_vehiculo():
    """Devuelve un vehículo alquilado y calcula el importe a pagar"""
    pass


def listar_vehiculos():
    """Muestra todos los vehículos registrados con su información"""
    pass


def main():
    """Función principal que ejecuta el programa"""
    while True:
        mostrar_menu()
        opcion = input("\nSeleccione una opción: ")
        
        if opcion == "1":
            dar_alta_vehiculo()
        elif opcion == "2":
            alquilar_vehiculo()
        elif opcion == "3":
            devolver_vehiculo()
        elif opcion == "4":
            listar_vehiculos()
        elif opcion == "5":
            print("\n¡Gracias por usar el sistema!")
            break
        else:
            print("\n❌ Opción no válida. Por favor, intente de nuevo.")


if __name__ == "__main__":
    main()
