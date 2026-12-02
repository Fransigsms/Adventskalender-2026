def begruesse(name, gruss="Hallo"):
    return f"{gruss} {name}!"


def summe(*zahlen):
    total = 0
    for z in zahlen:
        total += z
    return total


def statistik(zahlen):
    if not zahlen:
        return {}
    return {
        "min": min(zahlen),
        "max": max(zahlen),
        "summe": sum(zahlen),
        "mittel": round(sum(zahlen) / len(zahlen), 2),
    }


def weihnachtskarte(an, von="dem Weihnachtsmann", *, text="Frohe Weihnachten!"):
    return f"Liebe/r {an}, {text} Herzliche Grüße von {von}"
