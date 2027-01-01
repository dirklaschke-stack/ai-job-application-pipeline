# AI Job Application Pipeline (n8n → Claude → Gmail → Excel)

> **Finden, bewerten, entwerfen, auswerten: ein durchgängiger Arbeitsablauf mit KI und Automatisierung, gebaut und im Einsatz an einem echten Prozess, meiner eigenen Jobsuche. Die KI bereitet vor, die Entscheidungen treffe ich.**

![Überblick: AI Job Application Pipeline](assets/ai_job_application_pipeline.png)

---

## 1. Idee & Ausgangslage

* **Problem:** Eine Jobsuche besteht zu einem großen Teil aus Wiederholung: Portale durchsuchen, Anzeigen lesen, Passung einschätzen, Anschreiben formulieren, Antworten nachhalten. Die Zeit fehlt dann dort, wo es auf den Menschen ankommt: bei der Auswahl, beim persönlichen Ton und im Gespräch.
* **Ziel:** Die Routine automatisieren, ohne die Entscheidungen abzugeben. Keine Massenbewerbungen, sondern weniger Stellen, die besser passen.
* **Der eigentliche Gedanke:** Die Jobsuche ist nur das Testlabor. Finden, bewerten, entwerfen, auswerten: Dieses Muster steckt in vielen Geschäftsprozessen, vom Lead Management bis zum Einkauf (siehe [Abschnitt 5](#5-ergebnisse--erkenntnisse)).

## 2. Lösung im Überblick

Ein Workflow, drei Skills und eine geplante Aufgabe:

| Baustein | Art | Aufgabe |
| :--- | :--- | :--- |
| **`find-matching-jobs`** | n8n-Workflow | Sucht jede Nacht neue Stellen auf fünf Quellen, filtert, bewertet vor und schreibt sie in ein Google Sheet |
| **`analyze-job-fit`** | Claude-Skill | Bewertet eine einzelne Anzeige gründlich in sechs Dimensionen, mit Lücken und Empfehlung |
| **`draft-cover-letter-cyrano`** | Claude-Skill | Entwirft ein Anschreiben in meinem Stil und überarbeitet es nur nach Freigabe |
| **`check-application-replies`** | Claude-Skill | Findet Antworten im Postfach, hält Absagen fest, entwirft Nachfragen und wertet Gründe aus |
| **`check-application-replies-daily`** | Geplante Aufgabe in Claude | Startet den Antwort-Check jeden Morgen |

> **Was ist ein Skill?** Eine schriftliche Arbeitsanweisung, nach der Claude eine Aufgabe jedes Mal gleich erledigt. Vergleichbar mit einer guten Einarbeitung, nur dass sie nie vergessen wird.

```text
ai-job-application-pipeline/
├── README.md                          # Diese Projektdokumentation
├── assets/                            # Übersichtsbild (PNG und SVG)
├── n8n/
│   └── find-matching-jobs.example.json    # Workflow-Export ohne Zugangsdaten
├── skills/
│   ├── analyze-job-fit/SKILL.md
│   ├── draft-cover-letter-cyrano/SKILL.md
│   └── check-application-replies/
│       ├── SKILL.md
│       ├── examples/musterfirma.md        # Erfundenes Beispiel für Nachfass und Analyse
│       └── scripts/read_applications.py   # Liest nur die benötigten Spalten
├── scheduled-tasks/
│   └── check-application-replies-daily.md # Anweisung der geplanten Aufgabe
├── profile/
│   └── candidate-profile.md               # Öffentliche Fassung meines Profils
└── templates/
    └── applications.example.xlsx          # Bewerbungsliste mit erfundenen Einträgen
```

## 3. Projektschritte

### Schritt 1: Passende Stellen finden (`find-matching-jobs`)

Jede Nacht sucht n8n mit 14 Suchbegriffen nach neuen Stellen in Hamburg. LinkedIn, Indeed, Xing und StepStone werden über Apify abgefragt, die Jobsuche der Bundesagentur für Arbeit direkt über deren Schnittstelle.

1. **Vereinheitlichen:** Jede Quelle liefert andere Felder. Der Workflow bringt sie in ein gemeinsames Format.
2. **Aussortieren:** Unpassende Titel und bereits bekannte Stellen fallen heraus. Steht dieselbe Stelle unter gleichem Firmennamen auf mehreren Portalen, bleibt nur die Anzeige mit dem längsten Text übrig.
3. **Vorbewerten:** Claude Haiku vergibt einen Fit Score von 0 bis 100 und begründet ihn.
4. **Ablegen:** Ab 64 Punkten landet die Stelle im Tab „Go“, von 31 bis 63 in „No“. Alles darunter wird nicht gespeichert. Eine Mail fasst die Nacht zusammen.

<details>
<summary><strong>Detail: Was passiert, wenn etwas schiefgeht?</strong></summary>

<br>

| Fall | Reaktion |
| :--- | :--- |
| Ein Portal liefert keine Treffer | Warn-Mail mit der Trefferzahl je Portal |
| Keine einzige neue Stelle | Eigene Mail, damit Stille nicht als Erfolg durchgeht |
| Die KI-Bewertung schlägt fehl | Bis zu fünf Versuche, danach wird die Stelle als „nicht bewertet“ gespeichert |
| Der Workflow bricht ab | Ein separater Fehler-Workflow schickt eine Mail |

</details>

### Schritt 2: Passung gründlich prüfen (`analyze-job-fit`)

Die Vorauswahl ist schnell, die Analyse gründlich. Interessante Anzeigen gebe ich an den Skill. Er vergleicht sie mit meinem Profil:

| Dimension | Gewicht |
| :--- | ---: |
| Erfahrung und Kompetenzen | 30 % |
| Bezug zu CRM, Digitalisierung, Automation und Prozessen | 25 % |
| Rollentyp und Zielrichtung | 20 % |
| Projekt- und Stakeholder-Arbeit | 10 % |
| Seniorität | 10 % |
| Umfeld und Arbeitsweise | 5 % |

Das Ergebnis nennt die stärksten Argumente, aber genauso die **Lücken**, getrennt nach Muss-Anforderungen und Erlernbarem. Kenntnisse werden nur in der Stufe gewertet, die im Profil steht. Schönrechnen gilt nicht.

**Meine Entscheidung:** Bewerbe ich mich, ja oder nein?

### Schritt 3: Anschreiben entwerfen (`draft-cover-letter-cyrano`)

Benannt nach Cyrano de Bergerac, dem wohl berühmtesten Ghostwriter der Literatur. Der Skill wählt die zwei bis drei stärksten Argumente für genau diese Stelle und schreibt einen Erstentwurf.

* **Nichts erfinden, nichts hochstufen:** Einzige Faktenquelle ist das Profil.
* **Erst vorschlagen, dann ändern:** Überarbeitungen zeigt er als Vorher und Nachher. In die Hauptfassung kommt nur, was ich freigebe.

**Meine Entscheidung:** jeder Satz, bevor etwas rausgeht. Abgeschickt wird von Hand.

### Schritt 4: Antworten auswerten (`check-application-replies`)

Jeden Morgen startet die geplante Aufgabe den Skill. Er durchsucht das Postfach nach Antworten auf offene Bewerbungen und legt eine Übersicht an: Einladungen und Rückfragen zuerst, dann Absagen.

Bei einer Absage hilft der Skill beim Nachfassen. Er entwirft eine kurze, freundliche Mail mit der Frage nach dem Grund. Kommt eine Antwort, vergleicht er sie mit Anzeige, Job-Fit und Anschreiben und schlägt ein bis zwei konkrete Schritte für die nächste Bewerbung vor.

**Meine Entscheidung:** jeder Eintrag in die Bewerbungsliste und jede Mail. Ohne mein OK passiert beides nicht.

## 4. Tools & Tech-Stack

* **n8n Cloud:** Zeitplan, Abfragen, Filter, Dublettenprüfung, KI-Vorbewertung, Fehler-Mails
* **Apify:** Abfrage von LinkedIn, Indeed, Xing und StepStone
* **API der Bundesagentur für Arbeit:** Stellensuche und Detailabruf
* **Claude (Anthropic):** Claude Haiku 5.5 für die Vorbewertung in n8n, Claude Opus 5.6 im Chat für die Job-Fit-Analyse, dazu Skills für Anschreiben und Auswertung
* **Claude Code (Desktop-App):** Geplante Aufgabe mit Zugriff auf lokale Dateien
* **Gmail, Google Sheets, Excel, Word:** Postfach, Trefferliste, Bewerbungsliste, Unterlagen
* **Python (openpyxl):** Liest nur die benötigten Spalten der Bewerbungsliste

## 5. Ergebnisse & Erkenntnisse

### Was ich beim Bauen gelernt habe

* **„Erfolgreich“ heißt nicht, dass etwas ankommt.** Wochenlang lief der Workflow ohne Fehlermeldung durch und lieferte trotzdem nichts. In einer Nacht waren es 456 gefundene Stellen, 144 nach dem Filter und 0 im Sheet. Ursache war ein fester Text anstelle einer Variablen in der Dublettenprüfung: Jede Stelle galt als bekannt. Seitdem meldet sich der Workflow auch dann, wenn nichts ankommt.
* **Doppelte fallen erst im Alltag auf.** Die Dublettenprüfung verglich neue Stellen nur mit früheren Nächten. Lieferten drei Portale dieselbe Stelle in derselben Nacht, kamen alle drei durch. Aufgefallen ist mir das erst beim Lesen der Liste. Mit den Daten einer echten Nacht nachgerechnet, bleiben durch die zusätzliche Prüfung 73 statt 79 Stellen übrig.
* **Unbeaufsichtigte KI braucht enge Leitplanken.** Einer der ersten geplanten Läufe blieb stehen, weil Claude sich spontan ein Hilfsskript schreiben wollte und dafür auf meine Freigabe wartete. Ich war aber nicht da. Die Lösung war keine pauschale Erlaubnis, sondern eine genauere Anweisung.
* **Freigaben gehören dorthin, wo etwas nach außen geht.** Suchen, sortieren und entwerfen darf die KI allein. Absenden und eintragen nicht.
* **Fakten brauchen eine einzige Quelle.** Analyse und Anschreiben greifen auf dasselbe Profil zu. Sonst erzählen beide irgendwann verschiedene Geschichten.

### Was die KI-Bewertung kostet

Zuerst bewertete Claude Sonnet 5.5 die Stellen. Gute Ergebnisse, aber rund 2 $ pro Nacht. Für eine Vorauswahl war mir das zu viel, also habe ich Mitte Dezember 2026 auf das kleinere Modell Claude Haiku 5.5 umgestellt:

| | Claude Sonnet 5.5 | Claude Haiku 5.5 |
| :--- | ---: | ---: |
| Grundlage | 1 Nacht, 162 Stellen | 7 Nächte, 826 Stellen |
| Kosten pro 100 Stellen | 1,21 $ | 0,09 $ |
| Hochgerechnet auf einen Monat (rund 3.500 Stellen) | ca. 43 $ | ca. 3 $ |

*Berechnet aus den Token-Zahlen der echten Läufe und den Listenpreisen von Anthropic (Stand Dezember 2026), ohne Steuern und ohne die Kosten für n8n und Apify.*

* **Die Qualität reicht für die Vorauswahl.** In der ersten Nacht mit Haiku landeten 10 % der Stellen im Tab „Go“ (damals ab 60 Punkten), in der Nacht davor mit Sonnet 9 %. Das ist ein Anhaltspunkt, kein Beweis, denn es waren verschiedene Stellen.
* **Der Listenpreis erzählt nicht alles.** Laut Preisliste ist Haiku 20-mal günstiger, in der Praxis war es 14-mal. Der Grund: Haiku schreibt ausführlicher, und die Anzeigentexte sind inzwischen vollständiger. Deshalb zähle ich, was eine bewertete Stelle kostet.
* **Das passende Modell für den passenden Schritt.** Haiku 5.5 für die Masse, Claude Opus 5.6 für die gründliche Analyse der wenigen Stellen, die übrig bleiben.

### Derselbe Ablauf in anderen Prozessen

| Schritt | Jobsuche | Vertrieb | Studierendengewinnung | Einkauf |
| :--- | :--- | :--- | :--- | :--- |
| **Finden** | Stellenanzeigen | Leads, Ausschreibungen | Anfragen von Interessenten | Lieferanten |
| **Bewerten** | Fit Score | Lead Score | Passender Studiengang | Abgleich mit Kriterien |
| **Entwerfen** | Anschreiben | Angebot | Antwortmail | Anfrage |
| **Auswerten** | Antworten, Absagegründe | Gründe für verlorene Deals | Gründe für Absprünge | Angebotsvergleich |

Ein Beispiel aus der Studierendengewinnung habe ich bereits gebaut: den [Student Recruitment RAG Mailbot](https://github.com/dirklaschke-stack/student-recruitment-rag-mailbot).

### Selbst ausprobieren: Passe ich zu eurer Stelle?

Skill und Profil liegen in diesem Repository. Was fehlt, ist eure Stellenanzeige:

1. `skills/analyze-job-fit/SKILL.md` und `profile/candidate-profile.md` in einen neuen Chat mit Claude geben
2. Die Stellenanzeige dazu einfügen
3. „Bewerte diese Stelle nach der Anleitung“ schreiben

Das Ergebnis nennt auch meine Lücken. Über die spreche ich gern persönlich: [LinkedIn-Profil von Dirk Laschke](https://www.linkedin.com/in/dirk-laschke/)

## 6. Nächste Schritte / Roadmap

* **Übergaben verbinden:** Heute gebe ich die Treffer aus Schritt 1 noch von Hand an Schritt 2 weiter. Künftig sollen gute Treffer direkt als fertige Analyse bereitliegen.
* **Gemeinsame Datenablage:** Profil und Bewerbungsliste an einem Ort, auf den alle Bausteine zugreifen.
* **Muster erkennen:** Bisher liegt erst eine begründete Rückmeldung vor. Mit mehr Antworten lässt sich auswerten, welche Gründe sich wiederholen.
* **Vorauswahl prüfen:** Stichproben aus dem Tab „No“, um zu sehen, ob gute Stellen durchs Raster fallen.

---

*Persönliches Projekt von [Dirk Laschke](https://www.linkedin.com/in/dirk-laschke/). Zugangsdaten, Firmennamen und Bewerbungsdaten sind entfernt oder durch Beispiele ersetzt.*
