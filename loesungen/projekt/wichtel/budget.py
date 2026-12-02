"""Budget-Berechnungen (Musterlösung)."""


def gesamt_kosten(geschenke):
    return sum(g.preis for g in geschenke)


def kosten_pro_person(geschenke):
    kosten = {}
    for g in geschenke:
        kosten[g.fuer] = kosten.get(g.fuer, 0) + g.preis
    return kosten


def ueber_budget(personen, geschenke):
    kosten = kosten_pro_person(geschenke)
    return sorted(p.name for p in personen if kosten.get(p.name, 0) > p.budget_limit())
