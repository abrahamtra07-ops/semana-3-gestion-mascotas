# Importamos la clase Mascota
from mascota import Mascota

# Creación de dos objetos de la clase Mascota
mascota1 = Mascota("Max", "Perro", 3)
mascota2 = Mascota("Luna", "Gato", 2)

# Mostrar la información de la primera mascota
print("=== PRIMERA MASCOTA ===")
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

# Mostrar la información de la segunda mascota
print("\n=== SEGUNDA MASCOTA ===")
mascota2.mostrar_informacion()
mascota2.hacer_sonido()