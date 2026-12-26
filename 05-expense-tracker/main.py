from storage import save_expenses, load_expenses
from analytics import total_spent, spent_by_category

while True:
    try:
        numero = int(input("Ingresa un numero: "))
        if numero == 1:
            fecha = (input("Ingresa una fecha: "))
            categoria = input("Ingresa una categoria: ")
            monto = float(input("Ingresa un monto: "))
            descripcion = input("Ingresa una descripcion: ")
            temporal = {"fecha": fecha, "categoria": categoria,
                        "monto": monto, "descripcion": descripcion}
            save_expenses(temporal)
        elif numero == 2:
            print(f"Total gastado: ${total_spent(load_expenses()):.2f}")
        elif numero == 3:
            gastos = load_expenses()
            print(spent_by_category(gastos))
        else:
            break
    except ValueError:
        print("Ingresa un número o contenido válido. Comenzando de nuevo... ")
