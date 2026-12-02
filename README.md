# 🎄 Python-Adventskalender 2026

**24 Türchen · 24 Python-Challenges · jeweils ca. 30 Minuten · null Vorkenntnisse nötig.**

Jeden Tag im Dezember öffnest du ein neues Türchen: eine kurze Lektion, eine Aufgabe und automatische Tests, die dir sofort sagen, ob du richtig liegst. Am 24. Dezember hast du aus „Hallo Welt“ ein eigenes Programm gebaut: die **Wichtel-Werkstatt**, eine Verwaltung für Wichteln, Wünsche, Geschenke und Budget.

```text
$ python -m wichtel bescherung
🎄 Die Bescherung beginnt!
🎁 Anna beschenkt Ben
🎁 Ben beschenkt Carla – Wünsche: Malkasten
🎁 Carla beschenkt Anna
Frohe Weihnachten! 🎅
```

## 🚀 Schnellstart

```bash
git clone https://github.com/<dein-name>/Adventskalender-2026.git
cd Adventskalender-2026
pip install -r requirements.txt     # installiert pytest
python kalender.py                  # zeigt dein heutiges Türchen
```
Keine lokale Installation? Nutze **GitHub Codespaces** (grüner *Code*-Button → *Codespaces*) – Python ist dort schon da. Eine ausführliche Anleitung zur Installation steht in [Tag 1](tage/tag01/README.md).

## 🗓️ So funktioniert es

1. Öffne die Anleitung des Tages: `tage/tagXX/README.md` (Lektion + Aufgabe).
2. Bearbeite die Aufgabe (Tag 1–14: `tage/tagXX/aufgabe.py`; Tag 15–24: Dateien in `projekt/wichtel/`).
3. Prüfe dich selbst: `python kalender.py test XX` – grün heißt geschafft ✅
4. Überblick über deinen Fortschritt: `python kalender.py status`

| Befehl | Wirkung |
|---|---|
| `python kalender.py` | Übersicht & heutiges Türchen |
| `python kalender.py tag 5` | wo finde ich Tag 5? |
| `python kalender.py test 5` | prüft deine Lösung für Tag 5 |
| `python kalender.py status` | Fortschritt aller freigeschalteten Tage |

Die Türchen werden am jeweiligen Datum „freigeschaltet“ (1.–24. Dezember 2026). Die Dateien liegen bereits im Repo – es gilt das Prinzip *Fair Play*: nicht vorspulen und nicht in `loesungen/` schummeln, bevor du es selbst versucht hast. Wer später startet, kann einfach aufholen: Zum Testen eines früheren Tages gibt es keine Sperre, zum Üben eines späteren Tages setzt du `KALENDER_HEUTE=2026-12-24` (z. B. `KALENDER_HEUTE=2026-12-24 python kalender.py status`).

## 📚 Der Plan

### Phase 1 – Grundlagen (Tag 1–14)
| Tag | Thema | Du baust |
|---|---|---|
| 1 | Hallo, Python! – `print`, Variablen, f-Strings | Begrüßungen |
| 2 | Zahlen & Rechnen | Rabatt- und Budgetrechner |
| 3 | Texte (Strings) | Wunschzettel-Formatierer |
| 4 | Entscheidungen – `if/elif/else` | „Jingle Bells“-FizzBuzz |
| 5 | Schleifen – `for`, `while` | Countdown & Tannenbaum 🎄 |
| 6 | Listen | Wunschlisten-Funktionen |
| 7 | Dictionaries | Geschenkpreise auswerten |
| 8 | Funktionen richtig nutzen | Weihnachtskarten-Generator |
| 9 | Tuples, Sets & `zip` | Wunschlisten vergleichen |
| 10 | Comprehensions & Sortieren | Preislisten sortieren |
| 11 | Fehler behandeln – `try/except` | robuste Preis-Eingabe |
| 12 | Dateien lesen & schreiben | Listen speichern |
| 13 | JSON | Daten dauerhaft ablegen |
| 14 | Module & Standardbibliothek | Adventssonntage berechnen |

### Phase 2 – Die Wichtel-Werkstatt (Tag 15–24)
| Tag | Thema | Datei |
|---|---|---|
| 15 | Klassen I – `Person` | `models.py` |
| 16 | Klassen II – `@dataclass` `Geschenk` | `models.py` |
| 17 | Vererbung – `Kind` | `models.py` |
| 18 | Algorithmus: Wichtel-Auslosung | `auslosung.py` |
| 19 | Budget + **eigene Tests schreiben** | `budget.py` |
| 20 | Speichern & Laden (Persistenz) | `speicher.py` |
| 21 | Alles verbinden: `Wichtelrunde` | `runde.py` |
| 22 | Der Bericht | `bericht.py` |
| 23 | Kommandozeile mit `argparse` | `cli.py` |
| 24 | 🎁 Finale: `bescherung` & `python -m wichtel` | `__main__.py` |

## 🗂️ Repo-Struktur

```text
tage/tagXX/        Anleitung (README.md), Aufgabe (aufgabe.py) und Tests – Tag 1–14
                   Tag 15–24: nur die Anleitung, der Code liegt in projekt/
projekt/wichtel/   dein Programm, wächst ab Tag 15 Tag für Tag
projekt/tests/     automatische Tests für Tag 15–24
loesungen/         Musterlösungen (erst nach deinem Versuch ansehen!)
kalender.py        Hilfsprogramm: Übersicht, Tests, Fortschritt
```

## ❓ Fragen & Hilfe

- **Der Test ist rot – was nun?** Lies die Meldung von unten nach oben: Dort steht, was erwartet wurde und was dein Code geliefert hat.
- **`python` wird nicht gefunden?** Probiere `python3` (macOS/Linux) oder `py` (Windows).
- **Ich komme nicht weiter.** Lies die Lektion nochmal, probiere die Beispiele in der Python-Konsole aus (`python`) und schau erst dann in die Musterlösung unter `loesungen/`.
- **Ich möchte den Kalender weitergeben.** Gern! Forke das Repo, jede Person arbeitet in ihrem eigenen Fork.

Viel Spaß – und frohe Adventszeit! 🕯️
