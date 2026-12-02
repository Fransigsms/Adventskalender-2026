"""Kommandozeile (Musterlösung)."""
import argparse
import random
import sys

from wichtel.bericht import bericht
from wichtel.models import Kind, Person
from wichtel.runde import Wichtelrunde


def baue_parser():
    parser = argparse.ArgumentParser(prog="wichtel", description="Die Wichtel-Werkstatt")
    parser.add_argument("--datei", default="wichtel.json", help="Speicherdatei (Standard: wichtel.json)")
    sub = parser.add_subparsers(dest="befehl", required=True)

    p = sub.add_parser("person", help="Person hinzufügen")
    p.add_argument("name")
    p.add_argument("--budget", type=float)
    p.add_argument("--kind", type=int, metavar="ALTER", help="als Kind mit diesem Alter anlegen")

    g = sub.add_parser("geschenk", help="Geschenk notieren")
    g.add_argument("name")
    g.add_argument("preis", type=float)
    g.add_argument("fuer")

    a = sub.add_parser("auslosen", help="Wichtel auslosen")
    a.add_argument("--seed", type=int, help="für wiederholbare Ergebnisse")

    sub.add_parser("bericht", help="Kostenbericht anzeigen")

    w = sub.add_parser("wunsch", help="Wunsch notieren")
    w.add_argument("person")
    w.add_argument("text")

    sub.add_parser("bescherung", help="Auslosung feierlich verkünden")
    return parser


def cmd_person(args, runde):
    optionen = {} if args.budget is None else {"budget": args.budget}
    if args.kind is not None:
        person = Kind(args.name, args.kind, **optionen)
    else:
        person = Person(args.name, **optionen)
    runde.person_hinzufuegen(person)
    print(f"Person {args.name} hinzugefügt.")
    return True


def cmd_geschenk(args, runde):
    geschenk = runde.geschenk_hinzufuegen(args.name, args.preis, args.fuer)
    print(f"Geschenk {geschenk.name} ({geschenk.preis:.2f} €) für {geschenk.fuer} notiert.")
    return True


def cmd_auslosen(args, runde):
    rng = random.Random(args.seed) if args.seed is not None else None
    runde.auslosen(rng=rng)
    print("Auslosung fertig. Mit 'bescherung' wird sie verkündet!")
    return True


def cmd_bericht(args, runde):
    print(bericht(runde))
    return False


def cmd_wunsch(args, runde):
    person = runde.person(args.person)
    if person.wunsch_hinzufuegen(args.text):
        print(f"Wunsch '{args.text}' für {person.name} notiert.")
    else:
        print(f"'{args.text}' steht schon auf der Liste von {person.name}.")
    return True


def cmd_bescherung(args, runde):
    if not runde.zuordnung:
        raise ValueError("Es wurde noch nicht ausgelost.")
    print("🎄 Die Bescherung beginnt!")
    for geber in sorted(runde.zuordnung):
        empfaenger = runde.person(runde.zuordnung[geber])
        zeile = f"🎁 {geber} beschenkt {empfaenger.name}"
        if empfaenger.wuensche:
            zeile += " – Wünsche: " + ", ".join(empfaenger.wuensche)
        print(zeile)
    print("Frohe Weihnachten! 🎅")
    return False


BEFEHLE = {
    "person": cmd_person,
    "geschenk": cmd_geschenk,
    "auslosen": cmd_auslosen,
    "bericht": cmd_bericht,
    "wunsch": cmd_wunsch,
    "bescherung": cmd_bescherung,
}


def main(argv=None):
    args = baue_parser().parse_args(argv)
    try:
        runde = Wichtelrunde.laden(args.datei)
        veraendert = BEFEHLE[args.befehl](args, runde)
        if veraendert:
            runde.speichern(args.datei)
    except ValueError as fehler:
        print(f"Fehler: {fehler}", file=sys.stderr)
        return 1
    return 0
