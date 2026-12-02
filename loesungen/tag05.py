def countdown(start):
    return list(range(start, 0, -1))


def summe_bis(n):
    summe = 0
    for zahl in range(1, n + 1):
        summe += zahl
    return summe


def tage_bis_verdoppelt(start, ziel):
    schritte = 0
    while start < ziel:
        start *= 2
        schritte += 1
    return schritte


def tannenbaum(hoehe):
    zeilen = []
    for i in range(1, hoehe + 1):
        zeilen.append(" " * (hoehe - i) + "*" * (2 * i - 1))
    return "\n".join(zeilen)


if __name__ == "__main__":
    print(tannenbaum(6))
