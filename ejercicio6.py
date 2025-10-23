
asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]

repetir = []

for asignatura in asignaturas:
    nota = float(input(f"¿Qué nota has sacado en {asignatura}? "))
   
    if nota < 6.0:
        repetir.append(asignatura)

if repetir:
    print("\nTienes que repetir las siguientes asignaturas:")
    for materia in repetir:
        print(materia)
else:
    print("\n¡Felicidades! Has aprobado todas las asignaturas y no tienes que repetir ninguna.")
