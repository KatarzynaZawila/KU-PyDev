"""Lab 07 – Zadanie 2 (★): Funkcje przetwarzające napisy."""

VOWELS = "aąeęioóuy"


def normalize_spaces(text):
    """Usuwa spacje z brzegów i zamienia wielokrotne białe znaki na jedną spację.

    >>> normalize_spaces("  Ala   ma  kota ")
    'Ala ma kota'
    Wskazówka: text.split() bez argumentu dzieli po dowolnych białych znakach.
    """
    return " ".join(text.split())


def normalize_name(text):
    """Porządkuje imię i nazwisko: zbędne spacje znikają, każde słowo z wielkiej litery.

    >>> normalize_name("  jAN   koWALski ")
    'Jan Kowalski'
    >>> normalize_name("anna-maria NOWAK")
    'Anna-Maria Nowak'
    Wskazówka: użyj normalize_spaces() i metody str.title().
    """
    return normalize_spaces(text).title()


def is_palindrome(text):
    """Czy tekst czytany wspak jest taki sam? Pomija wielkość liter i znaki niebędące literami.

    >>> is_palindrome("Kobyła ma mały bok")
    True
    Wskazówka: char.isalpha(), text[::-1]
    """
    cleaned = "".join(ch for ch in text.lower() if ch.isalpha())
    return cleaned == cleaned[::-1]


def count_vowels(text):
    """Liczy samogłoski (także polskie: ą, ę, ó, y) bez względu na wielkość liter."""
    return sum(1 for ch in text.lower() if ch in VOWELS)
