"""Lab 10 – Zadanie 2 (★): Aplikacja korzystająca z własnego pakietu.

Zaimportuj funkcje z pakietu geometria (spróbuj różnych stylów importu!):
    import geometria
    from geometria import plaskie
    from geometria.plaskie import circle_area
"""


def total_area(shapes):
    """Suma pól figur z listy krotek:
        ("koło", r)
        ("prostokąt", a, b)
        ("trójkąt", a, b, c)
    Nieznane figury pomija.
    """

    import geometria
    from geometria import plaskie
    from geometria.plaskie import circle_area
    suma = 0.0

    for figura in shapes:
        nazwa = figura[0]

        if nazwa == "koło":
            r = figura[1]
            suma += circle_area(r)
        elif nazwa == "prostokąt":
            a = figura[1]
            b = figura[2]
            suma += plaskie.rectangle_area(a, b)
        elif nazwa == "trójkąt":
            a = figura[1]
            b = figura[2]
            c = figura[3]
            pole = geometria.triangle_area(a, b, c)
            if pole is not None:
                suma += pole

    return suma

if __name__ == "__main__":
    print(f"{total_area([('koło', 1), ('prostokąt', 2, 3)]):.2f}")
