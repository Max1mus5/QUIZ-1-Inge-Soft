"""
Clase CDT - Certificado de Depósito a Término
"""

from .producto_financiero import ProductoFinanciero


class CDT(ProductoFinanciero):
    """Certificado de Depósito a Término"""
    
    def __init__(self):
        super().__init__()
        self.tasa_pactada = 0.0
        self.esta_cerrado = True
        self.interes_acumulado = 0.0
    
    def abrir(self, monto: float, tasa: float) -> bool:
        if monto <= 0 or not self.esta_cerrado:
            return False
        self.saldo = monto
        self.tasa_pactada = tasa
        self.esta_cerrado = False
        self.interes_acumulado = 0.0
        self.agregar_transaccion("Apertura CDT", monto)
        return True
    
    def cerrar(self) -> float:
        """Cierra el CDT y retorna el capital + intereses acumulados"""
        if self.esta_cerrado:
            return 0.0
        
        total = self.saldo + self.interes_acumulado
        self.agregar_transaccion("Cierre CDT", self.interes_acumulado)
        self.saldo = 0.0
        self.interes_acumulado = 0.0
        self.esta_cerrado = True
        return total
    
    def calcular_interes_mensual(self):
        """Acumula el interés mensual sin sumarlo al saldo disponible"""
        if not self.esta_cerrado and self.saldo > 0:
            interes = self.saldo * self.tasa_pactada
            self.interes_acumulado += interes
            self.agregar_transaccion("Interés CDT Acumulado", interes)
    
    def get_total(self) -> float:
        """Retorna el capital + intereses acumulados"""
        return self.saldo + self.interes_acumulado
