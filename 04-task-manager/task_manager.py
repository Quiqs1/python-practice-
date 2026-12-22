def add_task(tasks):
    titulo = input("Ingresa el titulo de la tarea ")
    diccionario = {"titulo": titulo, "done": False}
    tasks.append(diccionario)
    return tasks


def list_tasks(tasks):
    if not tasks:
        print("No hay nada por aquí... ")
        return
    for i, task in enumerate(tasks, start=1):
        status = "[x]" if task["done"] else "[]"
        print(f"{i}.- {task['titulo']} {status}")


def complete_task(tasks):
    numero = int(input("Ingresa el numero de tarea completada "))
    list_tasks(tasks)
    tasks[numero - 1]["done"] = True
    return tasks


def delete_tasks(tasks):
    numero = int(input("Ingresa el numero de tarea que quieres eliminar "))
    list_tasks(tasks)
    tasks.pop(numero-1)
    return tasks


tasks = []
print("0.- Ver opciones \n 1.- Agregar Tarea \n 2.- Borrar Tarea \n 3.- Listar Tareas \n 4.- Marcar como completadas \n 5.- Salir \n")
while True:
    opcion = int(input())
    if opcion == 0:
        print(" 0.- Ver opciones \n 1.- Agregar Tarea \n 2.- Borrar Tarea \n 3.- Listar Tareas \n 4.- Marcar como completadas \n 5.- Salir \n")
    elif opcion == 1:
        add_task(tasks)
    elif opcion == 2:
        delete_tasks(tasks)
    elif opcion == 3:
        list_tasks(tasks)
    elif opcion == 4:
        complete_task(tasks)
    elif opcion == 5:
        break
