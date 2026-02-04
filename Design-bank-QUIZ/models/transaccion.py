"""
Clase Transaccion - Representa una transacción bancaria
"""

from datetime import datetime


class Transaccion:
    """Clase que representa una transacción bancaria"""
    
    def __init__(self, tipo: str, monto: float, saldo_resultante: float):
        self.fecha = datetime.now()
        self.tipo = tipo
        self.monto = monto
        self.saldo_resultante = saldo_resultante
    
    def ver_detalle(self) -> str:
        signo = "+" if self.monto >= 0 else ""
        return f"{self.fecha.strftime('%Y-%m-%d %H:%M')} | {self.tipo:20} | {signo}${self.monto:,.2f} | Saldo: ${self.saldo_resultante:,.2f}"
