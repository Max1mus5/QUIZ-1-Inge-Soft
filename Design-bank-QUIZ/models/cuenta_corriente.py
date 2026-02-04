"""
Clase CuentaCorriente - No genera intereses
"""

from .producto_financiero import ProductoFinanciero


class CuentaCorriente(ProductoFinanciero):
    """Cuenta Corriente - No genera intereses"""
    
    def __init__(self):
        super().__init__()
    
    def consignar(self, monto: float) -> bool:
        if monto <= 0:
            return False
        self.saldo += monto
        self.agregar_transaccion("Depósito Corriente", monto)
        return True
    
    def retirar(self, monto: float) -> bool:
        if monto <= 0 or monto > self.saldo:
            return False
        self.saldo -= monto
        self.agregar_transaccion("Retiro Corriente", -monto)
        return True
    
    def calcular_interes_mensual(self):
        """La cuenta corriente no genera intereses"""
        pass
