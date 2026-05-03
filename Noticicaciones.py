from abc import ABC, abstractmethod

# 1. Definición de la Clase Abstracta (según el enunciado)
class Notificacion(ABC):
    @abstractmethod
    def enviar(self):
        pass

# 2. Implementación de EmailNotificacion
class EmailNotificacion(Notificacion):
    def __init__(self, asunto, cuerpo):
        self.asunto = asunto
        self.cuerpo = cuerpo

    def enviar(self):
        print(f"--- ENVIANDO CORREO ELECTRÓNICO ---")
        print(f"Asunto: {self.asunto}")
        print(f"Mensaje: {self.cuerpo}\n")

# 3. Implementación de SMSNotificacion (con límite de caracteres)
class SMSNotificacion(Notificacion):
    def __init__(self, contenido):
        self.limite = 160
        # Aplicamos el límite de caracteres solicitado en los "Aspectos a considerar"
        if len(contenido) > self.limite:
            self.contenido = contenido[:self.limite]
            print(f"(Aviso: SMS recortado a {self.limite} caracteres)")
        else:
            self.contenido = contenido

    def enviar(self):
        print(f"--- ENVIANDO SMS ---")
        print(f"Contenido: {self.contenido}")
        print(f"Longitud: {len(self.contenido)} caracteres\n")

# --- EJEMPLO DE USO (MAIN) ---

if __name__ == "__main__":
    # Creamos una lista de objetos de diferentes subclases
    mis_notificaciones = [
        EmailNotificacion(
            "Actualización de Proyecto", 
            "He subido los últimos cambios a la rama principal de GitHub."
        ),
        SMSNotificacion(
            "Tu orden de compra para XAUUSD ha sido ejecutada con éxito en el broker."
        ),
        SMSNotificacion(
            "Este es un mensaje de prueba extremadamente largo para verificar que el "
            "límite de caracteres de la clase SMSNotificacion funciona correctamente "
            "y recorta el texto a exactamente ciento sesenta caracteres como se "
            "especifica en la lógica del constructor de la clase."
        )
    ]

    print("Iniciando sistema de notificaciones...\n")
    
    # Procesamos todas las notificaciones de la misma manera (Polimorfismo)
    for notificacion in mis_notificaciones:
        notificacion.enviar()