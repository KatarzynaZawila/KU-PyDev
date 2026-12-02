# Lab 06 – Zadanie 1 (★): Książka adresowa
#
# Kontakty trzymaj w SŁOWNIKU: imię -> numer telefonu.
#
# Polecenia (każde w osobnej linii):
#     dodaj <imię> <telefon>  – dodaje albo nadpisuje kontakt, "Zapisano <imię>"
#     szukaj <imię>           – wypisuje numer albo "Brak kontaktu"
#     usuń <imię>             – usuwa kontakt albo "Brak kontaktu"
#     lista                   – wszystkie kontakty ALFABETYCZNIE, każdy w linii:  Adam: 500600700
#     koniec
#
# Wskazówki: contacts.get(name), del contacts[name], sorted(contacts.items())

contacts = {}

# TODO: Twój kod poniżej



while True:
    linia = input().split()
    if len(linia) == 0:
        continue

    polecenie = linia[0]

    if polecenie == "koniec":
        break
    elif polecenie == "dodaj":
        imie = linia[1]
        numer = linia[2]
        contacts[imie] = numer
        print(f"Zapisano {imie}")
    elif polecenie == "szukaj":
        imie = linia[1]
        if imie in contacts:
            print(contacts[imie])
        else:
            print("Brak kontaktu")
    elif polecenie == "usuń":
        imie = linia[1]
        if imie in contacts:
            del contacts[imie]
        else:
            print("Brak kontaktu")
    elif polecenie == "lista":
        for imie, numer in sorted(contacts.items()):
            print(f"{imie}: {numer}")
