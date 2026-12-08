# mycode.py — version initiale (contient des défauts à trouver)


def division(a, b):
    """Divise a par b et retourne le résultat.
    Gère la division par zéro et valide les types numériques.
    """
    # En Python, isinstance(True, int) est Vrai. On doit exclure explicitement les booléens.
    if isinstance(a, bool) or isinstance(b, bool):
        raise TypeError("Les arguments ne doivent pas être des booléens.")

    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Les arguments doivent être des entiers ou des floats.")

    if b == 0:
        raise ValueError("La division par zéro n'est pas autorisée.")

    return a / b


def factorielle(n):
    """Calcule la factorielle de n (itératif pour éviter la récursion infinie).
    Gère les entiers négatifs et valide le type.
    """
    if isinstance(n, bool):
        # CORRECTION : Utilisation de TypeError au lieu de ValueError pour un type invalide
        raise TypeError("L'argument ne doit pas être un booléen.")

    if not isinstance(n, int):
        # CORRECTION : Utilisation de TypeError au lieu de ValueError pour un type invalide
        raise TypeError("L'argument doit être un entier.")

    if n < 0:
        raise ValueError(
            "La factorielle n'est pas définie pour les nombres négatifs."
        )

    # Utilisation d'une approche itérative pour éviter le RecursionError sur de grands nombres
    resultat = 1
    for i in range(2, n + 1):
        resultat *= i

    return resultat
