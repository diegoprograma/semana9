from abc import ABC, abstractmethod

class SensorTemperatura(ABC):
  def __init__(self, valor):
    self.valor = valor

  @abstractmethod
  def Obtener_Temperatura(self):
    pass

class SensorCelsius(SensorTemperatura):
  def Obtener_Temperatura(self):
    return f"{self.valor}°C"

  def a_fahrenheit(self):
    resultado = (self.valor * 9/5) + 32
    return f"{resultado}°F"

class SensorFahrenheit(SensorTemperatura):
  def Obtener_Temperatura(self):
    return f"{self.valor}°F"

  def a_celsius(self):
    resultado = (self.valor - 32) * 5/9
    return f"{resultado:2} °C "


sensor_c = SensorCelsius(25)
sensor_f = SensorFahrenheit(77)


print(f"Sensor 1: {sensor_c.Obtener_Temperatura()} -> Conversión: {sensor_c.a_fahrenheit()}")
print(f"Sensor 2: {sensor_f.Obtener_Temperatura()} -> Conversión: {sensor_f.a_celsius()}")