# 06 – Beispiel: Ergebnis des Master-Prompts

Eingabe: `THEMA: Wie funktioniert ein ETF-Sparplan? · DATUM: 04.12.2026 · MASKOTTCHEN: Fuchs „Kurt" im Nadelstreifen, @boersenfuchs (Beispielmarke)`

Gewählt wurde ein Evergreen-Thema, damit das Beispiel ohne tagesaktuelle Kursdaten auskommt.
Rechenbeispiele sind nachgerechnet (monatliche Verzinsung). Werte mit `[prüfen]` müssen vor
Veröffentlichung mit aktueller Quelle belegt werden.

---

## 1. Faktenblatt
| # | Aussage | Wert | Quelle | Status |
|---|---|---|---|---|
| 1 | 100 €/Monat, 30 Jahre, 0 % | 36.000 € | Rechnung | bestätigt |
| 2 | 100 €/Monat, 30 Jahre, 7 % p. a. | ≈ 122.000 € | Rechnung (monatl. Verzinsung) | Modellrechnung |
| 3 | 100 €/Monat, 30 Jahre, 5 % p. a. | ≈ 83.200 € | Rechnung | Modellrechnung |
| 4 | Nach 10 Jahren bei 7 % | ≈ 17.300 € (eingezahlt 12.000 €) | Rechnung | Modellrechnung |
| 5 | Nach 20 Jahren bei 7 % | ≈ 52.100 € (eingezahlt 24.000 €) | Rechnung | Modellrechnung |
| 6 | Historische Durchschnittsrendite MSCI World seit 1970 | ≈ 7–8 % p. a. | MSCI Factsheet `[prüfen]` | Vergangenheit, keine Garantie |
| 7 | MSCI World enthält ca. 1.400 Firmen aus 23 Industrieländern | | MSCI `[prüfen]` | |
| 8 | Größter Rückgang MSCI World 2008/09 | ca. -55 % `[prüfen]` | MSCI | |

## 2. Format
**F – Duo-Erklärvideo, Ziel 85 s (≈ 300 Wörter).** Begriff + typischer Denkfehler, ideal für Dialog Experte ↔ Zocker.

## 3. Hooks
1. „Wie werden aus 100 Euro im Monat 120.000?" ← **gewählt** (Zahl, Neugier, visuell belegbar)
2. „Warum ein ETF-Sparplan langweilig ist – und genau deshalb funktioniert."
3. „Ist ein ETF-Sparplan wirklich so sicher?"

## 4. Skript (Duo, Caption-Stil „black")
| # | s | Sprecher | Text | Wörter |
|---|---|---|---|---|
| 1 | 0 | NEUGIERIG | Wie werden aus 100 Euro im Monat eigentlich 120.000? | 9 |
| 2 | 3 | EXPERTE | Mit einem ETF-Sparplan – und sehr viel Geduld. | 8 |
| 3 | 5 | ZOCKER | Geduld? Ich will lieber schnell reich werden. | 7 |
| 4 | 7 | EXPERTE | Genau das ist der Fehler. Erst mal: Was ist ein ETF? | 11 |
| 5 | 10 | EXPERTE | Ein ETF ist ein Korb aus vielen Aktien, der an der Börse gehandelt wird. | 14 |
| 6 | 14 | EXPERTE | Der MSCI World zum Beispiel enthält rund 1.400 Firmen aus 23 Ländern. | 12 |
| 7 | 18 | NEUGIERIG | Also kaufe ich mit einem Euro direkt Apple, Nvidia und Nestlé? | 11 |
| 8 | 21 | EXPERTE | Genau. Fällt eine Firma, tragen die anderen weiter. | 8 |
| 9 | 24 | EXPERTE | Beim Sparplan kaufst du jeden Monat automatisch für einen festen Betrag nach. | 12 |
| 10 | 27 | EXPERTE | Sagen wir 100 Euro. Nach 30 Jahren hast du 36.000 Euro eingezahlt. | 12 |
| 11 | 31 | ZOCKER | Und wo kommen dann die 120.000 her? | 7 |
| 12 | 33 | EXPERTE | Vom Zinseszins: Deine Gewinne bringen selbst wieder Gewinne. | 8 |
| 13 | 36 | EXPERTE | Bei sieben Prozent im Jahr wären das rund 122.000 Euro. | 10 |
| 14 | 39 | EXPERTE | Der Trick: In den ersten zehn Jahren passiert fast nichts. | 10 |
| 15 | 42 | EXPERTE | Nach zehn Jahren hast du rund 17.000 Euro – bei 12.000 eingezahlt. | 12 |
| 16 | 46 | EXPERTE | Nach 20 Jahren schon rund 52.000. In den letzten zehn Jahren kommen 70.000 dazu. | 14 |
| 17 | 51 | NEUGIERIG | Sind sieben Prozent denn garantiert? | 5 |
| 18 | 53 | EXPERTE | Nein. Das ist ungefähr der historische Schnitt des MSCI World – keine Garantie. | 13 |
| 19 | 57 | EXPERTE | In der Finanzkrise 2008 ist er um rund die Hälfte gefallen. | 11 |
| 20 | 61 | ZOCKER | Dann verkaufe ich halt vorher. | 5 |
| 21 | 63 | EXPERTE | Das denkt jeder. Wer den Crash verpasst, verpasst meistens auch die Erholung. | 12 |
| 22 | 67 | EXPERTE | Beim Sparplan kaufst du im Crash einfach günstiger nach. | 9 |
| 23 | 70 | EXPERTE | Mit fünf Prozent Rendite wären es übrigens immer noch rund 83.000 Euro. | 12 |
| 24 | 74 | NEUGIERIG | Also einfach anfangen und liegen lassen? | 6 |
| 25 | 76 | ZOCKER | Klingt langweilig. | 2 |
| 26 | 77 | EXPERTE | Langweilig ist genau der Punkt. | 5 |
| 27 | 79 | EXPERTE | Das ist keine Anlageberatung. | 4 |
| | | | **Summe** | **≈ 255 Wörter → 80 s** |

Twist: Satz 18–19 („Nein … keine Garantie … um die Hälfte gefallen"). Pointe: Satz 26 als Echo.

## 5. scene_plan.json (Auszug)
```json
{
  "meta": {"format": "F", "titel": "Wie werden aus 100 € im Monat 120.000?", "rubrik": "DEEP DIVE",
           "datum": "04.12.2026", "ziel_sek": 80, "caption_stil": "black",
           "cover": {"typ": "frage", "titel_zeilen": ["AUS 100 € IM MONAT", "120.000 €?"], "highlight": "120.000 €?"}},
  "szenen": [
    {"id": 1, "satz_ids": [1, 2, 3], "kulisse": "weiss", "einstellung": "halbnah", "uebergang": "schnitt",
     "pose_sequenz": [{"bei_wort": "Wie", "figur": "NEUGIERIG", "pose": "staunen"},
                      {"bei_wort": "Mit", "figur": "EXPERTE", "pose": "finger_hoch"},
                      {"bei_wort": "Geduld?", "figur": "ZOCKER", "pose": "augenrollen"}],
     "elemente": [{"typ": "hero_zahl", "text": "100 € → 120.000 €?", "bei_wort": "100", "animation": "pop"},
                  {"typ": "icon", "name": "sanduhr", "bei_wort": "Geduld"}]},
    {"id": 2, "satz_ids": [5, 6, 7, 8], "kulisse": "weiss", "einstellung": "totale", "uebergang": "pushin",
     "elemente": [{"typ": "abschnitt_titel", "text": "WAS IST EIN ETF?", "icon": "korb", "bei_wort": "ETF"},
                  {"typ": "glas_karte", "karte": "kpi_rows", "bei_wort": "MSCI",
                   "daten": {"titel": "MSCI World", "zeilen": [["Firmen", "≈ 1.400"], ["Länder", "23"]], "quelle": "MSCI, Stand [prüfen]"}},
                  {"typ": "logo_reihe", "logos": ["apple", "nvidia", "nestle"], "bei_wort": "Apple"}]},
    {"id": 3, "satz_ids": [9, 10, 11, 12, 13], "kulisse": "weiss", "einstellung": "totale", "uebergang": "schnitt",
     "elemente": [{"typ": "abschnitt_titel", "text": "100 € JEDEN MONAT", "icon": "kalender", "bei_wort": "Sparplan"},
                  {"typ": "glas_karte", "karte": "calc_example", "bei_wort": "eingezahlt",
                   "daten": {"titel": "30 Jahre · 100 €/Monat", "zeilen": [["Eingezahlt", "36.000 €"], ["Bei 7 % p. a.", "≈ 122.000 €"]],
                             "quelle": "Modellrechnung, keine Garantie"}}]},
    {"id": 4, "satz_ids": [14, 15, 16], "kulisse": "weiss", "einstellung": "totale", "uebergang": "schnitt",
     "elemente": [{"typ": "glas_karte", "karte": "bars", "bei_wort": "zehn",
                   "daten": {"titel": "Depotwert bei 7 % p. a.", "balken": [["10 J.", 17308, "eingezahlt 12.000"], ["20 J.", 52093, "eingezahlt 24.000"], ["30 J.", 121997, "eingezahlt 36.000"]],
                             "reveal": "pro_wort", "quelle": "Modellrechnung"}}]},
    {"id": 5, "satz_ids": [17, 18, 19], "kulisse": "weiss", "einstellung": "closeup", "uebergang": "pushin",
     "elemente": [{"typ": "headline", "text": "GARANTIERT?", "bei_wort": "garantiert?"},
                  {"typ": "headline", "text": "NEIN.", "farbe": "rot", "bei_wort": "Nein."},
                  {"typ": "glas_karte", "karte": "line_chart", "bei_wort": "Finanzkrise",
                   "daten": {"titel": "MSCI World · 2007–2010", "badge": "≈ -55 %", "quelle": "MSCI [prüfen]"}}]}
  ],
  "endkarte": {"disclaimer": true}
}
```

## 6. Sprecher
- EXPERTE: Kanalstimme, 3,5 Wörter/s, trocken-ironisch. NEUGIERIG: jünger, neugierig-hoch. ZOCKER: lässig, etwas überheblich.
- Aussprache: „ETF" = „E-T-F", „MSCI" = „M-S-C-I World", „Nestlé" = „Nestleh".
- Pausen > 150 ms kürzen, -10 LUFS.

## 7. Post-Text
```
Wie werden aus 100 € im Monat 120.000? Jeden Tag Finanzcontent. Modellrechnung, keine Anlageberatung. #etf #sparplan #investierenfüranfänger #finanzen #börse
```

## 8. QA
- [x] Satz 1 ohne Begrüßung, mit Zahl · [x] Zahlen alle 2 Sätze · [x] Twist „Nein" · [x] Fachbegriffe übersetzt (ETF, Zinseszins)
- [x] Pointe als Echo + Disclaimer · [x] 255 Wörter ≈ 80 s · [x] Jede Zahl als Karte/Hero · [x] Caption „black" (Duo)
- [x] 5 Hashtags · [ ] `[prüfen]`-Werte vor Veröffentlichung belegen · [x] eigene Marke
