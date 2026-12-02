def gesamtpreis(geschenke):
    return sum(geschenke.values())


def teuerstes(geschenke):
    if not geschenke:
        return None
    return max(geschenke, key=geschenke.get)


def mit_rabatt(geschenke, prozent):
    return {name: round(preis * (1 - prozent / 100), 2) for name, preis in geschenke.items()}


def haeufigkeit(woerter):
    zaehler = {}
    for wort in woerter:
        zaehler[wort] = zaehler.get(wort, 0) + 1
    return zaehler


def guenstiger_als(geschenke, grenze):
    return sorted(name for name, preis in geschenke.items() if preis < grenze)
