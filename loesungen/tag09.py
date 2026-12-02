def gemeinsame_wuensche(a, b):
    return sorted(set(a) & set(b))


def nur_bei_einem(a, b):
    return sorted(set(a) ^ set(b))


def anzahl_verschiedener(liste):
    return len(set(liste))


def tausche(paar):
    a, b = paar
    return b, a


def paare_bilden(namen, geschenke):
    return list(zip(namen, geschenke))
