import json


def load_tasks():
    try:
        with open("tasks.json", "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except (FileNotFoundError, json.JSONDecodeError):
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
    if not tasks:
        print("Lista vacia ")
        return
    list_tasks(tasks)
    while True:
        try:
            numero = int(input("Ingresa el numero de tarea completada "))
            if len(tasks) >= numero and numero >= 1:
                tasks[numero - 1]["done"] = True
                return tasks
            else:
                print("Ingresa un número valido ")
        except ValueError:
            print("Ingresa un número valido ")


def delete_tasks(tasks):
    if not tasks:
        print("Lista vacia ")
        return []
    list_tasks(tasks)
    while True:
        try:
            numero = int(
                input("Ingresa el numero de tarea que quieres eliminar "))
            if len(tasks) >= numero and numero >= 1:
                tasks.pop(numero-1)
                return tasks
            else:
                print("Ingresa un número valido: ")
        except ValueError:
            print("Ingresa un número válido")


def print_options():
    print("0.- Ver opciones \n 1.- Agregar Tarea \n 2.- Borrar Tarea \n 3.- Listar Tareas \n 4.- Marcar como completadas \n 5.- Salir \n")


def try_input():
    while True:
        try:
            opcion = int(input())
            return opcion
        except ValueError:
            print("Ingresa un número válido: ")
            print_options()


tasks = load_tasks()

print_options()
while True:
    opcion = try_input()
    if opcion == 0:
        print_options()
    elif opcion == 1:
        add_task(tasks)
        save_tasks()
        print_options()
    elif opcion == 2:
        delete_tasks(tasks)
        save_tasks()
        print_options()
    elif opcion == 3:
        list_tasks(tasks)
        print_options()
    elif opcion == 4:
        complete_task(tasks)
        save_tasks()
        print_options()
    elif opcion == 5:
        break
    else:
        print("Ingresa un número valido: ")
        print_options()
