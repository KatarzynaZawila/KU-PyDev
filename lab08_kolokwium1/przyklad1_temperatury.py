# Kolokwium I – PRZYKŁAD 1 (skrypt): Statystyka temperatur
#
# Program wczytuje temperatury (float), każdą w osobnej linii, do pustej linii.
# Wypisuje DOKŁADNIE:
#     Min: -2.5
#     Max: 5.5
#     Średnia: 1.00
#     Dni z mrozem: 2          <- temperatury < 0
# Jeśli nie podano żadnej temperatury: "Brak danych"

# TODO: Twój kod poniżej

temperatury = []

while True:
    linia = input()
    if linia == "":
        break
    temp = float(linia)
    temperatury.append(temp)

if len(temperatury) == 0:
    print("Brak danych")
else:
    minimum = min(temperatury)
    maksimum = max(temperatury)
    srednia = sum(temperatury) / len(temperatury)

    dni_z_mrozem = 0
    for t in temperatury:
        if t < 0:
            dni_z_mrozem += 1

    print(f"Min: {minimum}")
    print(f"Max: {maksimum}")
    print(f"Średnia: {srednia:.2f}")
    print(f"Dni z mrozem: {dni_z_mrozem}")
