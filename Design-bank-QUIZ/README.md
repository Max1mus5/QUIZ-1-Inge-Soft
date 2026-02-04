# Sistema Bancario - Implementación Modularizada

Sistema bancario con patrón de diseño **Fachada (Facade)** y arquitectura modular.

## Estructura del Proyecto

```
Design-bank-QUIZ/
├── models/                  # Modelos de datos
│   ├── __init__.py
│   ├── cliente.py          # Clase Cliente
│   ├── transaccion.py      # Clase Transaccion
│   ├── producto_financiero.py  # Clase abstracta
│   ├── cuenta_corriente.py # Cuenta sin intereses
│   ├── cuenta_ahorros.py   # Cuenta con 0.6% mensual
│   └── cdt.py             # Certificado de Depósito
│
├── services/               # Lógica de negocio
│   ├── __init__.py
│   └── cuenta_bancaria.py # Fachada principal
│
├── ui/                    # Interfaz de usuario
│   ├── __init__.py
│   └── menu.py           # Menús y funciones UI
│
├── main.py               # Punto de entrada
├── Design-Bank.py        # Archivo original (obsoleto)
└── README.md            # Este archivo
```

## Ejecucion

```bash
python main.py
```

## Caracteristicas

- Crear cuenta bancaria
- Cuenta Corriente (sin intereses)
- Cuenta de Ahorros (0.6% mensual)
- CDT con tasa personalizada
- Historial de transacciones
- Simulacion de paso del tiempo

## Patrones de Diseno

- **Fachada (Facade)**: `CuentaBancaria` centraliza operaciones
- **Herencia**: `ProductoFinanciero` como clase base
- **Historial**: Registro de todas las transacciones
