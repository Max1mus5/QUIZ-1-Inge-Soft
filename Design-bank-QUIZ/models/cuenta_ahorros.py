"""
Clase CuentaAhorros - Genera 0.6% mensual
"""

from .producto_financiero import ProductoFinanciero


class CuentaAhorros(ProductoFinanciero):
    """Cuenta de Ahorros - Genera 0.6% mensual"""
    
    def __init__(self):
        super().__init__()
        self.tasa_interes = 0.006  # 0.6% mensual
    
    def consignar(self, monto: float) -> bool:
        if monto <= 0:
            return False
        self.saldo += monto
        self.agregar_transaccion("Depósito Ahorros", monto)
        return True
    
    def retirar(self, monto: float) -> bool:
        if monto <= 0 or monto > self.saldo:
            return False
        self.saldo -= monto
        self.agregar_transaccion("Retiro Ahorros", -monto)
        return True
    
    def calcular_interes_mensual(self):
        """Aplica el 0.6% de interés mensual"""
        if self.saldo > 0:
            interes = self.saldo * self.tasa_interes
            self.saldo += interes
            self.agregar_transaccion("Interés Ganado", interes)
