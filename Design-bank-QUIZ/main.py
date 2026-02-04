"""
Sistema Bancario - Punto de entrada principal
Implementación con Patrón Fachada
"""

from ui import (
    crear_cuenta,
    mostrar_menu_principal,
    mostrar_banner,
    limpiar_pantalla,
    ver_saldo,
    depositar,
    retirar,
    ver_transacciones,
    abrir_cdt,
    cerrar_cdt,
    avanzar_tiempo
)


def main():
    """Función principal del programa"""
    cuenta = None
    
    # Ciclo de creación de cuenta
    while cuenta is None:
        limpiar_pantalla()
        mostrar_banner()
        print("\nBienvenido al Sistema Bancario")
        print("\n1. Crear cuenta")
        print("2. Salir")
        
        opcion = input("\nSeleccione una opción: ").strip()
        
        if opcion == "1":
            cuenta = crear_cuenta()
        elif opcion == "2":
            print("\n¡Hasta luego!")
            return
        else:
            print("\n[X] Opcion invalida")
            input("\nPresione ENTER para continuar...")
    
    # Menú principal de la cuenta
    while True:
        limpiar_pantalla()
        mostrar_banner()
        print(f"\nBienvenido, {cuenta.titular.get_nombre()}")
        
        opcion = mostrar_menu_principal()
        
        if opcion == "1":
            ver_saldo(cuenta)
        elif opcion == "2":
            depositar(cuenta)
        elif opcion == "3":
            retirar(cuenta)
        elif opcion == "4":
            ver_transacciones(cuenta)
        elif opcion == "5":
            abrir_cdt(cuenta)
        elif opcion == "6":
            cerrar_cdt(cuenta)
        elif opcion == "7":
            avanzar_tiempo(cuenta)
        elif opcion == "8":
            print("\n¡Gracias por usar nuestro sistema!")
            print("¡Hasta luego!")
            break
        else:
            print("\n[X] Opcion invalida")
            input("\nPresione ENTER para continuar...")


if __name__ == "__main__":
    main()
