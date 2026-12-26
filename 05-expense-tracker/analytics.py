def total_spent(expenses):
    suma = 0.0
    for expense in expenses:
        suma += float(expense["monto"])
    return suma


def spent_by_category(expenses):
    totales = {}
    for expense in expenses:
        monto = float(expense["monto"])
        categoria = expense["categoria"]
        if categoria in totales:
            totales[categoria] += monto
        else:
            totales[categoria] = monto
    return totales
