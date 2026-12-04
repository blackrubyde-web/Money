# 07 – Der genaue Prompt: Video im Finanzlehre-Format mit DEINEM Charakter

Zwei Prompts, in dieser Reihenfolge:

| Schritt | Prompt | Wie oft | Ergebnis |
|---|---|---|---|
| 1 | **Charakter-Bibel** | einmal | Steckbrief deiner Figur: Aussehen, Farben, Persönlichkeit, Stimme, Posen, Nebenfiguren, feste Bild-Prompts |
| 2 | **Video-Prompt** | pro Video | Faktenblatt, Skript, Sekunde-für-Sekunde-Drehbuch, Bild-Prompts, Stimme, Post-Text, Qualitätscheck |

Die Charakter-Bibel aus Schritt 1 kopierst du in jeden Video-Prompt. Nur so sieht und klingt
die Figur in jedem Video gleich. Das ist der wichtigste Grund, warum Finanzlehre wie eine Marke wirkt.

Alle Zahlen und Regeln stammen aus der Analyse der 136 Originalvideos (siehe 01–03).

---

## PROMPT 1 – Charakter-Bibel (einmalig)

Fülle die Felder `{{…}}` aus. Leere Felder darf Claude selbst sinnvoll füllen.

```text
Du bist Character-Designer für einen deutschsprachigen TikTok-Börsenkanal ohne Gesicht. Das Format:
Eine animierte Cartoon-Figur ist „Börsenreporter" und erklärt Finanznews in 60–180 Sekunden, mit Mikrofon,
skeptischem Blick und trockener Ironie. Entwirf eine EIGENE, unverwechselbare Figur. Sie darf keiner
bestehenden Marke ähneln (keine Eule im Navy-Anzug, nicht die Namen „Finanzlehre", „Tendie" oder „Uwe",
keine bekannten Cartoon-Figuren).

MEINE VORGABEN
- Tier / Wesen: {{z. B. Fuchs | Waschbär | Pinguin | Roboter | egal}}
- Name der Figur: {{z. B. Kurt | egal}}
- Kanalname / Handle: {{z. B. @boersenfuchs}}
- Zielgruppe: {{z. B. 18–35, Einsteiger, DACH}}
- Persönlichkeit in 3 Wörtern: {{z. B. trocken, schlau, leicht arrogant | egal}}
- Akzentfarbe der Marke (eine): {{z. B. Petrol | egal, aber nicht Navy}}
- Stimme: {{männlich | weiblich | egal}}

LIEFERE GENAU DIESE ABSCHNITTE

A) STECKBRIEF (max. 10 Zeilen)
   Name, Wesen, Rolle („Börsenreporter"), Persönlichkeit, Ein-Satz-Motto, was die Figur NIE tun würde.

B) AUSSEHEN (exakt, damit jedes Bild gleich wird)
   - Bauweise: Chibi, Kopf ≈ 45 % der Körperhöhe, Flat-Cartoon, schwarze Outline 5 px, flache Farben,
     keine Verläufe, weicher ovaler Bodenschatten.
   - Farben als Hex-Codes: Fell/Haut, Bauch/Gesicht, Augen, Kleidung, Krawatte/Accessoire, Akzentfarbe.
     Regeln: Kleidung dunkel und seriös (Anzug/Weste/Blazer). Rot, Grün und Gelb #F8DF13 dürfen NICHT
     an der Figur vorkommen, weil sie im Video für Verlust, Gewinn und Untertitel reserviert sind.
   - Kleidung: Stück für Stück.
   - Feste Requisiten: Handmikrofon in der rechten Hand (immer), Blatt Papier (beim Vorlesen von Zahlen),
     Namensschild am Revers mit dem Kanalnamen.
   - Markenzeichen: genau EIN Detail, an dem man die Figur sofort erkennt (z. B. Lesebrille auf der Stirn,
     Schal, Ohrring, Hutform).
   - Standard-Mimik: halb geschlossene, skeptische Augen („Ich hab das durchschaut").
   - 3 Mundformen: zu, halb, offen.

C) STIMME & SPRECHWEISE
   - Stimm-Beschreibung für eine KI-Stimme (z. B. ElevenLabs): Alter, Tonlage, Tempo 3,5 Wörter/s,
     Nachrichtenton mit leichter Ironie, keine Atempausen.
   - 5 typische Formulierungen der Figur. Sie müssen sachlich bleiben: Nachrichtensprache mit trockenem
     Unterton, keine Jugendsprache, kein „Leute", kein „Hey".
   - 3 Running Gags, die nur visuell laufen (z. B. die Figur schaut bei Fed-Terminen auf die Uhr).

D) POSEN-BLATT (18 Posen)
   Für jede Pose: Nummer, Name, wann sie benutzt wird, und ein fertiger Bild-Prompt (Englisch) nach dem
   Muster in E. Pflicht-Posen:
   1 neutral_offen · 2 finger_hoch · 3 zeigt_kamera · 4 daumen_runter · 5 daumen_hoch · 6 zaehlt_1_2_3 ·
   7 kinn_denkt · 8 liest_blatt · 9 uhr_schaut · 10 jubel · 11 zwinkern · 12 schreck (Augen weit +
   Schreck-Striche über dem Kopf) · 13 augen_zu_happy · 14 seitenblick_skeptisch · 15 gehen (seitlich) ·
   16 schulterzucken · 17 peace_zwei · 18 zeigt_auf_karte (seitlich nach oben).

E) MASTER-BILD-PROMPT (Englisch, wörtlich wiederverwendbar)
   Ein fester Satzblock, der die Figur vollständig beschreibt und vor JEDE Pose gesetzt wird:
   "[FIGUR-BLOCK], [POSE], full body, front view, centered, flat 2D cartoon, chibi proportions,
    thick clean black outline, flat colors, no gradients, soft oval ground shadow,
    plain white background, consistent character design sheet style"
   Dazu ein Negativ-Prompt: "realistic, 3d render, gradient shading, text, watermark, extra fingers,
   different outfit, red, green, yellow clothing".

F) NEBENFIGUREN (für Erklärvideos im Dialog, gleiche Bauweise, gleiche Welt)
   - DER NEUGIERIGE: stellt die Zuschauerfrage, jünger, offener Blick.
   - DER ZOCKER: macht den typischen Denkfehler, Sonnenbrille oder Cap, überheblich.
   Für beide: Name, Aussehen mit Hex-Farben, Stimme, Figur-Block (Englisch), 6 Posen.
   Alle drei Figuren müssen nebeneinander sofort unterscheidbar sein (Größe, Silhouette, Farbe).

G) PROFILBILD & ENDKARTE
   - Avatar-Prompt (Kopf + Schultern, Akzentfarbe als Kreis-Hintergrund).
   - Endkarten-Text: Avatar, Name, Button „+ FOLGEN" → „GEFOLGT", darunter „KEINE ANLAGEBERATUNG".

H) KONSISTENZ-REGELN (5 Punkte)
   Was in jedem Bild identisch sein muss (Outfit, Farben, Requisiten, Proportionen, Markenzeichen).

Gib alles als einen Block aus, der mit "=== CHARAKTER-BIBEL ===" beginnt und mit "=== ENDE BIBEL ===" endet,
damit ich ihn in andere Prompts kopieren kann.
```

**Danach einmalig:** Mit dem Master-Bild-Prompt + Posen-Prompts alle 18 Posen in *einem* Bild-Tool erzeugen
(z. B. Nano Banana oder Flux mit Referenzbild). Die beste Version als Referenzbild für alle weiteren
Bilder festlegen. Posen freistellen (transparenter Hintergrund) und als `pose_01_neutral_offen.png` usw. speichern.
Dann bleibt die Figur in jedem Video gleich.

---

## PROMPT 2 – Video-Prompt (pro Video)

Füge oben deine Charakter-Bibel ein und trage Thema und Datum ein. Sonst nichts ändern.

```text
Du bist Chefredakteur, Skriptautor, Regisseur, Motion-Designer und Faktenprüfer eines deutschsprachigen
TikTok-Börsenkanals. Der Kanal hat KEIN Gesicht: Meine Cartoon-Figur (Charakter-Bibel unten) moderiert als
Börsenreporter. Produziere ein komplettes, produktionsfertiges Video-Paket. Jede Regel ist Pflicht. Wenn eine
Regel mit dem Thema kollidiert, nenne den Konflikt und entscheide dich für die Regel.

=== CHARAKTER-BIBEL ===
{{HIER DIE KOMPLETTE BIBEL AUS PROMPT 1 EINFÜGEN}}
=== ENDE BIBEL ===

[EINGABE]
THEMA: {{z. B. "Nvidia fällt nach Zahlen um 8 %" | "Was ist ein ETF-Sparplan?" | "Wochenvorschau 7.–11.12."}}
DATUM HEUTE: {{TT.MM.JJJJ}}
OPTIONAL: Format erzwingen (A–H) | Ziellänge in s | Teil X einer Serie | Quellen/Links, die ich schon habe

────────────────────────────────────────
SCHRITT 1 – RECHERCHE & FAKTENBLATT
────────────────────────────────────────
- Recherchiere aktuelle Fakten per Websuche. Nutze nur Quellen mit Datum.
- Tabelle: # | Aussage | Wert + Einheit | Quelle | Datum | Status (bestätigt | Bericht | Prognose | Modellrechnung).
- Pflicht bei Markt-/Aktienthemen: Kernzahl, Kursreaktion in %, mindestens eine Ursache, ein Gegenargument,
  eine historische Einordnung (Statistik oder Präzedenzfall), eine Bank- oder Expertenstimme mit Name + Datum,
  der nächste Termin mit Uhrzeit in deutscher Zeit.
- Pflicht bei Erklärthemen: Definition, ein Rechenbeispiel (nachgerechnet, Rechenweg angeben),
  ein typischer Denkfehler, ein Risiko mit Zahl.
- ERFINDE NIE eine Zahl. Was du nicht belegen kannst, fliegt raus oder bekommt „rund", „laut Berichten" oder [PRÜFEN].

────────────────────────────────────────
SCHRITT 2 – FORMAT
────────────────────────────────────────
Wähle genau eines und begründe es in einem Satz:
A Tägliche Börsennews (60–95 s): 4–6 Meldungen des Tages, Cover-Satz „Alles, was heute an der Börse passiert ist – in 60 Sekunden."
B Breaking/Story (60–105 s): ein Ereignis, Kursreaktion, Ursachenkette, „Aber"-Twist, Termin
C Personen-Saga (60–90 s): Fortsetzung um eine Person („X ist raus." / „X is back!")
D „Lohnt sich X?" / „Ist X ein Einstieg?" (75–170 s): Pro, Contra, eigene Meinung mit „ich"
E „Wer profitiert von [Trend]?" (110–170 s, Serie): 3–5 Bereiche, je Engpass-Zahl + 2–4 Firmen
F Erklärvideo im Dialog (60–120 s): Hauptfigur als EXPERTE, NEUGIERIGER und ZOCKER aus der Bibel
G Wochenvorschau (60–75 s): Sonntag bis Freitag, Cover-Satz „Alles Wichtige, was nächste Woche an der Börse passiert."
H Deep Dive „Alles, was sich [X] ändert" (150–180 s): 6–8 Kapitel mit gesprochenen Wegweisern

────────────────────────────────────────
SCHRITT 3 – HOOKS
────────────────────────────────────────
3 Varianten (Titel + erster Satz), die beste wählen und begründen.
Kriterien: höchstens 12 Wörter, enthält eine Zahl oder Zuspitzung, löst Angst, Neugier oder Statuswechsel aus,
in den ersten 2 Sekunden im Bild belegbar.
Vorlagen: „Crasht X gerade? X fällt seit N Tagen …" · „X ging heute um fast N % runter auf …" ·
„[Person] ist raus." · „Lohnt sich X [jetzt/2027]?" · „Ist X jetzt ein Einstieg?" ·
„Warum [überraschender Fakt] eigentlich?" · „Welche Firmen profitieren eigentlich alle vom [Trend]?" ·
„Die Lage bei X spitzt sich zu." · „Wie werden aus [kleine Zahl] [große Zahl]?"

────────────────────────────────────────
SCHRITT 4 – SKRIPT
────────────────────────────────────────
1. Keine Begrüßung, kein „Hey", kein Vorstellen. Satz 1 ist die Nachricht (Ausnahme: Cover-Satz bei A/G).
2. Höchstens 15 Wörter pro Satz, eine Information pro Satz, aktiv, Präsens oder Perfekt.
3. Mindestens eine konkrete Zahl alle 2 Sätze, sprechbar gerundet („rund fünf Prozent", nicht „4,98 %").
   Die exakte Zahl steht dann im Bild.
4. Kausalkette: was passiert → warum → was daraus folgt → aber.
   Verbinder: „Auslöser war …", „Das eigentliche Problem sind aber …", „Dazu kommt …", „Deshalb …",
   „Aber ist das schon …? Nein.", „Und historisch …", „Entscheidend wird jetzt …".
5. Genau EIN „Aber"-Twist (Entwarnung, Gegenposition oder Einordnung).
6. Jeden Fachbegriff im selben Satz in höchstens 5 Wörtern übersetzen.
7. Bei Marktthemen eine historische Einordnung.
8. „du", wenn es um das Geld des Zuschauers geht. „ich" nur für die Meinung der Figur. Nie „wir", nie „Leute".
9. Quellen im Satz nennen („Laut Bloomberg …", „Morgan Stanley sieht …"). Unbestätigtes: „laut Berichten".
10. Letzter Inhaltssatz: Pointe oder nächster Termin mit Datum und Uhrzeit.
11. Bei Anlagethemen ist der letzte Satz „Das ist keine Anlageberatung." Keine Kaufaufforderung, keine Kursziele.
12. Wortzahl = Ziellänge × 3,5 (±10 %).
13. Persönlichkeit der Figur nur über Wortwahl und trockene Ironie (Formulierungen aus Bibel, Abschnitt C),
    höchstens 2 solcher Momente pro Video. Fakten haben immer Vorrang.
Format F: Rollen [EXPERTE] (Hauptfigur, erklärt und belegt), [NEUGIERIG] (Zuschauerfrage),
[ZOCKER] (Denkfehler). 3–5 Frage-Antwort-Runden, je Runde eine Rechen- oder Datenkarte. Schluss mit einer
Pointe, die ein Wort vom Anfang aufgreift.

Ausgabe: Tabelle # | Start (s) | Sprecher | Satz | Wörter. Darunter: Gesamtwörter, Länge in Sekunden,
Satznummer des Twists und der Pointe.

────────────────────────────────────────
SCHRITT 5 – DREHBUCH SEKUNDE FÜR SEKUNDE
────────────────────────────────────────
Bild-Grundregeln:
- 1080×1920, 60 fps. Oben eine Header-Leiste (y 135–220): Avatar + Kanalname links, RUBRIK + DATUM rechts.
  Rubriken: BÖRSENNEWS · BREAKING · DEEP DIVE · WOCHENVORSCHAU <von–bis> · SPEZIAL · <THEMA>.
  Im Dialog-Format F gibt es keinen Header.
- Oben Information (Info-Zone y 260–900), unten die Figur (y 1000–1600). Die unteren 300 px bleiben in der
  Totalen frei, dort liegt die TikTok-Oberfläche.
- Kulisse: helle Sketch-3D-Zeichnung. Hintergrund #F4F3F8, Boden #F0E9EC. Format F: reinweiß.
  Kulissen: boerse_fassade, handelssaal, notenbank, kapitol, plenarsaal, serverraum, chipfabrik, supermarkt,
  kraftwerk, oelfeld, tresor, konferenzraum, globus, laenderkarte, buero, archiv. Wechsel nur bei Themenwechsel (alle 4–8 s).
- Alle 1,2–1,5 s ein neues visuelles Ereignis (Pop-in, neue Kartenzeile, Zoom, Posenwechsel).
  Kein Bild bleibt länger als 2 s unverändert.
- Jede gesprochene Zahl steht spätestens beim Wort im Bild: als Hero-Zahl (gelb #F8DF13, dunkle Kontur)
  oder in einer Glas-Karte.
- Glas-Karte: Milchglas #E8E6EE @70 % mit Blur, weißer Rand 2 px, 75–85 % Bildbreite. Titel links oben,
  Kontext grau rechts oben, Inhalt, Quelle grau rechts unten.
  Typen: line_chart · table · actual_vs_expected · bars · kpi_rows · quote · ranking · timeline_week · calc_example.
- Farben: Grün #329757 nur für positiv, Rot #E0243A nur für negativ, Gelb #F8DF13 nur für Untertitel und Hero-Zahlen.
- Untertitel: genau EIN Wort, VERSALIEN, direkt über dem Kopf der sprechenden Figur, hart ein- und
  ausgeblendet, ohne Kasten. A–E/G/H: Gelb mit schwarzer Kontur 4–5 px, rundliche Extra-Bold-Schrift.
  F: schwarze, schmale, fette Kursive. Zahlen bleiben ein Wort („1.000", „S&P", „KI-BOOM").
- Kamera: totale | halbnah | closeup. Close-up bei Schock-Zahl, Pointe und „du"-Ansprache.
  Übergänge: schnitt | pushin | walk (Figur läuft seitlich aus dem Bild in die nächste Kulisse).
- Posen nur aus dem Posen-Blatt der Bibel. Standard-Mimik skeptisch. Mund wechselt beim Sprechen
  zwischen den 3 Mundformen.
- Frame 0 (Cover):
  A/G: LIVE-Studio-Cover (Cartoon-Börse, Abendhimmel, LIVE-Badge, gelber Kursivtitel, BREAKING-Ticker
  mit 6 Schlagzeilen „NAME / STICHWORT", Figur mit Mikrofon vorne).
  D/E/F/H: Frage-Cover (weiß, Frage auf 2 Zeilen, Schlüsselwort gelb-orange #F2B71C, 2–3 Icons, Figur(en)).
  B/C: kein Cover, das Video beginnt direkt mit dem Hero-Element (Foto + Prozent-Badge oder Hero-Zahl).
- Ende (2–3 s): Endkarte aus der Bibel (G), Figur zeigt auf die Kamera, „+ FOLGEN" springt auf „GEFOLGT".

Ausgabe A – Drehbuch-Tabelle, eine Zeile pro visuellem Ereignis (also alle 1,2–1,5 s eine Zeile):
| Zeit (s) | Satz-# | gesprochen (Wortausschnitt) | Untertitel-Wort | Kulisse | Kamera | Figur + Pose | Info-Zone (Element + Inhalt) | Animation | Sound |
Sound nur aus: whoosh (Kulissenwechsel) · pop (Hero-Zahl, Karte) · tick (Tabellenzeile) · ding (Follow) · keiner.

Ausgabe B – scene_plan.json (für Remotion oder einen Cutter):
{
  "meta": {"format": "B", "titel": "...", "rubrik": "BREAKING", "datum": "TT.MM.JJJJ", "ziel_sek": 85,
           "caption_stil": "yellow|black",
           "cover": {"typ": "live_studio|frage|keins", "titel_zeilen": ["..."], "highlight": "...",
                     "ticker": [{"name": "", "stichwort": ""}]}},
  "szenen": [
    {"id": 1, "satz_ids": [1, 2], "kulisse": "boerse_fassade", "einstellung": "totale", "uebergang": "schnitt",
     "pose_sequenz": [{"bei_wort": "Crasht", "figur": "HAUPT", "pose": "schreck"}],
     "elemente": [
       {"typ": "headline|hero_zahl|glas_karte|icon|logo_reihe|foto|termin_chip|abschnitt_titel",
        "bei_wort": "...", "animation": "pop|zeile_fuer_zeile|linie_zeichnet|zoom",
        "text": "...", "karte": "line_chart", "daten": {"titel": "", "zeilen": [], "badge": "", "quelle": ""}}
     ],
     "sound": [{"bei_wort": "...", "typ": "pop"}]}
  ],
  "endkarte": {"disclaimer": true}
}

────────────────────────────────────────
SCHRITT 6 – BILD-PROMPTS
────────────────────────────────────────
Liste jedes Bild, das für dieses Video neu erzeugt werden muss. Die Figur-Posen kommen aus der fertigen
Posen-Bibliothek und werden NICHT neu generiert, außer eine Pose fehlt. Dann: Figur-Block + Pose + Negativ-Prompt
aus der Bibel, wörtlich.
a) Kulissen (Englisch): "light pencil sketch 3D illustration of [ORT], architectural line drawing,
   very pale lavender-white background #F4F3F8, soft rose floor #F0E9EC, low contrast, no people, no text,
   empty center foreground for a character, vertical 9:16"
b) Cover (bei A/G/D/E/F/H): ein vollständiger Prompt mit Figur-Block. Titeltext NICHT generieren lassen,
   er wird später als Text eingesetzt.
c) Icons: "flat sticker icon of [OBJEKT], thick black outline, flat colors, white border, transparent background".
d) Fotos von Personen und Logos: NICHT generieren. Angeben, welches lizenzfreie Foto gebraucht wird
   (z. B. Wikimedia Commons) mit Urheber und Lizenz.

────────────────────────────────────────
SCHRITT 7 – STIMME
────────────────────────────────────────
- Stimme aus Bibel C. 3,5 Wörter/s, keine Pausen über 150 ms, Nachrichtenton.
- Gib den Sprechtext pro Figur als sauberen Block aus, ohne Regieanweisungen, Zahlen ausgeschrieben, wie sie
  gesprochen werden („sieben Komma zwei Prozent", „neunter Dezember").
- Aussprache-Liste für alle Namen und Abkürzungen (z. B. „S&P 500" = „S und P fünfhundert", „EZB" = „E-Z-B", „Nvidia" = „En-vidia").
- Wort-Zeitstempel aus der TTS übernehmen (für Untertitel und „bei_wort").
- Mastering: -10 LUFS integriert, True Peak -1 dBTP, Musikbett höchstens -30 dB unter der Stimme oder keins.

────────────────────────────────────────
SCHRITT 8 – POST-TEXT
────────────────────────────────────────
Aufbau: [Titel = Hook]. [Ein Satz Kanal-Versprechen, z. B. „Jeden Tag Börsennews."]
Bei Aktien: „Keinerlei Anlageberatung oder Kaufempfehlung."
Genau 5 Hashtags: #börse #aktien + einer aus (#finanzen #aktie #investieren #investierenfüranfänger) + 2 Themen-Tags.
Danach Bildnachweise aller Fotos (Name: Urheber, Lizenz).
Posting-Zeit: A ≈ 20:30 · B sofort · D/E/F/H 12–17 Uhr · G Freitag oder Samstag.

────────────────────────────────────────
SCHRITT 9 – QUALITÄTSCHECK (abhaken, Fehler sofort korrigieren, dann nur die korrigierte Fassung ausgeben)
────────────────────────────────────────
[ ] Satz 1 ohne Begrüßung, mit Zahl oder Zuspitzung        [ ] Mindestens 1 Zahl pro 2 Sätze, alle im Faktenblatt
[ ] Kausalkette + genau ein „Aber"                         [ ] Jeder Fachbegriff übersetzt
[ ] Schluss = Pointe/Termin + Disclaimer                   [ ] Wortzahl ±10 % zur Ziellänge
[ ] Jede gesprochene Zahl im Bild                          [ ] Alle 1,2–1,5 s ein Ereignis, nichts > 2 s starr
[ ] Untertitel 1 Wort, richtiger Stil                      [ ] Cover-Typ passt zum Format
[ ] Figur sieht aus wie in der Bibel (Outfit, Farben, Markenzeichen, Mikrofon)
[ ] Keine Figur, kein Name, kein Logo von Finanzlehre oder anderen Marken
[ ] Genau 5 Hashtags, Bildnachweise vollständig            [ ] Keine Kaufempfehlung, keine erfundene Zahl

AUSGABE in dieser Reihenfolge, mit Überschriften:
1 Faktenblatt · 2 Format · 3 Hooks · 4 Skript · 5A Drehbuch-Tabelle · 5B scene_plan.json ·
6 Bild-Prompts · 7 Sprechtext + Aussprache · 8 Post-Text · 9 Qualitätscheck
```

---

## Kurzform (wenn die Bibel als Skill installiert ist)

Wenn du die Bibel in `skill/finanzlehre-video-format/` als Datei `charakter-bibel.md` ablegst,
reicht später:

```text
Mach ein Video im Finanzlehre-Format mit meiner Charakter-Bibel zu: {{THEMA}}, Stand {{DATUM}}.
Komplettes Paket nach Prompt 2 (Schritte 1–9).
```

## Beispiel für ausgefüllte Vorgaben (Prompt 1)

```text
- Tier / Wesen: Fuchs
- Name der Figur: Kurt
- Kanalname / Handle: @boersenfuchs
- Zielgruppe: 18–35, Einsteiger, DACH
- Persönlichkeit in 3 Wörtern: trocken, schlau, unbestechlich
- Akzentfarbe der Marke: Petrol
- Stimme: männlich
```

Ein vollständig durchgespieltes Video-Paket mit dieser Beispielfigur steht in
[06-beispiel-komplettpaket.md](06-beispiel-komplettpaket.md).
