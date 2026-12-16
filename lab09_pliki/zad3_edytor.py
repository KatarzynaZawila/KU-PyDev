"""Lab 09 – Zadanie 3 (★): Prosty edytor tekstu."""


def read_text(path):
    """Zwraca całą zawartość pliku albo "" gdy plik nie istnieje."""
    try:
        with open(path, "r", encoding="utf-8") as plik:
            return plik.read()
    except FileNotFoundError:
        return ""


def append_line(path, line):
    """Dopisuje linię na końcu pliku (ze znakiem nowej linii "\\n")."""
    with open(path, "a", encoding="utf-8") as plik:
        plik.write(line + "\n")


def line_count(path):
    """Liczba linii w pliku (0 dla nieistniejącego)."""
    try:
        with open(path, "r", encoding="utf-8") as plik:
            licznik = 0
            for linia in plik:
                licznik += 1
            return licznik
    except FileNotFoundError:
        return 0


def replace_word(path, old, new):
    """Zamienia w pliku wszystkie wystąpienia tekstu old na new.

    Zapisuje plik z powrotem i zwraca liczbę dokonanych zamian.
    Wskazówka: text.count(old), text.replace(old, new)
    """
    tekst = read_text(path)
    
    liczba_zamian = tekst.count(old)
    nowy_tekst = tekst.replace(old, new)

    with open(path, "w", encoding="utf-8") as plik:
        plik.write(nowy_tekst)

    return liczba_zamian


def main():
    path = input("Plik: ")
    while True:
        command = input("[p]okaż, [d]opisz, [z]amień, [k]oniec: ").strip().lower()
        if command == "p":
            print(read_text(path))
        elif command == "d":
            append_line(path, input("Tekst: "))
        elif command == "z":
            count = replace_word(path, input("Co: "), input("Na co: "))
            print(f"Zamieniono: {count}")
        elif command == "k":
            break


if __name__ == "__main__":
    main()
