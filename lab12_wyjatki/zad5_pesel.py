"""Lab 12 – Zadanie 5 (☆, dodatkowe): Walidator numeru PESEL z hierarchią wyjątków.

PESEL: RRMMDDPPPPK
  - cyfra kontrolna K = (10 - (Σ cyfra_i · waga_i) mod 10) mod 10, wagi 1,3,7,9,1,3,7,9,1,3
  - miesiąc koduje stulecie: 1–12 -> 1900, 21–32 -> 2000, 41–52 -> 2100, 61–72 -> 2200, 81–92 -> 1800
  - 10. cyfra: parzysta -> kobieta ("K"), nieparzysta -> mężczyzna ("M")
"""
from datetime import date

WEIGHTS = [1, 3, 7, 9, 1, 3, 7, 9, 1, 3]


class PeselError(ValueError):
    """Bazowy wyjątek dla błędnego numeru PESEL."""


# TODO: zdefiniuj PeselLengthError, PeselDigitsError, PeselChecksumError dziedziczące po PeselError
class PeselError(ValueError):
    """Bazowy wyjątek dla błędnego numeru PESEL."""


class PeselLengthError(PeselError):
    pass


class PeselDigitsError(PeselError):
    pass


class PeselChecksumError(PeselError):
    pass


def validate(pesel):
    """Zwraca True albo zgłasza odpowiedni wyjątek (długość, cyfry, suma kontrolna)."""
    if len(pesel) != 11:
        raise PeselLengthError("PESEL musi mieć dokładnie 11 znaków")
    if not pesel.isdigit():
        raise PeselDigitsError("PESEL musi składać się wyłącznie z cyfr")
    checksum = sum(int(d) * w for d, w in zip(pesel[:10], WEIGHTS))
    control = (10 - (checksum % 10)) % 10
    if control != int(pesel[10]):
        raise PeselChecksumError("Błędna suma kontrolna numeru PESEL")

    return True

def birth_date(pesel):
    """Data urodzenia zakodowana w numerze."""
    validate(pesel)
    year = int(pesel[0:2])
    month = int(pesel[2:4])
    day = int(pesel[4:6])

    if 1 <= month <= 12:
        year += 1900
    elif 21 <= month <= 32:
        year += 2000
        month -= 20
    elif 41 <= month <= 52:
        year += 2100
        month -= 40
    elif 61 <= month <= 72:
        year += 2200
        month -= 60
    elif 81 <= month <= 92:
        year += 1800
        month -= 80
    else:
        raise PeselError("Nieprawidłowy miesiąc w numerze PESEL")

    return date(year, month, day)


def sex(pesel):
    """ "K" albo "M"."""
    validate(pesel)
    return "K" if int(pesel[9]) % 2 == 0 else "M"
