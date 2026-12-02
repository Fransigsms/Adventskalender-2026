"""Wichtel-Auslosung (Musterlösung)."""
import random


def auslosen(namen, ausnahmen=None, rng=None):
    namen = list(namen)
    if len(namen) < 2:
        raise ValueError("Für eine Auslosung braucht man mindestens 2 Personen.")
    if len(set(namen)) != len(namen):
        raise ValueError("Die Namen müssen eindeutig sein.")
    verboten = set(ausnahmen or [])
    rng = rng or random.Random()

    for _ in range(1000):
        empfaenger = namen[:]
        rng.shuffle(empfaenger)
        if all(g != e and (g, e) not in verboten for g, e in zip(namen, empfaenger)):
            return dict(zip(namen, empfaenger))
    raise ValueError("Keine gültige Auslosung gefunden (zu viele Ausnahmen?).")
