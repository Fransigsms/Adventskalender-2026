from collections import Counter
from datetime import date, timedelta

WOCHENTAGE = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]


def tage_bis_weihnachten(heute):
    ziel = date(heute.year, 12, 25)
    if heute > ziel:
        ziel = date(heute.year + 1, 12, 25)
    return (ziel - heute).days


def wochentag_name(datum):
    return WOCHENTAGE[datum.weekday()]


def adventssonntage(jahr):
    tag = date(jahr, 12, 24)
    while tag.weekday() != 6:
        tag -= timedelta(days=1)
    return [tag - timedelta(days=7 * i) for i in (3, 2, 1, 0)]


def zufaelliges_geschenk(geschenke, rng):
    return rng.choice(geschenke)


def haeufigstes(liste):
    if not liste:
        return None
    return Counter(liste).most_common(1)[0][0]
