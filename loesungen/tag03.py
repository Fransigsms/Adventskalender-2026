def titel(name):
    return f"=== Wunschzettel von {name} ==="


def initialen(voller_name):
    return "".join(teil[0] for teil in voller_name.split()).upper()


def ist_weihnachtlich(text):
    return "weihnacht" in text.lower()


def bereinige(text):
    return " ".join(text.split()).title()
