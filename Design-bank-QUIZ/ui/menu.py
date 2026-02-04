"""
Módulo de interfaz de usuario - Menús y funciones de interacción
"""

from models import Cliente
from services import CuentaBancaria


def limpiar_pantalla():
    """Simula limpiar pantalla"""
    print("\n" * 2)


def mostrar_banner():
    print("=" * 60)
    print(" " * 15 + "SISTEMA BANCARIO")
    print("=" * 60)


def crear_cuenta() -> CuentaBancaria:
    """Solicita datos del usuario y crea una cuenta bancaria"""
    limpiar_pantalla()
    mostrar_banner()
    print("\n--- CREAR NUEVA CUENTA ---\n")
    
    nombre = input("Ingrese su nombre completo: ").strip()
    cedula = input("Ingrese su número de cédula: ").strip()
    
    if not nombre or not cedula:
        print("\n[X] Error: Debe ingresar nombre y cedula.")
        input("\nPresione ENTER para continuar...")
        return None
    
    cliente = Cliente(nombre, cedula)
    cuenta = CuentaBancaria(cliente)
    
    print(f"\n[OK] Cuenta creada exitosamente para {nombre}")
    input("\nPresione ENTER para continuar...")
    return cuenta


def mostrar_menu_principal():
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Ver saldo")
    print("2. Depositar dinero")
    print("3. Retirar dinero")
    print("4. Ver transacciones")
    print("5. Abrir CDT")
    print("6. Cerrar CDT")
    print("7. Avanzar tiempo (1 mes)")
    print("8. Salir")
    return input("\nSeleccione una opción: ").strip()


def ver_saldo(cuenta: CuentaBancaria):
    limpiar_pantalla()
    mostrar_banner()
    print(f"\nTitular: {cuenta.titular}")
    print("\n--- SALDOS ---")
    print(f"Cuenta Corriente:  ${cuenta.corriente.get_saldo():,.2f}")
    print(f"Cuenta de Ahorros: ${cuenta.ahorros.get_saldo():,.2f}")
    
    if not cuenta.cdt.esta_cerrado:
        print(f"CDT (Capital):     ${cuenta.cdt.get_saldo():,.2f}")
        print(f"CDT (Intereses):   ${cuenta.cdt.interes_acumulado:,.2f}")
        print(f"CDT (Total):       ${cuenta.cdt.get_total():,.2f}")
    else:
        print(f"CDT:               No activo")
    
    print("-" * 40)
    print(f"SALDO TOTAL:       ${cuenta.get_saldo_total():,.2f}")
    input("\nPresione ENTER para continuar...")


def depositar(cuenta: CuentaBancaria):
    limpiar_pantalla()
    mostrar_banner()
    print("\n--- DEPOSITAR DINERO ---")
    print("1. Cuenta Corriente")
    print("2. Cuenta de Ahorros")
    
    opcion = input("\n¿En qué cuenta desea depositar? ").strip()
    
    try:
        monto = float(input("Ingrese el monto a depositar: $"))
        
        if opcion == "1":
            if cuenta.consignar("corriente", monto):
                print(f"\n[OK] Deposito exitoso de ${monto:,.2f} en Cuenta Corriente")
            else:
                print("\n[X] Error en el deposito")
        elif opcion == "2":
            if cuenta.consignar("ahorros", monto):
                print(f"\n[OK] Deposito exitoso de ${monto:,.2f} en Cuenta de Ahorros")
            else:
                print("\n[X] Error en el deposito")
        else:
            print("\n[X] Opcion invalida")
    except ValueError:
        print("\n[X] Monto invalido")
    
    input("\nPresione ENTER para continuar...")


def retirar(cuenta: CuentaBancaria):
    limpiar_pantalla()
    mostrar_banner()
    print("\n--- RETIRAR DINERO ---")
    print("1. Cuenta Corriente")
    print("2. Cuenta de Ahorros")
    
    opcion = input("\n¿De qué cuenta desea retirar? ").strip()
    
    try:
        monto = float(input("Ingrese el monto a retirar: $"))
        
        if opcion == "1":
            if cuenta.retirar("corriente", monto):
                print(f"\n[OK] Retiro exitoso de ${monto:,.2f} de Cuenta Corriente")
            else:
                print("\n[X] Error: Saldo insuficiente o monto invalido")
        elif opcion == "2":
            if cuenta.retirar("ahorros", monto):
                print(f"\n[OK] Retiro exitoso de ${monto:,.2f} de Cuenta de Ahorros")
            else:
                print("\n[X] Error: Saldo insuficiente o monto invalido")
        else:
            print("\n[X] Opcion invalida")
    except ValueError:
        print("\n[X] Monto invalido")
    
    input("\nPresione ENTER para continuar...")


def ver_transacciones(cuenta: CuentaBancaria):
    limpiar_pantalla()
    mostrar_banner()
    print("\n--- HISTORIAL DE TRANSACCIONES ---")
    print("1. Cuenta Corriente")
    print("2. Cuenta de Ahorros")
    print("3. CDT")
    print("4. Todas")
    
    opcion = input("\n¿Qué historial desea ver? ").strip()
    
    print("\n" + "=" * 80)
    
    if opcion == "1":
        print("CUENTA CORRIENTE:")
        print("=" * 80)
        for t in cuenta.corriente.ver_historial():
            print(t.ver_detalle())
    elif opcion == "2":
        print("CUENTA DE AHORROS:")
        print("=" * 80)
        for t in cuenta.ahorros.ver_historial():
            print(t.ver_detalle())
    elif opcion == "3":
        print("CDT:")
        print("=" * 80)
        for t in cuenta.cdt.ver_historial():
            print(t.ver_detalle())
    elif opcion == "4":
        print("TODAS LAS TRANSACCIONES:")
        print("=" * 80)
        print("\n--- Cuenta Corriente ---")
        for t in cuenta.corriente.ver_historial():
            print(t.ver_detalle())
        print("\n--- Cuenta de Ahorros ---")
        for t in cuenta.ahorros.ver_historial():
            print(t.ver_detalle())
        print("\n--- CDT ---")
        for t in cuenta.cdt.ver_historial():
            print(t.ver_detalle())
    else:
        print("[X] Opcion invalida")
    
    print("=" * 80)
    input("\nPresione ENTER para continuar...")


def abrir_cdt(cuenta: CuentaBancaria):
    limpiar_pantalla()
    mostrar_banner()
    print("\n--- ABRIR CDT ---")
    
    if not cuenta.cdt.esta_cerrado:
        print("[X] Ya tiene un CDT activo. Debe cerrarlo primero.")
        input("\nPresione ENTER para continuar...")
        return
    
    print(f"Saldo disponible en Cuenta Corriente: ${cuenta.corriente.get_saldo():,.2f}")
    
    try:
        monto = float(input("\nIngrese el monto a invertir: $"))
        tasa = float(input("Ingrese la tasa de interés mensual (ej: 0.015 para 1.5%): "))
        
        if cuenta.invertir_en_cdt(monto, tasa):
            print(f"\n[OK] CDT abierto exitosamente")
            print(f"   Capital: ${monto:,.2f}")
            print(f"   Tasa: {tasa*100:.2f}% mensual")
        else:
            print("\n[X] Error: Saldo insuficiente o parametros invalidos")
    except ValueError:
        print("\n[X] Valores invalidos")
    
    input("\nPresione ENTER para continuar...")


def cerrar_cdt(cuenta: CuentaBancaria):
    limpiar_pantalla()
    mostrar_banner()
    print("\n--- CERRAR CDT ---")
    
    if cuenta.cdt.esta_cerrado:
        print("[X] No tiene un CDT activo.")
        input("\nPresione ENTER para continuar...")
        return
    
    total = cuenta.cdt.get_total()
    print(f"Su CDT actual tiene:")
    print(f"  Capital: ${cuenta.cdt.get_saldo():,.2f}")
    print(f"  Intereses acumulados: ${cuenta.cdt.interes_acumulado:,.2f}")
    print(f"  Total: ${total:,.2f}")
    
    confirmar = input("\n¿Desea cerrar el CDT? (s/n): ").strip().lower()
    
    if confirmar == 's':
        if cuenta.cerrar_cdt():
            print(f"\n[OK] CDT cerrado exitosamente")
            print(f"   Se depositaron ${total:,.2f} en su Cuenta Corriente")
        else:
            print("\n[X] Error al cerrar el CDT")
    else:
        print("\nOperación cancelada")
    
    input("\nPresione ENTER para continuar...")


def avanzar_tiempo(cuenta: CuentaBancaria):
    limpiar_pantalla()
    mostrar_banner()
    print("\n--- AVANZAR TIEMPO ---")
    
    try:
        meses = int(input("¿Cuántos meses desea avanzar? "))
        
        if meses <= 0:
            print("\n[X] Debe ingresar un numero positivo")
        else:
            for i in range(meses):
                cuenta.avanzar_mes()
            
            print(f"\n[OK] Se avanzaron {meses} mes(es)")
            print(f"   Se calcularon los intereses correspondientes")
            print(f"\n   Nuevo saldo total: ${cuenta.get_saldo_total():,.2f}")
    except ValueError:
        print("\n[X] Valor invalido")
    
    input("\nPresione ENTER para continuar...")
