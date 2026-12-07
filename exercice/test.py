# test.py - fichier de code simple pour l'exercice Git/GitHub
# Auteur : Daniel Ondo Menze


def saluer(nom):
    """Retourne un message de bienvenue."""
    return f"Bonjour {nom}, bienvenue dans l'exercice Git !"


def au_revoir(nom):
    """Retourne un message d'au revoir (ajouté dans branche1)."""
    return f"Au revoir {nom}, à la prochaine !"


if __name__ == "__main__":
    print(saluer("Daniel"))
    print(au_revoir("Daniel"))
