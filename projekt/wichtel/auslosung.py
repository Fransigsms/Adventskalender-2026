"""Wichtel-Auslosung (Tag 18)."""
import random


def auslosen(namen, ausnahmen=None, rng=None):
    """Lose aus: Jede Person beschenkt genau eine andere – niemand sich selbst.

    namen:     Liste eindeutiger Namen
    ausnahmen: optionale Paare (geber, empfaenger), die NICHT vorkommen dürfen
    rng:       optionaler random.Random (für wiederholbare Tests)
    Rückgabe:  Dict {geber: empfaenger}
    Fehler:    ValueError bei < 2 Namen, doppelten Namen oder wenn keine Lösung existiert.
    """
    # TODO (Tag 18)
    raise NotImplementedError
