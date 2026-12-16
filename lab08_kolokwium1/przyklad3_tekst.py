"""Kolokwium I – PRZYKŁAD 3 (algorytm): Kompresja RLE i anagramy."""


def compress(text):
    """Kodowanie długości serii (Run-Length Encoding): "aaabcc" -> "a3b1c2"."""
    if text == "":
        return ""

    wynik = ""
    aktualny_znak = text[0]
    licznik = 1

    for znak in text[1:]:
        if znak == aktualny_znak:
            licznik += 1
        else:
            wynik += aktualny_znak + str(licznik)
            aktualny_znak = znak
            licznik = 1

    wynik += aktualny_znak + str(licznik)
    return wynik

def decompress(code):
    """Odwrotność compress: "a3b1c2" -> "aaabcc". Liczba może mieć kilka cyfr: "x12"."""
    wynik = ""
    i = 0

    while i < len(code):
        znak = code[i]
        i += 1

        liczba_str = ""
        while i < len(code) and code[i].isdigit():
            liczba_str += code[i]
            i += 1

        wynik += znak * int(liczba_str)

    return wynik


def are_anagrams(first, second):
    """Czy teksty składają się z tych samych liter? Pomija wielkość liter i spacje."""
    czysty_1 = first.lower().replace(" ", "")
    czysty_2 = second.lower().replace(" ", "")
    return sorted(czysty_1) == sorted(czysty_2)
