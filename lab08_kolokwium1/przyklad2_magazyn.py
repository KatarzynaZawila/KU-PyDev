"""Kolokwium I – PRZYKŁAD 2 (funkcje): Stan magazynu.

Stan magazynu to słownik: nazwa produktu -> liczba sztuk.
Funkcje zmieniają przekazany słownik (nie tworzą nowego).
"""


def add_stock(inventory, item, quantity):
    """Dodaje quantity sztuk produktu (nowy produkt też)."""
    if item in inventory:
        inventory[item] += quantity
    else:
        inventory[item] = quantity


def remove_stock(inventory, item, quantity):
    """Zdejmuje quantity sztuk. Zwraca True, gdy się udało.

    Zwraca False (i NIC nie zmienia), gdy produktu brak albo jest go za mało.
    Gdy stan spada do 0 – usuń produkt ze słownika.
    """
    if item not in inventory or inventory[item] < quantity:
        return False

    inventory[item] -= quantity
    if inventory[item] == 0:
        del inventory[item]

    return True


def low_stock(inventory, threshold):
    """Zwraca posortowaną alfabetycznie listę produktów, których jest MNIEJ niż threshold."""
    wynik = []
    for item, quantity in inventory.items():
        if quantity < threshold:
            wynik.append(item)
    return sorted(wynik)
