class Vehiculo:
    def __init__(self,color,marca, motor):
        self.color=color
        self.marca=marca
        self.motor=motor

    def mostrar_info(self):
        print(f"Color: {self.color}")
        print(f"Marca: {self.marca}")
        print(f"Motor: {self.motor}")
        print("----------------------")
