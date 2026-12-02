def sicher_int(text, standard=0):
    try:
        return int(text)
    except ValueError:
        return standard


def sicher_teilen(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None


def preis_parsen(text):
    bereinigt = text.replace("€", "").strip().replace(",", ".")
    try:
        return float(bereinigt)
    except ValueError:
        raise ValueError(f"Ungültiger Preis: {text}") from None


def pruefe_alter(alter):
    if alter < 0 or alter > 150:
        raise ValueError(f"Ungültiges Alter: {alter}")
    return alter


def hole(liste, index, standard=None):
    try:
        return liste[index]
    except IndexError:
        return standard
