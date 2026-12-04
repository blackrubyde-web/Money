---
name: boersenreporter-video
description: Produziert aus einem Börsen-/Finanzthema ein komplettes TikTok-Video-Paket im Format "animierter Börsenreporter" (analysiert nach @finanzlehre) – Faktenblatt, Format-Wahl, Hooks, Skript mit Timing, scene_plan.json für Remotion, Sprecher-Anweisung, Post-Text und QA. Verwenden bei "Mach ein Börsenvideo zu …", "Tagesnews heute", "Wochenvorschau", "Erklärvideo zu …", "Wer profitiert von …".
---

# Börsenreporter-Video (Format nach @finanzlehre-Analyse)

Lies vor jeder Produktion diese Dateien im Ordner `finanzlehre-analyse/` des Repos:
1. `02-skript-regelwerk.md` – Skriptregeln, Hook-Bibliothek, Format-Baupläne
2. `03-visual-regelwerk.md` – Layout, Farben, Typo, Posen, Kulissen, Karten, Kamera, Cover, Endkarte
3. `05-master-prompt.md` – Ablauf + JSON-Schema (verbindlich)
4. `transkripte/` – rekonstruierte Original-Skripte als Stil-Referenz (nicht kopieren)

## Ablauf
1. **Eingaben klären** (nur wenn fehlend): Thema, Datum, eigenes Maskottchen/Kanalname. Fehlt das Maskottchen, Platzhalter `[MASKOTTCHEN]` verwenden – niemals die Eule/„finanzlehre"/„Tendie"/„Uwe" als eigene Marke ausgeben.
2. **Recherche** mit Web-Suche: jede Zahl mit Quelle + Datum + Status. Keine erfundenen Zahlen.
3. **Format wählen** (A–H aus dem Master-Prompt) und begründen.
4. **3 Hooks** → besten wählen.
5. **Skript** nach den 12 harten Regeln; Wortzahl = Ziellänge × 3,5.
6. **scene_plan.json** nach Schema; jede Zahl sichtbar, alle ~1,5 s ein visuelles Ereignis.
7. **Sprecher-Anweisung** inkl. Aussprache-Liste.
8. **Post-Text** mit genau 5 Hashtags und Bildnachweisen.
9. **QA-Checkliste** abarbeiten, Fehler korrigieren, dann ausgeben.

## Wenn gerendert werden soll
- Remotion-Skills laden (`remotion:remotion-create`, `remotion:remotion-captions`, `remotion:remotion-render`).
- Komponenten gemäß `04-skills-und-pipeline.md` (S8). Assets aus der eigenen Bibliothek (S7).
- Audio: TTS mit Wort-Timestamps → Captions; Mastering -10 LUFS (`ffmpeg-llm:ffmpeg`).
- Render prüfen mit `watch-video:watch-video` (Kontaktabzug) gegen die QA-Liste.

## Nie
- Begrüßung, „wir", „Leute", Emojis im Video, Kaufaufforderung, Kursziele, erfundene Zahlen, fremde Marken/Figuren als eigene, Fotos ohne Lizenz.
