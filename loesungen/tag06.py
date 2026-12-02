def hinzufuegen(liste, wunsch):
    if wunsch in liste:
        return False
    liste.append(wunsch)
    return True


def entfernen(liste, wunsch):
    if wunsch in liste:
        liste.remove(wunsch)
        return True
    return False


def kuerzester_und_laengster(liste):
    return min(liste, key=len), max(liste, key=len)


def jeden_zweiten(liste):
    return liste[::2]


def umgekehrt(liste):
    return liste[::-1]
