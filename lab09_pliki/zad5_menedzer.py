"""Lab 09 – Zadanie 5 (☆, dodatkowe): Menedżer plików (pathlib)."""
from pathlib import Path


def find_by_extension(folder, extension):
    """Posortowana lista NAZW plików z danym rozszerzeniem (bez względu na wielkość liter).

    Wskazówki: Path(folder).iterdir(), p.is_file(), p.suffix.lower(), p.name
    """
    if not extension.startswith("."):
        extension = "." + extension
    extension = extension.lower()


    wynik = []
    for p in Path(folder).iterdir():
        if p.is_file() and p.suffix.lower() == extension:
            wynik.append(p.name)

    return sorted(wynik)


def organize(folder):
    """Przenosi pliki do podfolderów nazwanych od rozszerzenia (małymi literami, bez kropki).

    Pliki bez rozszerzenia trafiają do folderu "inne".
    Zwraca słownik: nazwa_podfolderu -> liczba przeniesionych plików.
    Wskazówki: (folder / "txt").mkdir(exist_ok=True), p.rename(nowa_ścieżka)
    """
    sciezka_folderu = Path(folder)
    statystyki = {}

    for p in sciezka_folderu.iterdir():
        if p.is_file():
            if p.suffix == "":
                nazwa_podfolderu = "inne"
            else:
                nazwa_podfolderu = p.suffix[1:].lower()

            podfolder = sciezka_folderu / nazwa_podfolderu
            podfolder.mkdir(exist_ok=True)

            p.rename(podfolder / p.name)

            if nazwa_podfolderu in statystyki:
                statystyki[nazwa_podfolderu] += 1
            else:
                statystyki[nazwa_podfolderu] = 1

    return statystyki