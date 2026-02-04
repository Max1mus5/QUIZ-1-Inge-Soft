"""
Clase CuentaBancaria - Patrón Fachada
Coordina todos los productos financieros
"""

from models import Cliente, CuentaCorriente, CuentaAhorros, CDT


class CuentaBancaria:
    """
    Clase Fachada que coordina todos los productos financieros
    Patrón Fachada (Facade Pattern)
    """
    
    def __init__(self, titular: Cliente):
        self.titular = titular
        self.corriente = CuentaCorriente()
        self.ahorros = CuentaAhorros()
        self.cdt = CDT()
    
    def get_saldo_total(self) -> float:
        """Retorna el saldo total de todos los productos"""
        return (self.corriente.get_saldo() + 
                self.ahorros.get_saldo() + 
                self.cdt.get_total())
    
    def avanzar_mes(self):
        """Simula el paso de un mes y calcula intereses"""
        self.corriente.calcular_interes_mensual()
        self.ahorros.calcular_interes_mensual()
        self.cdt.calcular_interes_mensual()
    
    def consignar(self, tipo_cuenta: str, monto: float) -> bool:
        """Consigna dinero en la cuenta especificada"""
        if tipo_cuenta.lower() == "corriente":
            return self.corriente.consignar(monto)
        elif tipo_cuenta.lower() == "ahorros":
            return self.ahorros.consignar(monto)
        return False
    
    def retirar(self, tipo_cuenta: str, monto: float) -> bool:
        """Retira dinero de la cuenta especificada"""
        if tipo_cuenta.lower() == "corriente":
            return self.corriente.retirar(monto)
        elif tipo_cuenta.lower() == "ahorros":
            return self.ahorros.retirar(monto)
        return False
    
    def invertir_en_cdt(self, monto: float, tasa_interes: float) -> bool:
        """Abre un CDT con el dinero de la cuenta corriente"""
        if self.corriente.retirar(monto):
            if self.cdt.abrir(monto, tasa_interes):
                return True
            else:
                # Si falla la apertura del CDT, devolver el dinero a corriente
                self.corriente.consignar(monto)
        return False
    
    def cerrar_cdt(self) -> bool:
        """Cierra el CDT y deposita el dinero en la cuenta corriente"""
        total = self.cdt.cerrar()
        if total > 0:
            self.corriente.consignar(total)
            return True
        return False
