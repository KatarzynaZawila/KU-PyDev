---
marp: true
theme: warsawiq
paginate: true
header: "Podstawy programowania w języku Python I · Certyfikat (dla chętnych)"
footer: "dr inż. Karol Chlasta · WarsawIQ · Akademia Leona Koźmińskiego · grudzień 2026"
style: |
  section pre { font-size: 19px; }
---

<!-- _class: tytul -->

<p class="eyebrow">Akademia Leona Koźmińskiego · Informatyka, I rok · materiał dla chętnych</p>

# Droga do certyfikatu
## Python Developer Associate (DataCamp)
**dr inż. Karol Chlasta** · WarsawIQ

Repozytorium kursu: [github.com/KarolChlasta/KU-PyDev](https://github.com/KarolChlasta/KU-PyDev)

---

# Dla kogo i po co

- Materiał **dla chętnych**: przygotowanie do certyfikatu branżowego DataCamp *Python Developer Associate*
- Zakres egzaminów jest **szerszy niż laby**: programowanie obiektowe, pandas, wiersz poleceń Linux, dekoratory, wyrażenia regularne, praca z narzędziami AI
- Laby dają fundament. Ten zestaw pokazuje **resztę w pigułce** i przy każdym temacie wskazuje kurs DataCamp do przerobienia
- Kursy: **DataCamp Classroom** – zaproszenie od prowadzącego na adres uczelniany
- Certyfikat możesz dodać do CV i profilu na LinkedIn

---

# Jak wygląda certyfikacja

| Krok | Co | Zasady |
|---|---|---|
| 1 | Przygotowanie | ścieżka *Associate Python Developer* (8 kursów, ok. 32 h) |
| 2 | Rejestracja | od tej chwili masz **30 dni** na oba egzaminy |
| 3 | Egzamin z limitem czasu **PDEVA101** | **2 h**, 2 podejścia |
| 4 | Egzamin praktyczny **PDEVA501P** | zadanie z realnego scenariusza, 2 podejścia |

- Dwa nieudane podejścia → proces **zaczyna się od nowa** (po 14 dniach przerwy)
- Rejestruj się dopiero, gdy ścieżka jest przerobiona, a próbna **skill assessment** zdana

---

# Mapa kompetencji (1/2): Python

| Kompetencja (PDEVA101) | Na labach | Kurs DataCamp |
|---|---|---|
| 1.1 składnia, napisy, kolekcje | ✅ laby 01–06 | Introduction to Python for Developers |
| 1.2 funkcje, `lambda`, docstringi | ✅ funkcje | Intermediate Python for Developers |
| 1.2 comprehensions, iteratory, generatory | ❌ | Python Toolbox |
| 1.3 `os`, `Counter`, `defaultdict`, dataclasses | ❌ | Intermediate Python…, Data Types in Python |
| 1.3 daty: `datetime`, `timedelta`, `dateutil` | ✅ bez `dateutil` | Working with Dates and Times in Python |
| 1.3 wyrażenia regularne | ❌ | Regular Expressions in Python |
| 1.4 `with`, wyjątki, dekoratory | ✅ bez dekoratorów | części ścieżki o dekoratorach i menedżerach kontekstu |

---

# Mapa kompetencji (2/2): reszta

| Kompetencja (PDEVA101) | Na labach | Kurs DataCamp |
|---|---|---|
| 2.1 klasy, dziedziczenie, metody dunder | ❌ | Introduction to OOP in Python |
| 2.2 czytanie kodu, tracebacki, debugger | ✅ bez debuggera | Intermediate Python for Developers |
| 2.3 pandas: `read_csv`, DataFrame | ❌ | Intermediate Python…, Python Toolbox |
| 2.4 narzędzia AI | ✅ bloki AI (laby 07, 13, 14) | ścieżka *AI for Software Engineering* |
| 3.1–3.2 Linux, skrypty powłoki | ❌ | Introduction to Shell |

- ❌ = tematy, które w tym zestawie mają własne slajdy

---

<!-- _class: sekcja -->

# Część I
## Python poza labami

---

# Comprehensions: lista w jednej linii

```python
grades = [5, 3, 4.5, 2, 4]

passed = []                                    # pętla, którą już znasz
for g in grades:
    if g >= 3:
        passed.append(g)

passed = [g for g in grades if g >= 3]         # to samo: [5, 3, 4.5, 4]
labels = ["zal" if g >= 3 else "nzal" for g in grades]
squares = {n: n ** 2 for n in range(1, 4)}     # słownik: {1: 1, 2: 4, 3: 9}
lengths = {len(w) for w in ["kot", "pies", "ul"]}   # zbiór: {2, 3, 4}
```

- `if` **na końcu** filtruje, `if … else` **na początku** zamienia każdy element
- Więcej niż dwa poziomy zagnieżdżenia? Wróć do zwykłej pętli

---

# Iteratory: `iter`, `next`, `enumerate`, `zip`

```python
names = ["Ala", "Ola", "Jan"]
it = iter(names)          # tak działa każda pętla for „pod spodem”
next(it)                  # 'Ala'
next(it)                  # 'Ola' … po ostatnim elemencie: StopIteration

for i, name in enumerate(names, start=1):
    print(i, name)        # 1 Ala, 2 Ola, 3 Jan

grades = [5, 4, 3]
list(zip(names, grades))  # [('Ala', 5), ('Ola', 4), ('Jan', 3)]
dict(zip(names, grades))  # {'Ala': 5, 'Ola': 4, 'Jan': 3}
```

- **Iterable** (lista, napis, plik) da się przejść pętlą; **iterator** pamięta pozycję i zużywa się raz
- `zip` kończy na **najkrótszej** sekwencji

---

# Generatory i `yield`

```python
total = sum(x * x for x in range(1_000_000))   # () zamiast []: bez listy w pamięci

def countdown(n):
    while n > 0:
        yield n          # oddaje wartość i „zamraża” funkcję do następnego next()
        n -= 1

gen = countdown(3)       # nic się jeszcze nie wykonało
next(gen)                # 3
list(gen)                # [2, 1]
list(gen)                # [] – generator już się zużył
```

- Generator liczy wartości **na żądanie** – przydaje się przy dużych plikach i strumieniach danych
- Funkcja z `yield` nie zwraca wyniku od razu, tylko **obiekt generatora**

---

# `collections`: `Counter` i `defaultdict`

```python
from collections import Counter, defaultdict

words = "to jest to co to jest".split()
counts = Counter(words)
counts["to"]                 # 3
counts.most_common(2)        # [('to', 3), ('jest', 2)]
counts["nie_ma"]             # 0 – zamiast KeyError

by_letter = defaultdict(list)          # brakujący klucz → nowa pusta lista
for name in ["Ala", "Adam", "Ola"]:
    by_letter[name[0]].append(name)
dict(by_letter)              # {'A': ['Ala', 'Adam'], 'O': ['Ola']}
```

- `defaultdict(int)` liczy, `defaultdict(list)` grupuje – bez `if klucz not in słownik`

---

# `dataclasses`: klasa na dane bez pisania `__init__`

```python
from dataclasses import dataclass, field

@dataclass
class Student:
    name: str
    grades: list[float] = field(default_factory=list)   # nie: = []

    def average(self):
        return sum(self.grades) / len(self.grades) if self.grades else 0.0

s = Student("Ala", [5, 4])
print(s)                  # Student(name='Ala', grades=[5, 4])
s.average()               # 4.5
s == Student("Ala", [5, 4])           # True – porównuje pola
```

- `@dataclass` generuje `__init__`, `__repr__` i `__eq__`; typów pól Python **nie sprawdza**

---

# Moduł `os`: pliki, foldery, środowisko

```python
import os

os.getcwd()                              # bieżący folder (working directory)
os.listdir(".")                          # lista plików i folderów
path = os.path.join("dane", "oceny.csv") # 'dane/oceny.csv' (Windows: dane\oceny.csv)
os.path.exists(path)                     # True albo False
os.path.splitext("raport.txt")           # ('raport', '.txt')
os.makedirs("wyniki", exist_ok=True)     # nowy folder, bez błędu, gdy już jest
os.rename("stary.txt", "nowy.txt")       # zmiana nazwy pliku
os.environ.get("HOME", "brak")           # zmienna środowiskowa z wartością domyślną
```

- Ścieżki składaj przez `os.path.join` – zadziała na Windows, macOS i Linux
- Nowocześniejsza alternatywa: `pathlib.Path` (`Path("dane") / "oceny.csv"`)

---

# Daty: `timedelta` i `dateutil`

```python
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta   # pip install python-dateutil
from dateutil import parser, tz

start = datetime(2026, 1, 31)
start + timedelta(days=30)           # 2026-03-02 – dokładnie 30 dni
start + relativedelta(months=1)      # 2026-02-28 – „miesiąc później”
parser.parse("1 Dec 2026 8:30")      # 2026-12-01 08:30 – bez podawania formatu
warsaw = datetime(2026, 12, 1, 8, 30, tzinfo=tz.gettz("Europe/Warsaw"))
warsaw.utcoffset()                   # 1:00:00 – czas zimowy (CET)
```

- `timedelta` zna dni, godziny i sekundy, ale **nie zna miesięcy** – do tego `relativedelta`
- `dateutil` to pakiet **zewnętrzny**; instaluje się też razem z pandas

---

# Wyrażenia regularne: wzorce w tekście

```python
import re

text = "Zamówienie 1234 z 15.01.2027, kontakt: ala@example.com"
re.findall(r"\d+", text)                   # ['1234', '15', '01', '2027']
re.search(r"[\w.]+@[\w.]+", text).group()  # 'ala@example.com'
re.sub(r"\d", "#", "PIN 1234")             # 'PIN ####'
re.fullmatch(r"\d{2}-\d{3}", "00-950")     # dopasowanie → poprawny kod pocztowy
```

| Wzorzec | Znaczy | Wzorzec | Znaczy |
|---|---|---|---|
| `\d` · `\w` · `\s` | cyfra · litera/cyfra/`_` · biały znak | `+` · `*` · `?` | 1+ · 0+ · 0 lub 1 raz |
| `.` | dowolny znak | `{2,4}` | od 2 do 4 razy |
| `[a-z]` | jeden znak ze zbioru | `^` · `$` | początek · koniec tekstu |

---

# Wyrażenia regularne: grupy i zamiana

```python
pattern = r"(\d{2})\.(\d{2})\.(\d{4})"          # dzień.miesiąc.rok
m = re.search(pattern, "Spotkanie: 15.01.2027")
m.group(0)                                       # '15.01.2027' – całe dopasowanie
m.groups()                                       # ('15', '01', '2027')
re.sub(pattern, r"\3-\2-\1", "15.01.2027")      # '2027-01-15' – nowa kolejność

m = re.search(r"(?P<day>\d{2})\.(?P<month>\d{2})", "15.01")
m["day"], m["month"]                             # ('15', '01') – grupy nazwane
re.split(r"[,;]\s*", "Ala, Ola;Jan")             # ['Ala', 'Ola', 'Jan']
```

- Pisz wzorce jako **surowe napisy** `r"..."`: w zwykłym napisie `"\b"` to znak backspace, a `"\d"` daje ostrzeżenie
- `search` szuka w całym tekście, `match` tylko od początku, `fullmatch` sprawdza cały napis

---

# Dekoratory: funkcja, która opakowuje funkcję

```python
def shout(func):                       # przyjmuje funkcję…
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result.upper()
    return wrapper                     # …i zwraca nową funkcję

@shout                                 # to samo co: greet = shout(greet)
def greet(name):
    return f"Cześć, {name}!"

greet("Ala")                           # 'CZEŚĆ, ALA!'
```

- Funkcje to obiekty: można je przekazać jako argument i zwrócić (lab 07)
- `*args, **kwargs` przekazują dowolne argumenty dalej

---

# Dekoratory z biblioteki standardowej

```python
from functools import lru_cache

@lru_cache(maxsize=None)          # zapamiętuje wyniki dla argumentów
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)
fib(100)                          # 354224848179261915075 – natychmiast
```

| Dekorator | Do czego |
|---|---|
| `@functools.lru_cache`, `@functools.cache` | pamięć podręczna wyników |
| `@functools.wraps` | we własnym dekoratorze: zachowuje nazwę i docstring |
| `@property`, `@staticmethod`, `@classmethod`, `@dataclass` | klasy |
| `@contextlib.contextmanager` | menedżer kontekstu z generatora |

---

# Własny menedżer kontekstu

```python
import time
from contextlib import contextmanager

@contextmanager
def stopwatch(label):
    start = time.perf_counter()        # przygotowanie (jak __enter__)
    try:
        yield                          # tu wykonuje się blok with
    finally:                           # sprzątanie (jak __exit__), także po błędzie
        print(f"{label}: {time.perf_counter() - start:.3f} s")

with stopwatch("sortowanie"):
    data = sorted(range(1_000_000), reverse=True)
```

- `with open(...)` działa tak samo: plik zamyka się nawet po wyjątku

---

<!-- _class: sekcja -->

# Część II
## Programowanie obiektowe

---

# Klasa: `__init__`, atrybuty, metody

```python
class BankAccount:
    def __init__(self, owner, balance=0):    # konstruktor: tworzy obiekt
        self.owner = owner                    # atrybuty instancji
        self.balance = balance

    def deposit(self, amount):                # metoda: zachowanie obiektu
        if amount <= 0:
            raise ValueError("Kwota musi być dodatnia")
        self.balance += amount

acc = BankAccount("Ala")        # obiekt (instancja) klasy
acc.deposit(100)
acc.balance                     # 100
```

- **Klasa** to przepis, **obiekt** to konkretny egzemplarz; `self` to „ten obiekt”

---

# Dziedziczenie, nadpisywanie, `super()`

```python
class SavingsAccount(BankAccount):            # dziedziczy po BankAccount
    def __init__(self, owner, balance=0, rate=0.05):
        super().__init__(owner, balance)      # konstruktor klasy bazowej
        self.rate = rate

    def deposit(self, amount):                # nadpisanie metody bazowej…
        print(f"Wpłata {amount} na lokatę")
        super().deposit(amount)               # …z wywołaniem oryginału

    def add_interest(self):                   # nowa metoda
        self.deposit(self.balance * self.rate)

s = SavingsAccount("Ola", 1000)
s.add_interest()          # Wpłata 50.0 na lokatę → s.balance == 1050.0
```

- Obiekt klasy pochodnej **jest też** obiektem klasy bazowej: `isinstance(s, BankAccount)` → `True`

---

# Metody specjalne (dunder)

```python
class Money:
    def __init__(self, amount):
        self.amount = amount
    def __str__(self):                     # str() i print()
        return f"{self.amount:.2f} zł"
    def __add__(self, other):              # a + b
        return Money(self.amount + other.amount)
    def __lt__(self, other):               # a < b, a więc też sorted() i min()
        return self.amount < other.amount

print(Money(5) + Money(2.5))               # 7.50 zł
print(min(Money(3), Money(1)))             # 1.00 zł
```

- `__repr__` – opis dla programisty, `__str__` – tekst dla użytkownika
- Bez `__eq__` operator `==` porównuje **tożsamość**, nie kwoty

---

<!-- _class: sekcja -->

# Część III
## pandas, debugowanie, AI

---

# pandas: wczytanie i pierwszy rzut oka

```python
import pandas as pd                 # pip install pandas

df = pd.read_csv("oceny.csv")       # kolumny: student, przedmiot, ocena
df.head()                           # pierwsze 5 wierszy (tail() – ostatnie)
df.shape                            # (6, 3) – wiersze, kolumny
df.columns                          # nazwy kolumn
df.dtypes                           # typy kolumn
df.info()                           # typy i liczba braków danych (NaN)
df.describe()                       # średnia, min, max kolumn liczbowych
df["ocena"].mean()                  # 3.666…
```

- **DataFrame** to tabela, **Series** to jedna kolumna (`df["ocena"]`)
- Plik z przykładów: nagłówek `student,przedmiot,ocena` i 6 wierszy, np. `Ala,Python,5`

---

# pandas: wybieranie, filtrowanie, grupowanie

```python
df["student"]                                  # kolumna (Series)
df[["student", "ocena"]]                       # kilka kolumn (DataFrame)
df[df["ocena"] >= 4]                           # filtrowanie wierszy
df[(df["przedmiot"] == "Python") & (df["ocena"] >= 4)]   # i: &, lub: |
df.loc[0, "student"]                           # 'Ala' – wiersz 0, kolumna student
df.sort_values("ocena", ascending=False)       # sortowanie malejąco
df["punkty"] = df["ocena"] * 20                # nowa kolumna
df.groupby("przedmiot")["ocena"].mean()        # Matematyka 3.33, Python 4.0
df.to_csv("wyniki.csv", index=False)           # zapis do pliku
```

- Warunki łącz przez `&` i `|`, każdy w **nawiasach** – `and` i `or` kończą się błędem

---

# Debugowanie: debugger zamiast `print`

```python
def average(values):
    breakpoint()                  # program zatrzyma się tutaj (debugger pdb)
    return sum(values) / len(values)

average([])                       # ZeroDivisionError – sprawdźmy dlaczego
```

| Polecenie pdb | Działanie | Polecenie pdb | Działanie |
|---|---|---|---|
| `p values` | pokaż wartość | `s` | wejdź do funkcji |
| `n` | następna linia | `c` | jedź do następnego punktu |
| `l` | pokaż kod wokół | `q` | zakończ |

- **VS Code:** czerwona kropka obok numeru linii → **F5**; **F10** – następna linia, **F11** – do środka funkcji

---

# Czytanie cudzego kodu i kodu z AI

```python
def average(values):                      # podpowiedź asystenta AI
    return sum(values) / len(values)

def average(values):                      # po przeglądzie
    """Średnia z listy liczb; dla pustej listy zwraca None."""
    if not values:
        return None
    return sum(values) / len(values)
```

- **Co ma robić?** Przeczytaj, zanim uruchomisz, i nazwij intencję jednym zdaniem
- **Przypadki brzegowe:** pusta lista, zero, `None`, liczby ujemne, duże dane
- **Styl i testy:** nazwy, PEP 8, zgodność z resztą projektu; test, zanim przyjmiesz zmianę
- Wobec podpowiedzi AI masz trzy decyzje: **przyjmij, odrzuć, popraw** – i umiesz je uzasadnić

---

<!-- _class: sekcja -->

# Część IV
## Wiersz poleceń Linux

---

# Gdzie i jak się poruszać

- Terminal: na macOS i Linux jest wbudowany, na **Windows – Git Bash** (instaluje się razem z Gitem)

| Polecenie | Działanie |
|---|---|
| `pwd` | gdzie jestem |
| `ls -l` | zawartość folderu ze szczegółami |
| `cd lab05_listy_krotki` · `cd ..` · `cd ~` | wejdź · w górę · do folderu domowego |
| `mkdir wyniki` | nowy folder |
| `cp a.txt b.txt` (`cp -r` dla folderów) | kopiuj |
| `mv a.txt dane/` | przenieś albo zmień nazwę |
| `rm plik.txt` (`rm -r folder`) | usuń – **bez kosza**, nieodwracalnie |

---

# Pliki tekstowe, potoki, przekierowania

```bash
cat oceny.csv                     # cały plik
head -n 3 oceny.csv               # pierwsze 3 linie; tail -n 2 – ostatnie 2
grep "Ala" oceny.csv              # linie z „Ala”; grep -c – tylko ich liczba
cut -d , -f 1,3 oceny.csv         # kolumny 1 i 3, separator: przecinek
tail -n +2 oceny.csv | cut -d , -f 2 | sort | uniq -c    # oceny na przedmiot
grep "Python" *.csv > python.txt  # > zapisz do pliku (nadpisz), >> dopisz
ls lab0?_*/zad*.py                # wildcardy: * dowolne znaki, ? jeden znak
```

- **Potok** `|` przekazuje wynik jednego polecenia na wejście następnego
- `tail -n +2` pomija nagłówek CSV – wypisuje plik od drugiej linii

---

# Skrypt powłoki: zmienne, pętla, argumenty

```bash
#!/bin/bash
# linie.sh – liczba linii w każdym pliku podanym jako argument
echo "Skrypt $0 dostał $# plików, pierwszy: $1"
total=0                               # zmienna: bez spacji wokół =
for file in "$@"; do                  # "$@" – wszystkie argumenty
    count=$(wc -l < "$file")          # $(...) – wynik polecenia
    echo "$file: $count"
    total=$((total + count))          # $((...)) – arytmetyka
done
echo "Razem: $total"
```

```bash
bash linie.sh oceny.csv notatki.txt   # albo: chmod +x linie.sh, potem ./linie.sh …
```

---

<!-- _class: sekcja -->

# Plan nauki
## Krok po kroku

---

# Ścieżka *Associate Python Developer*

| | Kurs | Co daje |
|---|---|---|
| 1 | Introduction to Python for Developers | powtórka labów 01–06 |
| 2 | Intermediate Python for Developers | funkcje, `os`, tracebacki, pierwsze pandas |
| 3 | Python Toolbox | iteratory, comprehensions, generatory |
| 4 | Data Types in Python | `Counter`, `defaultdict`, dataclasses |
| 5 | Working with Dates and Times in Python | daty, strefy czasowe, `dateutil` |
| 6 | Regular Expressions in Python | wyrażenia regularne |
| 7 | Introduction to OOP in Python | klasy, dziedziczenie, dunder |
| 8 | Introduction to Shell | Linux, skrypty powłoki |

- Między kursami ścieżka ma części o **menedżerach kontekstu** i **dekoratorach** oraz projekty
- Kompetencja 2.4 (AI): ścieżka *AI for Software Engineering* (ok. 7 h)

---

# Zanim się zarejestrujesz

- Przerób ścieżkę **w całości** – egzamin sprawdza więcej, niż było na labach
- Rozwiąż co najmniej jedną **skill assessment** – ma ten sam format co egzamin z limitem czasu
- Przejdź **mapę kompetencji** (slajdy 4–5): każdy wiersz umiesz pokazać na przykładzie?
- Zarezerwuj czas: **2 h** na egzamin z limitem czasu i kilka godzin na praktyczny (DataCamp zaleca co najmniej 4 h)
- Od rejestracji masz **30 dni** na oba egzaminy
- Pytania: Teams albo zajęcia

---

# Linki

- Certyfikacja: [datacamp.com/certification/python-developer](https://www.datacamp.com/certification/python-developer)
- Ścieżka: [datacamp.com/tracks/associate-python-developer](https://www.datacamp.com/tracks/associate-python-developer)
- Ścieżka AI: [datacamp.com/tracks/ai-for-software-engineering](https://www.datacamp.com/tracks/ai-for-software-engineering)
- Dokumentacja Pythona: [docs.python.org/3/library](https://docs.python.org/3/library/) – `re`, `collections`, `dataclasses`, `os`, `functools`, `contextlib`
- pandas: [*10 minutes to pandas*](https://pandas.pydata.org/docs/user_guide/10min.html)
- Linux: [*The Unix Shell*](https://swcarpentry.github.io/shell-novice/) (Software Carpentry)

**Powodzenia!** 🎓
