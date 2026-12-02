# Lab 06 – Zadanie 5 (☆, dodatkowe): Wspólni znajomi
#
# Dwie linie: znajomi pierwszej i drugiej osoby (imiona oddzielone spacjami).
# Wypisz posortowane alfabetycznie, imiona po przecinku:
#     Wspólni: Ewa, Jan                        <- część wspólna (intersection, &)
#     Wszyscy: Ala, Ewa, Jan, Ola, Piotr       <- suma (union, |)
#     Tylko pierwszej osoby: Ala, Ola          <- różnica (difference, -)
#     Tylko jednej z osób: Ala, Ola, Piotr     <- różnica symetryczna (^)

# TODO: Twój kod poniżej

osoba1 = set(input().split())

osoba2 = set(input().split())

wspolni = sorted(osoba1 & osoba2)
wszyscy = sorted(osoba1 | osoba2)

tylko_pierwsza = sorted(osoba1 - osoba2)
tylko_jedna = sorted(osoba1 ^ osoba2)

print("Wspólni:", ", ".join(wspolni))
print("Wszyscy:", ", ".join(wszyscy))

print("Tylko pierwszej osoby:", ", ".join(tylko_pierwsza))
print("Tylko jednej z osób:", ", ".join(tylko_jedna))