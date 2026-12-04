# @finanzlehre – komplette Kanal-Zerlegung + Regelwerk + Master-Prompt

Ziel: Mit **einem Prompt + einem Thema** ein TikTok-Video in derselben Qualität, demselben Aufbau
und derselben Skript-Logik produzieren wie der Kanal @finanzlehre (47k Follower in 2 Monaten,
7,2 Mio. Views auf 136 Videos).

## Wie die Analyse gemacht wurde
- Alle 136 öffentlichen Videos + Metadaten (Views, Likes, Saves, Shares, Kommentare, Uhrzeit, Beschreibung) heruntergeladen.
- Jedes Video als Kontaktabzug (30 Frames) + chronologisches Mosaik aller Erst-Frames und Header-Leisten angesehen.
- Skripte über die eingebrannten Wort-für-Wort-Untertitel per OCR rekonstruiert (Transkriptions-Modelle waren in der Umgebung nicht erreichbar).
- Audio vermessen (Loudness, Pausen), Schnittfrequenz per Szenenerkennung gemessen, Farben aus Frames gesampelt.

## Dateien
| Datei | Inhalt |
|---|---|
| [01-kanal-analyse.md](01-kanal-analyse.md) | Zahlen, Content-Säulen, Top-Videos, Design-Phasen, Posting-System, Caption-Formel, Vertrauens-Mechaniken |
| [02-skript-regelwerk.md](02-skript-regelwerk.md) | 12 harte Regeln, Sprache/Tempo, Hook-Bibliothek, Übergänge, Schlüsse, 8 Format-Baupläne, Checkliste |
| [03-visual-regelwerk.md](03-visual-regelwerk.md) | Layout-Raster, Farben (Hex), Typo, Caption-System, Maskottchen-Posen, Kulissen, Glas-Karten, Kamera, Cover, Endkarte |
| [04-skills-und-pipeline.md](04-skills-und-pipeline.md) | Die 12 Skills, die Claude braucht, + Produktions-Pipeline + passende vorhandene Skills |
| [05-master-prompt.md](05-master-prompt.md) | **Der eine Prompt** (Thema rein → Faktenblatt, Skript, scene_plan.json, Sprecher, Post-Text, QA) |
| [06-beispiel-komplettpaket.md](06-beispiel-komplettpaket.md) | Ein vollständig durchgespieltes Beispiel-Ergebnis des Master-Prompts |
| [07-prompt-eigener-charakter.md](07-prompt-eigener-charakter.md) | **Der genaue Prompt mit eigenem Charakter**: Charakter-Bibel (einmalig) + Video-Prompt mit Sekunde-für-Sekunde-Drehbuch und Bild-Prompts |
| [08-upgrade-prompt-bestehender-chat.md](08-upgrade-prompt-bestehender-chat.md) | Upgrade-Prompt zum Einfügen in einen bestehenden Produktions-Chat |
| [skill/finanzlehre-video-format/SKILL.md](skill/finanzlehre-video-format/SKILL.md) | Als Claude-Skill installierbar (`.claude/skills/`) |
| [transkripte/](transkripte/) | Rekonstruierte Original-Skripte mit Zeitmarken und Bildbeschreibung |
| [daten/videos.csv](daten/videos.csv) | Alle 136 Videos mit Kennzahlen |

## Schnellstart
1. Eigenes Maskottchen + Kanalnamen festlegen (die Eule „finanzlehre" ist eine fremde Marke – Format übernehmen, nicht die Figur).
2. Mit Prompt 1 aus `07-prompt-eigener-charakter.md` die Charakter-Bibel erstellen, dann pro Video Prompt 2 mit `THEMA` und `DATUM` ausfüllen.
3. Für das Rendern: Pipeline aus `04-skills-und-pipeline.md` (Remotion + TTS mit Timestamps).

## Grenzen der Analyse
- Stimme konnte nicht angehört werden; Aussagen dazu stammen aus Messungen (Tempo, Pausen, Lautheit), nicht vom Hören.
- OCR verschluckt kurze Füllwörter; rekonstruierte Skripte sind sinngemäß ergänzt und markiert.
- Follower-/Like-Zahlen sind der Stand vom 04.12.2026.
