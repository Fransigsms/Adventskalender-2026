"""Der Bericht (Musterlösung)."""
from wichtel.budget import gesamt_kosten, kosten_pro_person, ueber_budget


def bericht(runde):
    kosten = kosten_pro_person(runde.geschenke)
    zu_teuer = set(ueber_budget(list(runde.personen.values()), runde.geschenke))
    zeilen = ["=== Wichtel-Bericht ==="]
    for name in sorted(runde.personen):
        limit = runde.personen[name].budget_limit()
        zeile = f"{name}: {kosten.get(name, 0):.2f} € von {limit:.2f} €"
        if name in zu_teuer:
            zeile += " ⚠"
        zeilen.append(zeile)
    zeilen.append(f"Gesamt: {gesamt_kosten(runde.geschenke):.2f} €")
    return "\n".join(zeilen)
