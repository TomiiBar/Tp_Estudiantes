from funciones.gestor import *

lista_bd = []
materias = []
while True:
    op = menu()
    if op == 1:
        legajo = len(lista_bd) + 10000
        nombre = input("Ingrese el nombre del estudiante: ")
        curso = input("Ingrese el curso del estudiante: ")
        estudiante = crear_estudiante(legajo , nombre , curso)

        lista_bd.append(estudiante.copy())
    elif op == 2:
        listar_estudiantes(lista_bd)
    elif op == 3:
        listar_nombres(lista_bd)
        id = int(input("Ingresa el id correspondiente: "))
        nota = int(input("Ingrese las notas: "))
        lista_bd[id]["notas"].append(nota)
    elif op == 4:
            listar_nombres(lista_bd)
            id = int(input("Ingresa el id correspondiente: "))
            Promedio = Caalcular_Promedio(lista_bd[id]["notas"])
            print("EL promedio es: ", Promedio)
    elif op == 5:
        listar_nombres(lista_bd)
        id = int(input("Ingresa el id correspondiente: "))
        mat = int(input("Ingrese las materia: "))
        lista_bd[id]["materias"].append(mat)
    elif op == 6:
        listar_nombres(lista_bd)
        id = int(input("Ingresa el id correspondiente: "))

        materias(lista_bd[id]["materia"])
        








        