def menu():
    print("1. Crear un estudiante ")
    print("2. Listar estudiante ")
    print("3. Ingresar nota ")
    print("4. Calcular promedio individual ")
    print("5. Agregar una materia a estudiante ")
    print("6. Mostrar materias cursadas de estudiante")
    op =int(input("Ingrese una opcion "))
    return op

def crear_estudiante(legajo, nombre, curso):
    estudiante = {
        "legajo" : legajo,
        "nombre" : nombre,
        "curso" : curso,
        "notas" : [],
        "materias" : []

    }
    mostra_diccionario(estudiante)
    return estudiante

def mostra_diccionario(estudiante: dict):
    print("legajo: ", estudiante["legajo"])
    print("nombre: ", estudiante["nombre"])
    print("curso: ", estudiante["curso"])
    if len(estudiante) == 0:
        print("No hay notas cargadas")
    else:
        print("Notas: ")
        for elem in estudiante["notas"]:


def listar_estudiantes(lista:list):
    if len(lista) == 0:
        print("No hay estudiantes")
    else:
        cont = 0
        for elem in lista:
            print("id: ", cont)
            cont += 1
            mostra_diccionario(elem)

def listar_nombres(lista:list):
    if len(lista) == 0:
        print("No hay estudiantes")
    else:
        cont = 0
        for elem in lista:
            print("id: ", cont, "nombre: ", elem["nombre"])
            cont += 1

def Caalcular_Promedio(lista_notas:list):
    suma = 0
    cont = 0
    if len(lista_notas) > 0:
        for elem in lista_notas:
            suma += elem
            cont += 1
            prom = suma / cont
    else:
        print("No hay notas")
    return prom

def materias(lista_bd:list, materias):
    for elem in materias:
        print(materias)