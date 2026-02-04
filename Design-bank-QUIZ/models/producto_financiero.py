"""
Clase ProductoFinanciero - Clase abstracta para productos financieros
"""

from abc import ABC, abstractmethod
from typing import List
from .transaccion import Transaccion


class ProductoFinanciero(ABC):
    """Clase abstracta padre para todos los productos financieros"""
    
    def __init__(self):
        self.saldo = 0.0
        self.historial: List[Transaccion] = []
    
    def get_saldo(self) -> float:
        return self.saldo
    
    def agregar_transaccion(self, tipo: str, monto: float):
        transaccion = Transaccion(tipo, monto, self.saldo)
        self.historial.append(transaccion)
    
    @abstractmethod
    def calcular_interes_mensual(self):
        """Método abstracto para calcular intereses mensuales"""
        pass
    
    def ver_historial(self) -> List[Transaccion]:
        return self.historial
