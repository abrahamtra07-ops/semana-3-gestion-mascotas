# Sistema de registro de mascotas
# Programación tradicional

# Función para registrar los datos de la mascota
def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = int(input("Ingrese la edad en años: "))

    return nombre, especie, edad


# Función para mostrar los datos registrados
def mostrar_informacion(nombre, especie, edad):
    print("\n--- INFORMACIÓN DE LA MASCOTA ---")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad en años:", edad)


# Programa principal
print("=== REGISTRO DE MASCOTAS ===")

nombre, especie, edad = registrar_mascota()

mostrar_informacion(nombre, especie, edad)