# Lab 06 – Zadanie 4 (★): Częstość słów
#
# Program wczytuje linię tekstu i liczy, ile razy wystąpiło każde słowo
# (słownik: słowo -> liczba). Wypisz słowa od NAJCZĘSTSZEGO, w formacie:
#     to: 3
#     jest: 2
#     co: 1
# Przy równej liczbie kolejność dowolna.
#
# Wskazówki:
#   - counts[word] = counts.get(word, 0) + 1
#   - sortowanie po wartości: sorted(counts.items(), key=lambda pair: pair[1], reverse=True)
#     (lambda dokładnie poznasz w labie 07 – na razie potraktuj ją jak przepis)

# TODO: Twój kod poniżej

slowa = input().split()

counts = {}
for s in slowa:
    counts[s] = counts.get(s, 0) + 1

posortowane = sorted(counts.items(), key=lambda pair: pair[1], reverse=True)

for slowo, ile in posortowane:
    print(f"{slowo}: {ile}")