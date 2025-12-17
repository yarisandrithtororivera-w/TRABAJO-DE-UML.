from modelo_carro import Vehiculo
from modelo_carroDeportivo import carroDeportivo
from modelo_carroVan import carroVan
from modelo_carroCargapesada import carroCargapesada
from base_datos import BaseDatosCarros

db_carros = BaseDatosCarros()

def crear_carro_basico():
    color = input("Color: ")
    marca = input("Marca: ")
    motor = input("Motor: ")

    carro = Vehiculo(color, marca, motor)
    db_carros.crear_carro(carro)

def crear_carro_deportivo():
    color = input("Color: ")
    marca = input("Marca: ")
    motor = input("Motor: ")
    tipo = input("Tipo: ")

    carro = carroDeportivo(color, marca, motor, tipo)
    db_carros.crear_carro(carro)

def crear_carro_van():
    color = input("Color: ")
    marca = input("Marca: ")
    motor = input("Motor: ")
    pasajeros = input("Pasajeros: ")

    carro = carroVan(color, marca, motor, pasajeros)
    db_carros.crear_carro(carro)

def crear_carro_carga():
    color = input("Color: ")
    marca = input("Marca: ")
    motor = input("Motor: ")
    carga = input("Carga máxima: ")

    carro = carroCargapesada(color, marca, motor, carga)
    db_carros.crear_carro(carro)

def listar_carros():
    db_carros.listar_carros()

def eliminar_carro():
    marca = input("Marca del carro a eliminar: ")
    db_carros.eliminar_carro(marca)

