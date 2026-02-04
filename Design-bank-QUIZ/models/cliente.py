"""
Clase Cliente - Representa al titular de la cuenta bancaria
"""


class Cliente:
    """Clase que representa al titular de la cuenta bancaria"""
    
    def __init__(self, nombre: str, cedula: str):
        self.nombre = nombre
        self.cedula = cedula
    
    def get_nombre(self) -> str:
        return self.nombre
    
    def __str__(self):
        return f"Cliente: {self.nombre} - CC: {self.cedula}"
