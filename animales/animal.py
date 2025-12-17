class Animal:
    def __init__(self, nombre, habitat,especie, ):
        self.nombre = nombre
        self.habitat = habitat
        self.especie = especie

    def mostrar_info(self):
        print(f"Nombre: {self.nombre}")
        print(f"habitat: {self.habitat}")
        print(f"Especie: {self.especie}")
        print("----------------------")
