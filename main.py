# Lista de estudiantes
estudiantes = ["Juan", "Ana", "Pedro", "Laura", "Luis"]

# Operaciones en Lista
estudiantes.append("María")
estudiantes[2] = "Carlos"

# tuplas = ("asignatura1", "asignatura2", "asignatura3")
# Diccionario 
calificaciones = {
    "Juan": (6, 8, 6),
    "Ana": (7, 6, 6),
    "Carlos": (5, 6, 5),
    "Laura": (6, 6, 9),
    "Luis": (5, 5, 6),
    "María": (6, 7, 6)
}

# Imprimir calificaciones segun el nombre del estudiante
print("--- Calificaciones que desea ver ---")
nombre = input("Ingrese el nombre del estudiante: ")

if nombre in calificaciones:
    print(f"Las calificaciones de {nombre} son: {calificaciones[nombre]}")
else:
    print("El estudiante no existe.")

# Conjuntos 
asignaturas = {"Matemáticas", "Lenguaje", "Historia", "Ciencias", "Inglés"}

asignaturas_optativas = {"Música", "Arte", "Programación"}

# Operaciones en Conjuntos
asignaturas.add("Física")
asignaturas.remove("Historia")

# Unión de conjuntos
todas_asignaturas = asignaturas.union(asignaturas_optativas)

print("Todas las asignaturas:", todas_asignaturas)

# Comprobar si esxiste alumno y asignatura
print("--- Comprobar si estudiante se encuentra en lista ---")
nombre = input("Ingrese el nombre del estudiante: ")
print("--- Verificar si asignatura esta presente en conjunto ---")
materia = input("Ingrese la asignatura: ")

if nombre in estudiantes:
    print(f"{nombre} está registrado.")
else:
    print(f"{nombre} no está registrado.")

if materia in asignaturas:
    print(f"{materia} existe en las asignaturas.")
else:
    print(f"{materia} no existe en las asignaturas.")

# Imprimir resultados
print("--- Resultado ---")
print("Lista de estudiantes:")
print(estudiantes)

print("Diccionario de calificaciones:")
for nombre, notas in calificaciones.items():
    print(f"{nombre}: {notas}")

print("Conjunto final de asignaturas:")
print(todas_asignaturas)