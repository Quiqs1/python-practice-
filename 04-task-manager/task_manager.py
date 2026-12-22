import json


def load_tasks():
    try:
        with open("tasks.json", "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return []


def save_tasks():
    with open("tasks.json", "w", encoding="utf-8") as archivo:
        json.dump(tasks, archivo, indent=4, ensure_ascii=False)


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
    list_tasks(tasks)
    numero = int(input("Ingresa el numero de tarea completada "))
    tasks[numero - 1]["done"] = True
    return tasks


def delete_tasks(tasks):
    list_tasks(tasks)
    numero = int(input("Ingresa el numero de tarea que quieres eliminar "))
    tasks.pop(numero-1)
    return tasks


tasks = load_tasks()

print("0.- Ver opciones \n 1.- Agregar Tarea \n 2.- Borrar Tarea \n 3.- Listar Tareas \n 4.- Marcar como completadas \n 5.- Salir \n")
while True:
    opcion = int(input())
    if opcion == 0:
        print(" 0.- Ver opciones \n 1.- Agregar Tarea \n 2.- Borrar Tarea \n 3.- Listar Tareas \n 4.- Marcar como completadas \n 5.- Salir \n")
    elif opcion == 1:
        add_task(tasks)
        save_tasks()
    elif opcion == 2:
        delete_tasks(tasks)
        save_tasks()
    elif opcion == 3:
        list_tasks(tasks)
    elif opcion == 4:
        complete_task(tasks)
        save_tasks()
    elif opcion == 5:
        break
