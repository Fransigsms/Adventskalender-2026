# 🕯️ Tag 19 – Budget & eigene Tests schreiben

⏱️ ca. 30 Minuten · Vorwissen: Tag 1–18

## Heute lernst du
- Wie du mit **pytest** Tests liest und **selbst schreibst**
- Warum Tests Mut zum Ändern machen
- `Arrange – Act – Assert`: Aufbau eines Tests

## Die Lektion
Ein Test ist eine Funktion, deren Name mit `test_` beginnt und die mit `assert` etwas behauptet:
```python
def test_rabatt_zehn_prozent():
    # Arrange: Ausgangslage
    preis = 80
    # Act: die Funktion ausführen
    ergebnis = mit_rabatt(preis, 10)
    # Assert: Erwartung prüfen
    assert ergebnis == 72
```
Gute Tests:
- prüfen **eine Sache** und haben einen sprechenden Namen
- decken **Randfälle** ab: leere Liste, 0, genau am Limit, ungültige Eingabe
- erwarten Fehler mit `with pytest.raises(ValueError): ...`

Ab jetzt weißt du, wie die Tests der letzten Tage aufgebaut waren – schau in `projekt/tests/` hinein!

## Deine Aufgabe
**Teil 1 – `projekt/wichtel/budget.py`:**
1. `gesamt_kosten(geschenke)` – Summe aller `Geschenk.preis`.
2. `kosten_pro_person(geschenke)` – Dict `{empfaenger: summe}` (nur Personen mit Geschenken).
3. `ueber_budget(personen, geschenke)` – **sortierte** Liste der Namen, deren Geschenke **mehr** kosten als `person.budget_limit()`. (Genau am Limit ist erlaubt. Hier siehst du, wie nützlich `budget_limit()` aus Tag 17 ist – `Kind` wird automatisch strenger geprüft!)

**Teil 2 – deine eigenen Tests:**
Öffne `projekt/tests/test_tag19_eigene.py` und schreibe **mindestens 3 Testfunktionen mit `assert`** für deine Budget-Funktionen. Denke an Randfälle! Der offizielle Test prüft, dass sie existieren.

## Prüfen
```bash
python kalender.py test 19
```
(führt die offiziellen *und* deine Tests aus)

## Bonus
Teste absichtlich einen Fehler: Ändere `>` in `ueber_budget` zu `>=` – welcher Test schlägt fehl? Genau dafür sind Tests da. 🛡️
