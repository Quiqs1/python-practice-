import csv
import os

fieldnames = ["fecha", "categoria", "monto", "descripcion"]


def save_expenses(expense):
    file_exists = os.path.exists('expenses.csv')
    with open('expenses.csv', 'a', newline='', encoding='utf-8') as archive:
        writer = csv.DictWriter(archive, fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerow(expense)


def load_expenses():
    try:
        with open('expenses.csv', 'r', encoding='utf-8', newline='') as archive:
            return list(csv.DictReader(archive))
    except FileNotFoundError:
        return []
