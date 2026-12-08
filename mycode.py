# mycode.py — version initiale (contient des défauts à trouver)


def division(a, b):
    """Divise a par b et retourne le résultat.
    Gère la division par zéro et valide les types numériques.
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Les arguments doivent être des entiers ou des floats.")
    if b == 0:
        raise ValueError("La division par zéro n'est pas autorisée.")
    return a / b


def factorielle(n):
    """Calcule la factorielle de n (récursif).
    Gère les entiers négatifs et valide le type.
    """
    if not isinstance(n, int):
        raise TypeError("L'argument doit être un entier.")
    if n < 0:
        raise ValueError("La factorielle n'est pas définie pour les nombres négatifs.")
    if n == 0:
        return 1
    return n * factorielle(n - 1)
