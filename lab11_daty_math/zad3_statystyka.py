"""Lab 11 – Zadanie 3 (★): Statystyka opisowa z modułem math.

Napisz funkcje SAMODZIELNIE (bez modułu statistics) – testy porównają je ze statistics.
"""
import math


def mean(values):
    """Średnia arytmetyczna."""
    return sum(values) / len(values)


def median(values):
    """Mediana: środkowy element posortowanych danych, a dla parzystej liczby – średnia dwóch środkowych.

    NIE zmieniaj listy wejściowej (użyj sorted, nie sort).
    """
    data = sorted(values)
    n = len(data)
    mid = n // 2
    if n % 2 == 1:
        return data[mid]
    else:
        return (data[mid - 1] + data[mid]) / 2


def std_dev(values):
    """Odchylenie standardowe z PRÓBY:  sqrt( Σ(x - średnia)² / (n - 1) ).  Użyj math.sqrt."""
    avg = mean(values)
    n = len(values)
    total = sum((x - avg) ** 2 for x in values)
    return math.sqrt(total / (n - 1))