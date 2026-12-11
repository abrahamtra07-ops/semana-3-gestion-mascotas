# Clase que representa una mascota
class Mascota:

    # Constructor para inicializar los atributos
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método para mostrar la información de la mascota
    def mostrar_informacion(self):
        print("\n--- INFORMACIÓN DE LA MASCOTA ---")
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad en años:", self.edad)

    # Método para emitir un sonido según la especie
    def hacer_sonido(self):
        if self.especie.lower() == "perro":
            print("Sonido: ¡Guau Guau!")
        elif self.especie.lower() == "gato":
            print("Sonido: ¡Miau Miau!")
        else:
            print("Sonido: No registrado")