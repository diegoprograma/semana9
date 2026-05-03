from abc import ABC, abstractmethod

# 1. Clase Abstracta
class MetodoPago(ABC):
    @abstractmethod
    def procesar_pago(self, monto):
        pass

# Excepción personalizada para fallos en el pago
class PagoError(Exception):
    pass

# 2. Subclases
class TarjetaCredito(MetodoPago):
    def __init__(self, numero_tarjeta, fecha_expiracion, codigo_seguridad):
        # Validación básica de atributos
        if len(numero_tarjeta) != 16:
            raise ValueError("Número de tarjeta inválido. Debe tener 16 dígitos.")
        if len(codigo_seguridad) != 3:
            raise ValueError("CVV inválido. Debe tener 3 dígitos.")
            
        self.numero_tarjeta = numero_tarjeta
        self.fecha_expiracion = fecha_expiracion
        self.codigo_seguridad = codigo_seguridad

    def procesar_pago(self, monto):
        print(f"Validando tarjeta ****{self.numero_tarjeta[-4:]}...")
        # Simulación de validación
        if monto > 5000:  # Supongamos un límite de seguridad
            raise PagoError("Transacción rechazada: Excede el límite diario de la tarjeta.")
        
        print(f"Pago de ${monto} procesado con Tarjeta de Crédito exitosamente.\n")

class Paypal(MetodoPago):
    def __init__(self, correo_electronico, saldo_disponible):
        if "@" not in correo_electronico:
            raise ValueError("Correo electrónico de PayPal no válido.")
            
        self.correo_electronico = correo_electronico
        self.saldo_disponible = saldo_disponible

    def procesar_pago(self, monto):
        print(f"Verificando saldo en cuenta PayPal: {self.correo_electronico}...")
        # Verificación de saldo suficiente
        if monto > self.saldo_disponible:
            raise PagoError(f"Fondos insuficientes. Saldo actual: ${self.saldo_disponible}")
        
        self.saldo_disponible -= monto
        print(f"Pago de ${monto} completado vía PayPal. Nuevo saldo: ${self.saldo_disponible}\n")

# 3. Pruebas y Manejo de Excepciones
def ejecutar_transaccion(metodo, monto):
    try:
        metodo.procesar_pago(monto)
    except PagoError as e:
        print(f"ERROR DE PROCESAMIENTO: {e}\n")
    except Exception as e:
        print(f"ERROR INESPERADO: {e}\n")

if __name__ == "__main__":
    try:
        # Creación de instancias con validaciones iniciales
        visa = TarjetaCredito("1234567812345678", "12/28", "123")
        cuenta_personal = Paypal("diego.alberto@ejemplo.com", 1500.0)

        print("--- Simulacro de Pagos ---\n")
        
        # Prueba 1: Pago exitoso con Tarjeta
        ejecutar_transaccion(visa, 250.0)
        
        # Prueba 2: Fallo por límite en Tarjeta
        ejecutar_transaccion(visa, 6000.0)
        
        # Prueba 3: Pago exitoso con PayPal
        ejecutar_transaccion(cuenta_personal, 1000.0)
        
        # Prueba 4: Fallo por saldo insuficiente en PayPal
        ejecutar_transaccion(cuenta_personal, 800.0)

    except ValueError as ve:
        print(f"ERROR DE CONFIGURACIÓN: {ve}")