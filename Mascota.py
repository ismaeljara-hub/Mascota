# Clase Mascota

class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        print("Información de la mascota:")
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")

    def hacer_sonido(self):
        print(f"{self.nombre} está haciendo un sonido.")


# Creación de objetos
mascota1 = Mascota("Max", "Perro", 3)
mascota2 = Mascota("Michi", "Gato", 2)

# Uso de los métodos
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

print("----------------------")

mascota2.mostrar_informacion()
mascota2.hacer_sonido()
