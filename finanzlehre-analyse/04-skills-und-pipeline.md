# 04 – Skills & Produktions-Pipeline

Was Claude können (bzw. als Skill/Tool haben) muss, um Videos auf diesem Niveau **vollautomatisch
aus einem Thema** zu bauen. Pro Skill: Zweck, Input/Output, Qualitätskriterium.
In Klammern: passende vorhandene Skills/Tools in dieser Umgebung.

---

## Übersicht der Pipeline

```
THEMA
  │
  ├─ S1  Finanz-Recherche & Faktencheck ──► Faktenblatt (Zahlen + Quellen + Datum)
  ├─ S2  Format-Wahl & Hook-Engineering ──► Format + 3 Hook-Varianten
  ├─ S3  Skript-Writing (Regelwerk 02) ────► Skript (Sätze, Wortzahl, Timing)
  ├─ S4  Szenen-/Shot-Planung ─────────────► scene_plan.json (pro Satz: Kulisse, Hero, Karte, Pose, Zoom)
  ├─ S5  Daten-Visualisierung ─────────────► Karten-Daten (Charts, Tabellen, Badges)
  ├─ S6  Voiceover mit Wort-Timestamps ────► voice.wav + words.json
  ├─ S7  Asset-Bibliothek (einmalig) ──────► Maskottchen-Posen, Kulissen, Icons, Cover-Vorlage
  ├─ S8  Motion-Rendering (Remotion) ──────► video.mp4 1080×1920 60 fps
  ├─ S9  Audio-Mastering ──────────────────► -10 LUFS, Sounddesign
  ├─ S10 QA (automatisch + visuell) ───────► Prüfbericht
  ├─ S11 Caption, Hashtags, Bildnachweise ─► post.json
  └─ S12 Publishing & Serien-Planung ──────► geplanter Post (bundle.social)
```

---

## S1 – Finanz-Recherche & Faktencheck
**Zweck:** Aktuelle, belegte Zahlen zum Thema – das Fundament der Glaubwürdigkeit.
- Kursdaten (Index-/Aktienstände, Tages-%, 3-Monats-Verlauf, Rekordhoch + Datum), Makrodaten (Inflation Ist vs. Erwartung, Zinsen, Arbeitsmarkt), Termine (Earnings, Notenbank, Anhörungen) mit Uhrzeit **deutscher Zeit**.
- Mind. 2 unabhängige Quellen pro Kernzahl; Datum jeder Zahl festhalten.
- Historische Einordnung finden (z. B. „Wie oft gab es seit 1950 X?").
- Experten-/Bankmeinung mit Name + Datum (für Zitat-Karte).
- Lizenzfreie Personenfotos (Wikimedia Commons, CC BY) inkl. Nachweis-String.
- **Output:** `fakten.json` → `[{aussage, zahl, einheit, quelle, datum, sicherheit: bestätigt|bericht|prognose}]`
- **Tools:** WebSearch (extended für Kursdaten/aktuelle Ereignisse), `equity-research:*` (earnings, catalysts, sector), `social-media-skills:content-research-and-sourcing`, `social-media-skills:data-and-original-research`.
- **Qualität:** Keine Zahl ohne Quelle. Prognosen markiert. Bei Widerspruch: konservative Zahl + „rund".

## S2 – Format-Wahl & Hook-Engineering
**Zweck:** Richtiges Format (6.1–6.8 aus Regelwerk 02) + stärkster Einstieg.
- Entscheidungsbaum: Tagesereignis mit Kursreaktion → Breaking/Story · Person im Fokus → Saga · Produkt/Aktie + Zeitpunkt → „Lohnt sich?" · Trend → „Wer profitiert?" (Serie) · Begriff/Mythos → Duo-Erklär · Termine → Wochenvorschau.
- 3 Hook-Varianten nach der Hook-Bibliothek, Bewertung nach: Zahl drin? Angst/Neugier? ≤ 12 Wörter? Visuell belegbar?
- **Tools:** `social-media-skills:hook-writer`, `social-media-skills:tiktok-script`, `social-media-skills:viral-reverse-engineering`.

## S3 – Skript-Writing
**Zweck:** Sprechtext nach [02-skript-regelwerk.md](02-skript-regelwerk.md).
- Zielwortzahl = Ziellänge × 3,5. Sätze ≤ 15 Wörter, 1 Info pro Satz, Kausalkette, ein „Aber", Pointe/Termin am Ende, Disclaimer.
- Zahlen in Sprechform + parallel in Anzeigeform („rund fünf Prozent" ↔ Karte „4,98 %").
- Duo-Format: Rollen-Tags `[EXPERTE]`, `[NEUGIERIG]`, `[ZOCKER]`.
- **Tools:** `social-media-skills:short-form-video-script`, `social-media-skills:educational-content-and-how-to`, `social-media-skills:storytelling-and-narrative`, `copywriting-kit:copy-edit`.

## S4 – Szenen-/Shot-Planung
**Zweck:** Jeden Satz in Bilder übersetzen – ein visuelles Ereignis alle ~1,5 s.
- Pro Satz: `kulisse`, `hero` (karte|zahl|headline|icons|foto|logo-reihe), `elemente[]` mit Einblende-Wort, `pose`, `einstellung` (totale|halbnah|closeup), `uebergang` (schnitt|pushin|walk).
- Regeln: neue Kulisse = neues Kapitel; Zahl gesprochen → Zahl sichtbar (spätestens beim Wort); Close-up auf Pointen/Schockzahlen; Pose passt zur Aussage (Posen-Tabelle in 03).
- **Output:** `scene_plan.json` (Schema im Master-Prompt).
- **Tools:** `social-media-skills:scripting-and-storyboarding`.

## S5 – Daten-Visualisierung
**Zweck:** Glas-Karten mit echten Daten.
- Kartentypen: Linienchart (mit Rekordmarke + Endwert + %-Badge), Tabelle mit Zeilen-Reveal, Ist-vs-Erwartet mit ✓/✗, horizontale Balken, Kennzahl-Zeilen, Zitat-Karte, Ranking, Timeline (Mo–Fr), Rechenbeispiel (100 € × 10 = 1.000 €).
- Farben: Grün nur positiv, Rot nur negativ, Gelb für Hero-Zahlen. Quelle unten rechts.
- **Tools:** `dataviz` (Lesbarkeit, Farblogik), Remotion-Komponenten (S8).

## S6 – Voiceover mit Wort-Timestamps
**Zweck:** Schnelle, klare, pausenlose Sprecherstimme + exakte Wortzeiten für Captions/Animation.
- Deutsche, junge, männliche Nachrichtenstimme (oder eigene), Tempo 200–230 WPM, Stabilität hoch, kaum Emotion-Schwankung.
- Pausen > 150 ms nachträglich kürzen (Silence-Trim), Satzgrenzen ~80 ms.
- Duo: zweite Stimme (höher/jünger) für Neugierigen/Zocker.
- TTS mit Zeichen-/Wort-Alignment (z. B. ElevenLabs „with timestamps") → `words.json` `[{wort, start, ende}]`.
- Aussprache-Lexikon: „S&P 500" → „S und P fünfhundert", „Nvidia" → „En-vidia", „DAX", „EZB", „Fed", Firmennamen.
- **Tools:** `social-media-skills:ai-voiceover`.

## S7 – Asset-Bibliothek (einmalig aufbauen, dann wiederverwenden)
**Zweck:** Konsistenz. Das Original sieht in jedem Video gleich aus, weil es dieselben Assets nutzt.
- **Maskottchen-Sheet** (eigene Figur!): ≥ 18 Posen × 3 Mundformen × Augen offen/zu, transparente PNGs, gleiche Outline-Stärke, gleiche Lichtrichtung. Zusätzlich Walk-Cycle (6–8 Frames).
- **Nebenfiguren** (Neugieriger, Zocker) je 10 Posen, Brustbild.
- **Kulissen** (12+): Börse, Notenbank, Kapitol/Plenarsaal, Serverraum, Supermarkt, Kraftwerk, Ölfeld, Tresor, Konferenzraum, Globus, Deutschland-Karte, USA-Karte – Sketch-3D, monochrom, Zentralperspektive.
- **Icon-Set** (60+): Kalender, Uhr, Schloss, Glühbirne, Lupe, Hammer, Dokument, Geldsack, Münzen, Goldbarren, Tresor, Daumen ↑↓, Warnschild, Pfeile, Prozent, Rakete, Blitz, Server, Batterie, Solarpanel, Atomkraftwerk, Öl-Fass, Einkaufswagen, Flaggen …
- **Cover-Vorlagen:** „LIVE-Studio" (Tagesnews/Woche) + „Frage-Cover" (Erklär).
- **Endkarte:** Avatar + Name + Follow→Gefolgt-Animation.
- **Tools:** `social-media-skills:image-prompt`, `social-media-skills:nano-banana` (Charakter-Konsistenz mit Referenzbild), `social-media-skills:flux`, `social-media-skills:ai-image-editing` (Freistellen), `social-media-skills:design-and-templates`.

## S8 – Motion-Rendering (Remotion)
**Zweck:** Aus `scene_plan.json` + `words.json` + Assets das fertige Video rendern – deterministisch und wiederholbar.
- Komponenten: `<Header rubrik datum/>`, `<WordCaption words style="yellow|black"/>` (über Figurenkopf verankert), `<Mascot pose mouth blink camera/>` (Lip-Flap aus Audio-Amplitude), `<Backdrop name/>`, `<GlassCard type data/>`, `<LineChart draw/>`, `<HeroNumber/>`, `<IconPop/>`, `<PhotoCard/>`, `<Cover type/>`, `<EndCard/>`, `<Particles type/>`.
- Animation: Spring-Pop mit Overshoot (Elemente), Blur→scharf (Karten), Push-in 300–500 ms (Kamera), Linie zeichnet 0,8–1,5 s.
- Export 1080×1920, 60 fps, H.264/HEVC, hohe Bitrate.
- **Tools:** `remotion:remotion-create`, `remotion:remotion-best-practices`, `remotion:remotion-captions`, `remotion:remotion-render`, `motion-reel:motion-reel`.

## S9 – Audio-Mastering & Sounddesign
- Loudness-Normalisierung auf **-10 LUFS** integriert, True Peak -1 dBTP, Kompressor auf Stimme.
- Optional: sehr leises Musikbett (-28 bis -32 dB unter Stimme), Whoosh bei Kulissenwechsel, „Pop" bei Hero-Zahlen, Kassen-/Ding-Sound bei Follow-Klick.
- **Tools:** `ffmpeg-llm:ffmpeg` (loudnorm, silenceremove, amix), `social-media-skills:ai-music-and-sound` (lizenzsichere Musik).

## S10 – QA
Automatisch:
- Länge ±10 % vom Ziel, Wörter/s 3,2–3,9, Stille-Anteil < 2 %, Loudness -11…-9 LUFS.
- Jedes Zahlen-Token im Skript hat ein sichtbares Element (`scene_plan` prüfen).
- Max. Standbild-Dauer ≤ 2 s (Scene-Detection auf dem Render).
- Untere 300 px frei in Totalen, Caption nie über Karte.
Visuell (Claude schaut Frames an): 1 Frame/2 s als Kontaktabzug, Lesbarkeit, Rechtschreibung der Karten, Logo-Korrektheit.
- **Tools:** `watch-video:watch-video` (Kontaktabzug des eigenen Renders), `ffmpeg-llm:ffmpeg`.

## S11 – Caption, Hashtags, Bildnachweise
- Formel: `[Titel/Hook]. Jeden Tag Börsennews. [Disclaimer + eigene Position] #börse #aktien #finanzen #[thema1] #[thema2] [Bildnachweise]` – **genau 5 Hashtags**.
- Ratgeber-Themen: zusätzlich kurze Pro/Contra-Liste in der Beschreibung.
- **Tools:** `social-media-skills:caption-writer`, `social-media-skills:hashtag-strategy`.

## S12 – Publishing & Serien-Planung
- Rhythmus: täglich 1× Börsennews (~20:30 Uhr), 1× Story/Liste/Erklär (12–17 Uhr), Wochenvorschau Fr/Sa, Breaking sofort.
- Serien: „Teil 1–4", Personen-Sagas, Countdown zu Terminen.
- Posting über bundle.social (im Repo bereits genutzt: `tools/schedule-tiktok.py`).
- **Tools:** `social-media-skills:tiktok-video-publishing`, `social-media-skills:content-calendar`, `social-media-skills:batch-content-plan`, `social-media-skills:analytics-and-reporting`.

---

## Minimal-Setup, um sofort zu starten

1. Eigenes Maskottchen + Namen festlegen (nicht die Eule/„finanzlehre").
2. Asset-Bibliothek S7 einmal generieren (1–2 Tage Arbeit, danach wiederverwendbar).
3. Remotion-Projekt mit den Komponenten aus S8 aufsetzen.
4. TTS-Zugang mit Timestamps (S6).
5. Danach pro Video nur noch: **Master-Prompt + Thema** → Faktenblatt → Skript → scene_plan → Render → QA → Post.
