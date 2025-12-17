from animal import Animal
from BaseDatosAnimales import BaseDatosAnimales

# base de datos
db_animales = BaseDatosAnimales()

def crear_animal(nombre, especie, habitat, dieta, tamaño):
    animal = Animal(nombre, especie, habitat, dieta, tamaño)
    db_animales.lista_animales.append(animal)

def listar_animales():
    for a in db_animales.lista_animales:
        a.mostrar_info()

def eliminar_animal(nombre):
    db_animales.lista_animales = [
        a for a in db_animales.lista_animales if a.nombre != nombre
    ]
