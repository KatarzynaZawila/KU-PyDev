"""Lab 09 – Zadanie 2 (★): Suma liczb z pliku tekstowego."""


def sum_numbers(path):
    """Sumuje liczby zapisane po jednej w linii.

    Puste linie pomija bez liczenia. Linie, których nie da się zamienić na float
    (np. "abc", "4,5"), pomija i LICZY jako pominięte.
    Zwraca krotkę (suma, liczba_pominiętych), np. (9.5, 2).

    Wskazówka:
        try:
            value = float(line)
        except ValueError:
            skipped += 1
    """
    total = 0.0
    skipped = 0

    with open(path, "r", encoding="utf-8") as plik:
        for line in plik:
            line = line.strip()
            if line == "":
                continue
            try:
                value = float(line)
                total += value
            except ValueError:
                skipped += 1

    return (total, skipped)
