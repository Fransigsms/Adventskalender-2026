def rest_budget(budget, preis1, preis2):
    return round(budget - preis1 - preis2, 2)


def mit_rabatt(preis, prozent):
    return round(preis * (1 - prozent / 100), 2)


def plaetzchen_verteilen(anzahl, personen):
    return divmod(anzahl, personen)


def celsius_zu_fahrenheit(c):
    return c * 9 / 5 + 32
