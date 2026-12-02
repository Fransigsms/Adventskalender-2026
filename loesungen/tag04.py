def kategorie(alter):
    if alter < 13:
        return "Kind"
    elif alter < 18:
        return "Jugendlich"
    return "Erwachsen"


def bescherung_text(brav):
    return "Geschenke!" if brav else "Kohle!"


def kerzen_status(n):
    if n == 0:
        return "Keine Kerze brennt"
    if n == 1:
        return "Eine Kerze brennt"
    if 2 <= n <= 4:
        return f"{n} Kerzen brennen"
    return "Zu viele Kerzen!"


def jingle_bells(n):
    if n % 15 == 0:
        return "Jingle Bells"
    if n % 3 == 0:
        return "Jingle"
    if n % 5 == 0:
        return "Bells"
    return str(n)
