"""Zeigt die Bewerbungsliste an. Liest nur, ändert nichts.

Aufruf aus dem Hauptordner des Projekts, ohne Zusätze:
python skills/check-application-replies/scripts/read_applications.py
"""
import sys
from pathlib import Path

import openpyxl

# Nur diese Spalten werden ausgegeben, alles andere bleibt unsichtbar.
SPALTEN = ["Unternehmen", "Position", "Bewerbung am",
           "Ergebnis", "Nachfass", "Absagegrund"]
BLATT = "Bewerbungen"
DATEI = Path(__file__).resolve().parents[3] / "applications.xlsx"


def text(wert):
    if wert is None:
        return "-"
    if hasattr(wert, "strftime"):
        return wert.strftime("%d.%m.%Y")
    return " ".join(str(wert).split()) or "-"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    if len(sys.argv) > 1:
        sys.exit("FEHLER: Das Skript nimmt keine Zusätze an.")
    try:
        mappe = openpyxl.load_workbook(DATEI, read_only=True, data_only=True)
    except FileNotFoundError:
        sys.exit("FEHLER: applications.xlsx fehlt. "
                 "Bitte templates/applications.example.xlsx kopieren und umbenennen.")
    except PermissionError:
        sys.exit("FEHLER: Datei ist gesperrt. Bitte Excel schließen.")
    if BLATT not in mappe.sheetnames:
        sys.exit(f"FEHLER: Blatt '{BLATT}' fehlt.")

    stelle = None
    anzahl = 0
    for nr, zeile in enumerate(mappe[BLATT].iter_rows(values_only=True), 1):
        if stelle is None:
            kopf = [text(w) for w in zeile]
            if "Unternehmen" in kopf:
                fehlt = [s for s in SPALTEN if s not in kopf]
                if fehlt:
                    sys.exit("FEHLER: Spalten fehlen: " + ", ".join(fehlt))
                stelle = [kopf.index(s) for s in SPALTEN]
                print("Zeile | " + " | ".join(SPALTEN))
            continue
        werte = [text(zeile[i]) if i < len(zeile) else "-" for i in stelle]
        if any(w != "-" for w in werte):
            anzahl += 1
            print(f"{nr} | " + " | ".join(werte))
    mappe.close()
    if stelle is None:
        sys.exit("FEHLER: Kopfzeile mit 'Unternehmen' nicht gefunden.")
    print(f"Einträge: {anzahl}")


if __name__ == "__main__":
    main()
