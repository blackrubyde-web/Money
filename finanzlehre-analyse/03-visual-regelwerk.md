# 03 – Visual-Regelwerk (Design-System, Szenen-Grammatik, Animation)

Alle Werte wurden aus den Original-Frames gemessen (1080×1920, 60 fps, HEVC).
Wo „≈" steht, ist der Wert geschätzt, nicht gemessen.

> **Marken-Hinweis:** Die Eule im Anzug, der Name „finanzlehre", das Namensschild und die
> Nebenfiguren „Tendie" und „Uwe" sind die Marke des Kanals. Der Kanal geht aktiv gegen
> Fake-Accounts vor (zwei eigene Videos dazu). Übernimm **Format, Qualität und Mechanik**,
> aber mit **eigenem Maskottchen, eigenem Namen, eigenen Farben-Akzenten**. Überall, wo
> unten „Maskottchen" steht, setzt du deine eigene Figur ein.

---

## 1. Technische Eckdaten

| Merkmal | Wert |
|---|---|
| Format | 9:16, 1080×1920 |
| Framerate | 60 fps (Export), Animation wirkt wie 30 fps mit Easing |
| Länge | Median 77 s; Spanne 13–176 s. News 60–100 s, Deep Dives 110–176 s |
| Audio | AAC Stereo 44,1 kHz, **-9,8 LUFS integriert** (sehr laut, stark komprimiert) |
| Pausen | praktisch keine: < 1 % aller 100-ms-Fenster leiser als -35 dB |
| Visuelle Ereignisse | alle **1,2–1,5 s** etwas Neues (Schnitt, Zoom, Pop-in, Posenwechsel); großer Szenenwechsel alle **4–8 s** |

---

## 2. Drei Design-Generationen (der Kanal hat sich entwickelt)

| Phase | Zeitraum | Look | Median-Views | Save-Rate |
|---|---|---|---|---|
| **P1 „Cartoon-Szenen"** | 05.–22.10. | Komplette KI-Illustration pro Satz (dicke Outlines, satte Farben), Eule *in* der Szene, kleine 2-zeilige Untertitel unten, „LIVE"-Leiste + Breaking-Ticker | 23.100 | 0,69 % |
| **P2 „Weiß + Icons + Duo"** | 22.10.–ca. 06.11. | Reinweißer Hintergrund, 1–2 flache Icons oben, zwei Eulen unten (Dialog), Ein-Wort-Untertitel | 26.300 | 0,92 % |
| **P3 „Sketch-3D + Glas"** (aktuell) | ab ca. 02.11. | Hellgrauer Skizzen-3D-Raum als Kulisse, Header-Leiste, Glas-Karten mit echten Daten, Eule als Moderator mit Kamera-Zooms | **45.100** | 0,83 % |

**Regel:** Baue ausschließlich P3 (News/Analyse) und P2/P3-Duo (Erklärvideos). P1 ist veraltet.

---

## 3. Bildaufbau (Layout-Raster, 1080×1920)

```
y=0     ┌──────────────────────────────┐
        │  Kulisse (Skizze, ~15 % sichtbar über Header)
y=135   ├──────────────────────────────┤  HEADER-LEISTE (h≈85 px)
        │ [Avatar] kanalname   RUBRIK  DATUM │
y=220   ├──────────────────────────────┤
        │                              │
        │   INFO-ZONE (y 260–900)      │  Glas-Karte / Icon / Headline / Foto
        │                              │
y≈960   │   ─ ─ Boden-Horizont ─ ─     │
        │      CAPTION (1 Wort)        │  sitzt immer direkt über dem Kopf
        │        ┌────────┐            │
        │        │MASKOTT-│  y 1000–1600 (Totale) bis 1100–1920 (Close-up)
        │        │  CHEN  │            │
        └──────────────────────────────┘
```

- **Oben = Information, unten = Figur.** Nie überlappen außer im Close-up (Figur ragt dann bis zur Karte).
- **Untere ~300 px bleiben in der Totalen leer** (TikTok-UI liegt dort).
- Alles ist **horizontal zentriert**; Karten 75–85 % Bildbreite.

---

## 4. Farbpalette (gemessen)

| Rolle | Hex | Verwendung |
|---|---|---|
| Hintergrund oben | `#F4F3F8` | kühles Fast-Weiß mit Lila-Stich |
| Hintergrund Boden | `#F0E9EC` | leicht rosé, Boden-Fläche |
| Header links | `#F5E4EA` → rechts `#ECE4D7` | zarter Rosé→Champagner-Verlauf |
| Header-Text | `#28262E` | fast Schwarz |
| Glas-Karte | `#E8E6EE` @ ~70 % + Blur, Rand `#FDFDFF` 2 px | Glassmorphism |
| Caption-Gelb | `#F8DF13` (≈ 248/223/19) | Untertitel, große Zahlen |
| Positiv-Grün | `#329757` | „+3,4 %", „Korrektur statt Crash" |
| Negativ-Rot | ≈ `#E0243A` | „-2,02 %", Pfeile nach unten, Badge-Hintergrund |
| Anzug-Navy | `#1A2B58` | Kleidung der Hauptfigur |
| Soft-Glows auf Karten | Rosa, Mint, Lavendel, Hellblau (Bokeh-Flecken, 10–20 % Deckkraft) | Tiefe in Glas-Karten |

Rot/Grün **nur** für Kursrichtung bzw. Bewertung (gut/schlecht). Gelb **nur** für Captions und „Hero-Zahlen".

---

## 5. Typografie

| Element | Schrift (Anmutung) | Stil |
|---|---|---|
| **Caption (Hauptformat)** | Rundliche Extra-Bold-Grotesk (Typ „Lilita One"/„Luckiest Guy"-artig) | VERSALIEN, Gelb `#F8DF13`, **schwarze Kontur 4–5 px**, weicher Schatten; Höhe ≈ 38 px |
| **Caption (Duo-/Erklärformat)** | Schmale fette Kursive (Typ „Bebas"/„Oswald Bold Italic") | VERSALIEN, **schwarz, ohne Kontur**, kursiv, Höhe ≈ 45 px |
| Header | Inter/SF-artige Grotesk | Rubrik Semibold, Datum Regular grau |
| Hero-Headline (z. B. „S&P 500", „CRASH?") | Fette Grotesk/Condensed in Schwarz, mit Handskizzen-Feeling | 70–110 px, Pop-in mit Overshoot |
| Hero-Zahl („126.398 $", „1,4 BIO. $", „81 MRD. $") | gleiche Caption-Schrift, Gelb mit dunkler Kontur | 90–130 px, darunter Mini-Label in Versalien grau |
| Karten-Titel | Inter Medium, 34–40 px, `#28262E` | „S&P 500 · 3 Monate", „US-Inflation Oktober" |
| Karten-Quelle | Inter Regular, 18–22 px, Grau 50 % | rechts unten: „Prognose, keine Garantie · CNBC 17.11.2026" |
| Erklär-Cover | Condensed Bold, 2 Zeilen: Zeile 1 schwarz, **Schlüsselwort Gelb/Orange** (`#F2B71C`) | „WAS IST EIN / **HEBEL?**" |

---

## 6. Caption-System (Wort-für-Wort)

- **Genau 1 Wort pro Einblendung**, synchron zum Sprechen (Wort-Timestamps aus TTS).
- Zahlen bleiben als ein Token: „1.000", „S&P", „500", „US-ANLEIHEN", „KI-EUPHORIE".
- Position: **immer direkt über dem Kopf der sprechenden Figur** (bewegt sich mit der Kamera mit). Im Duo-Format steht das Wort über der Figur, die gerade spricht → der Zuschauer sieht, wer redet.
- Ein- und Ausblendung hart (kein Fade), gelegentlich 1-Frame-Scale-Pop (100 → 108 → 100 %).
- Keine Satzzeichen außer „?" und „!" am Wortende und „%".
- Kein Hintergrund-Kasten.

---

## 7. Die Hauptfigur (Maskottchen-Spezifikation)

Original: Eule, Chibi-Proportionen (Kopf ≈ 45 % der Körperhöhe), dicke schwarze Outlines, flache Farben, Navy-Anzug, weißes Hemd, schwarze Krawatte, Namensschild am Revers, **Handmikrofon in der rechten Hand** (Reporter-Rolle).

Für dein eigenes Maskottchen gilt dieselbe Bauweise:
- Flat-Cartoon, 4–6 px Outline, keine Verläufe außer weichem Bodenschatten (Ellipse, 15 % Schwarz, unscharf).
- **Requisit Mikrofon** = Rolle „Börsenreporter". Zusätzliches Requisit: Blatt Papier (beim Vorlesen von Zahlen/Meldungen).
- Standard-Gesichtsausdruck: **halb geschlossene, skeptische Augen** („Ich hab das durchschaut"). Das ist die Persönlichkeit.

### Posen-Bibliothek (mindestens diese 18 Zustände)
| # | Pose | wann |
|---|---|---|
| 1 | Neutral, Mikro, freie Hand offen nach außen | Standard-Erzählen |
| 2 | Zeigefinger hoch | „Wichtig:", „Aber:" |
| 3 | Zeigt auf Kamera | Ansprache „du", Follow-CTA |
| 4 | Daumen runter | schlechte Nachricht, Kursverlust |
| 5 | Daumen hoch / Faust | gute Nachricht |
| 6 | Zählt mit Fingern (1, 2, 3) | Aufzählungen |
| 7 | Hand am Kinn (denkt) | Frage, Einordnung |
| 8 | Liest Blatt vor | Zahlen, Zitate, Meldungen |
| 9 | Schaut auf Armbanduhr | Termine, „bis Mittwoch", Uhrzeit |
| 10 | Arm hoch / Jubel | Rekord, Rally |
| 11 | Zwinkern | Pointe, Ironie, „Korrektur statt Crash" |
| 12 | Augen weit aufgerissen + Schreck-Striche über dem Kopf | Schock-Zahl, Crash |
| 13 | Augen zu, glücklich | positiver Abschluss |
| 14 | Skeptischer Seitenblick | „angeblich", Gerücht |
| 15 | Gehen (Walk-Cycle seitlich) | Themenwechsel, Szenenübergang |
| 16 | Achselzucken / beide Hände offen | „Niemand weiß es" |
| 17 | Peace/2 Finger | „zweitens" |
| 18 | Zeigefinger auf Glas-Karte (seitlich) | Datenkarte erklären |

- **Mund**: 2–3 Mundformen (zu, halb, offen) im Sprech-Rhythmus wechseln (Lip-Flap, kein echtes Lip-Sync nötig).
- **Blinzeln** alle 3–5 s.
- **Posenwechsel** mindestens alle 2–3 s.

### Nebenfiguren (Duo-/Trio-Format)
Das Original nutzt ein Ensemble (aus „Mein Kanal vorgestellt"):
| Rolle | Funktion im Skript |
|---|---|
| **Experte** (Hauptfigur, Anzug) | „Antworten & News" – erklärt, korrigiert |
| **Der Neugierige** (helle Figur, grünes T-Shirt) | „Fragen & Storys" – stellt die Zuschauerfrage, staunt |
| **Der Pechvogel/Zocker** (graue Figur, blaues Shirt mit fallendem Chart) | „Tipps & Basics" / der typische Anfängerfehler, will zocken, überschätzt sich |

Baue dir dein eigenes Trio nach dieser Rollenlogik: *Experte – Neugieriger – Zocker*.

---

## 8. Kulissen (Sketch-3D-Räume)

Monochrome, leicht verwaschene Bleistift-/Linienzeichnungen in 3D-Perspektive, ~20–35 % Kontrast, damit Karten davor lesbar bleiben. Immer **Zentralperspektive mit Weg/Teppich zur Figur** (Bühnen-Effekt).

Kulissen-Katalog (passend zum Thema wählen):
| Thema | Kulisse |
|---|---|
| Börse allgemein, Indizes | Säulenfassade Börse (NYSE-artig) |
| Notenbank, Zinsen | Säulengebäude mit Siegel (Fed/EZB-artig) |
| Politik, Senat, Gesetze | Kapitol-Kuppel, Plenarsaal mit Sitzreihen |
| Tech/KI | Serverraum-Gänge, Platine, Neuronen-Wolke |
| Krypto | schwebende Münzen, Dominosteine mit ₿ |
| Rohstoffe/Öl | Förderpumpen, Tanker |
| Konsum/Inflation | Supermarkt-Gang |
| Energie/Strom | Strommasten, Kraftwerke |
| Welt/Regionen | Globus, Landkarten-Silhouette (Deutschland, USA, Welt) mit rotem/grünem Prozent-Badge |
| Firma/Unternehmen | Konferenzraum mit Stühlen, Firmenzentrale |
| Bank/Geld | Tresorraum, Gold-Pyramide |

Partikel als Atmosphäre: fliegende Geldscheine/Papiere (Crash, Fed), Münzen (Krypto), Binär-Code-Regen (Sicherheit/Hacking).

---

## 9. Bildelemente in der Info-Zone

### 9.1 Glas-Karte (das wichtigste Datenelement)
- Weiß-transparente Karte, abgerundet 18–24 px, 2-px heller Rand, Hintergrund-Blur, weiche farbige Bokeh-Flecken.
- Aufbau: **Titel links oben** · **Kontext rechts oben in Grau** (z. B. „Mike Wilson, 17.11.") · **Inhalt** · **Quelle rechts unten in Grau**.
- Inhaltstypen:
  - **Liniendiagramm** (3 Monate / 1 Jahr), Linie zeichnet sich live von links nach rechts; Rekordpunkt grün markiert mit Label „Rekord 7.818,93 (08.10.)", Endpunkt rot mit Wert; Badge oben rechts „-2,02 %" (rot gefüllt, weiße Schrift).
  - **Tabelle** mit Zeilen, die nacheinander erscheinen (z. B. „6 Minustage in Folge": Datum · Schlusskurs · rote Prozent-Pille).
  - **Vergleich Ist vs. Erwartet** mit ✓/✗ („+0,4 % vs. +0,3 % ✗").
  - **Balken** (horizontal, mit Prozent rechts, Farben Gelb/Grün/Rot).
  - **Kennzahl-Zeilen** („Wachstum Juli bis Sept. … +3,4 %").
  - **Zitat-Karte** (Bank/Person + Kernaussage farbig: „Korrektur statt Crash").
  - **Ranking** (1/2/3 mit Logos).
- Karten wachsen **schrittweise** (Zeile für Zeile synchron zum Sprechen), statt komplett zu erscheinen.

### 9.2 Hero-Headline / Hero-Zahl
- Große Zahl/Wort mitten in der Info-Zone, darunter 1-zeiliges graues Mini-Label („REKORDHOCH OKTOBER 2025", „IN NUR 4 STUNDEN").
- Prozent-Badge als rote/grüne Pille daneben.
- Pop-in mit Overshoot (0 → 115 → 100 %, 250 ms).

### 9.3 Icons/Sticker
- Flache Cartoon-Icons mit schwarzer Outline (Stil wie die Figur): Kalender, Uhr, Wecker, Schloss, Glühbirne, Lupe, Paragraf/Hammer, Dokument, Geldsack, Münzstapel, Tresor, Daumen, Warnschild, Pfeil rot nach unten / grün nach oben, Prozent-Zeichen mit Pfeil, Rakete, Lightning.
- Meist **1–2 Icons gleichzeitig**, symmetrisch links/rechts, mit 2–4 Wörtern Label in Versalien darunter („NOCH NICHT BESCHLOSSEN" rot, „KEIN ANTRAG NÖTIG" grün).

### 9.4 Logos und Fotos
- Firmenlogos freigestellt (Nvidia, Google, Microsoft …), oft als Reihe („8 TECH-RIESEN").
- **Personenfotos**: Polaroid-artiger Rahmen (weiß, leichter Schatten), Name + Funktion darunter klein („Jensen Huang · Ex-Nvidia-Chef"). Nur Fotos mit freier Lizenz; **Bildnachweis in die Videobeschreibung** (der Kanal schreibt z. B. „Foto Jensen Huang: …, CC BY 4.0").
- Zitate: in „Anführungszeichen" unter dem Foto, Versalien, darunter Quelle grau („Donald Trump, Truth Social").

### 9.5 Header-Leiste
- Höhe ≈ 85 px bei y ≈ 135–220, Rosé→Champagner-Verlauf, dünne helle Unterkante.
- Links: runder Avatar 64 px + Kanalname.
- Rechts: **RUBRIK** (Semibold) + Datum (grau). Rubriken im Original: `BÖRSENNEWS`, `WOCHENVORSCHAU 30.11.–4.12.2026`, `DEEP DIVE`, `BREAKING`, `SPEZIAL`, `BÖRSENGANG`, `KI IM ALL` (Themen-Rubrik ad hoc).
- Leiste ist in **jedem Frame** sichtbar (außer Cover-Frame und Duo-Erklärvideos).

### 9.6 Datums-/Termin-Chip
In der Wochenvorschau: kleiner weißer Chip oben mittig „MONTAG 30.11." / „DIENSTAG 1.12.", wechselt mit dem Tag. Uhrzeiten groß: „20:00 UHR", „NACH 22 UHR", „14:30 UHR".

---

## 10. Kamera & Bewegung

| Mittel | Spezifikation |
|---|---|
| **3 Einstellungsgrößen** | Totale (Figur ≈ 30 % Bildhöhe, ganzer Körper, viel Kulisse) · Halbnah (Figur ab Knie, ≈ 45 %) · Close-up (Kopf + Brust füllen untere Hälfte) |
| Wechsel | Harter Schnitt **oder** schneller Push-in (300–500 ms, ease-out). Close-ups für Pointen, Schock-Zahlen und Ansprache |
| Rhythmus | Muster ≈ Totale → Halbnah → Close-up → Totale (neues Thema) |
| Element-Ein-/Ausblendung | Scale-Pop (Overshoot) rein, Shrink-to-zero raus; Glas-Karten: Blur→scharf + leichtes Hochgleiten (20 px) |
| Diagramme | Linie zeichnet sich in 0,8–1,5 s; Tabellen-Zeilen erscheinen im Sprechtakt |
| Figur | Walk-Cycle bei Themenwechsel (läuft ins Bild / zur Mitte); Posenwechsel alle 2–3 s |
| Partikel | langsam fallende Scheine/Münzen in Crash-/Geld-Szenen |
| Kulissenwechsel | harter Schnitt, immer zusammen mit Themenwechsel im Skript |

**Goldene Regel:** Kein Bildzustand steht länger als **~1,5 s** unverändert.

---

## 11. Cover-Frame (Frame 0 = Profil-Thumbnail)

Der Kanal macht das **erste Frame zum Thumbnail**, damit das Profil-Raster einheitlich aussieht:

### A) Tägliche Börsennews & Wochenvorschau → „LIVE-Studio-Cover"
- Volle Cartoon-Illustration (P1-Stil): Börsen-Säulenfassade, **orange-roter Sonnenuntergangshimmel** mit gelben Wolken, US-Flagge, Laterne, Treppe; Figur frontal mit Mikro.
- Oben: Navy-Leiste mit rotem **„LIVE"**-Badge (kursiv), „@KANALNAME", rechts „BÖRSENNEWS".
- Titel in Gelb-Kursiv mit schwarzer Kontur, animiert in Phrasen: „ALLES WAS / HEUTE AN DER" → „BÖRSE / PASSIERT IST" → „IN 60s" (Wochenvorschau: „AN DER BÖRSE / NÄCHSTE WOCHE" + Datumsbereich).
- Datum klein oben („03. Dezember 2026").
- Unten: **„BREAKING"-Ticker** mit 6 Kurz-Schlagzeilen des Tages (2 Zeilen: Name weiß / Stichwort gelb), z. B. „NVIDIA – CHIP-EXPORTE | BITCOIN – KURSSTURZ".
- Dauer im Video: ≈ 2 s, dann Schnitt in die Sketch-Welt.

### B) Erklär-/Deep-Dive-Video → „Frage-Cover"
- Weißer Hintergrund, Frage in 2 Zeilen Condensed Bold: schwarz + **Schlüsselwort gelb** („WAS IST EIN / HEBEL?", „WER VERDIENT / AM KI-BOOM?", „BILLIGE AKTIE?" + „5 € VS 500 €").
- 1–3 Icons darunter, unten Duo-Figuren.

### C) Breaking/Story → kein Cover, startet direkt mit Hero-Element (Foto + Badge oder Hero-Zahl).

---

## 12. Schluss-Sequenz (Outro, ≈ 2–3 s)

1. Letzter Satz + ggf. „Keine Anlageberatung" (als Caption mitgesprochen).
2. Info-Zone: runder Avatar-Kreis + Kanalname fett + roter **„+ FOLGEN"**-Button (TikTok-Pink `#FE2C55`-artig).
3. Button wird „geklickt" → wechselt zu grauem **„GEFOLGT"**.
4. Darunter klein: „KEINE ANLAGEBERATUNG".
5. Figur zeigt mit Finger auf die Kamera (Pose 3).

---

## 13. Duo-Format (Erklärvideos) – Abweichungen

- Kein Header (oder nur dezent), **reinweißer Hintergrund**.
- Zwei Figuren unten nebeneinander, angeschnitten (Brust aufwärts), Experte rechts mit Mikro.
- Caption: schwarze Kursive über dem Kopf des Sprechers.
- Oben: Abschnitts-Titel in Versalien mit Mini-Icon („BEREICH 1: GAS", „EIN HEBEL VON 10", „JEDEN TAG ZINSEN") + Glas-Karte mit Rechenbeispiel.
- Zwischendurch reine Daten-Vollbilder (Figuren ausgeblendet), dann wieder Dialog.
- Reaktionsmimik der zuhörenden Figur (Staunen, Augenrollen, Fragezeichen über dem Kopf) ist Pflicht.
