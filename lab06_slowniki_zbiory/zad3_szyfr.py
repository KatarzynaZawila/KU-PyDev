# Lab 06 – Zadanie 3 (★): Szyfr słownikowy (szyfr Cezara)
#
# Zbuduj SŁOWNIK, który każdej literze a–z przypisuje literę o 3 pozycje dalej:
#     {"a": "d", "b": "e", ..., "x": "a", "y": "b", "z": "c"}
# oraz słownik odwrotny do deszyfrowania.
#
# Program wczytuje tryb ("s" – szyfruj, "d" – deszyfruj) i tekst.
# Tekst zamień na małe litery; znaki spoza a–z (spacje, cyfry, ą, ę…) przepisz bez zmian.
#     s, "Ala ma kota"   ->  dod pd nrwd
#
# Wskazówki: alfabet masz w stałej ALPHABET; indeks (i + SHIFT) % 26 „zawija” alfabet.

ALPHABET = "abcdefghijklmnopqrstuvwxyz"
SHIFT = 3

# TODO: Twój kod poniżej


szyfr = {}
deszyfr = {}

for i in range(len(ALPHABET)):
    litera = ALPHABET[i]
    nowa_litera = ALPHABET[(i + SHIFT) % 26]
    szyfr[litera] = nowa_litera
    deszyfr[nowa_litera] = litera

tryb = input()
tekst = input().lower()

wynik = ""
for znak in tekst:
    if tryb == "s":
        if znak in szyfr:
            wynik += szyfr[znak]
        else:
            wynik += znak
    elif tryb == "d":
        if znak in deszyfr:
            wynik += deszyfr[znak]
        else:
            wynik += znak

print(wynik)