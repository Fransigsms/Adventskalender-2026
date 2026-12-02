def quadrate(n):
    return [x * x for x in range(1, n + 1)]


def nur_gerade(zahlen):
    return [z for z in zahlen if z % 2 == 0]


def grossbuchstaben(woerter):
    return [w.upper() for w in woerter]


def nach_preis_sortiert(paare):
    return sorted(paare, key=lambda paar: paar[1], reverse=True)


def preise_dict(paare):
    return {name: preis for name, preis in paare}


def lange_woerter(text, minlaenge):
    return [w for w in text.split() if len(w) >= minlaenge]
