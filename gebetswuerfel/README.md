# Gebetswürfel – 100 mm, 6 Wechselrahmen mit Clip

![zusammengebaut](bilder/1_zusammengebaut.png)

Ein Würfel für Tischgebete. Auf jeder der 6 Seiten klipst ein Rahmen bündig ein,
der ein laminiertes Gebetskärtchen hält. Zum Wechseln hebelst du den Rahmen
mit dem Fingernagel an der Mulde heraus, tauschst das Kärtchen und drückst
den Rahmen wieder ein, bis er klickt.

## Das Clip-System

| | |
|---|---|
| ![Rahmen abgenommen](bilder/2_rahmen_abgenommen.png) | ![Clip-Schnitt](bilder/5_clip_schnitt.png) |

- **Bündige Tasche:** Jede Würfelseite hat eine 3 mm tiefe Tasche (84 × 84 mm). Der
  Rahmen ist genau 3 mm dick und schließt deshalb bündig mit der Würfelfläche ab. Rundum
  bleibt eine 0,2 mm feine Schattenfuge.
- **4 Federhaken pro Rahmen:** Sie sitzen paarweise an zwei gegenüberliegenden Kanten.
  Jeder Haken ist ein 10,5 mm langer und 1,4 mm dicker Federarm mit einer 0,8 mm
  vorstehenden Rastnase. Beim Eindrücken gleitet die Nase über eine Einführschräge, und der Arm
  federt 0,6 mm nach innen (ca. 1,6 % Dehnung, also unkritisch). Unten rastet die
  Nase in eine Hinterschneidung im Würfel ein.
- **Lösbare Rastung:** Die Rastfläche ist um etwa 32° geneigt. Der Rahmen sitzt deshalb fest und
  klappert nicht, lässt sich aber mit Fingerzug wieder lösen, ohne dass etwas bricht.
- **Keine Kollisionen:** Jede der 12 Würfelkanten wird von genau einer Seite für ihre
  Haken genutzt. Deshalb kommen sich die Schlitze benachbarter Seiten nie in die Quere (im
  Skript geprüft: 0 mm³ Überschneidung).
- **Fingermulden:** An den beiden hakenfreien Kanten jeder Seite ist eine kleine Mulde,
  unter die ein Fingernagel passt. Dort zuerst anheben, dann den Rahmen abziehen.
- **Kärtchen-Aufnahme:** Auf der Rahmen-Unterseite ist eine 0,8 mm tiefe Vertiefung von
  76,6 × 76,6 mm. Das Kärtchen liegt darin und ist zwischen Rahmen und
  Würfel eingeklemmt. Sichtbar ist ein Fenster von 68 × 68 mm mit Fase.

  ![Rahmen Unterseite](bilder/4_rahmen_unterseite.png)

## Teile (Ordner `stl/`, schon druckfertig ausgerichtet)

| Datei | Anzahl | Hinweis |
|---|---|---|
| `wuerfel_haelfte_2x_drucken.stl` | **2×** | identische Hälften, Trennfläche liegt auf dem Druckbett, keine Stützen nötig |
| `rahmen_6x_drucken.stl` | **6×** | Sichtseite liegt auf dem Druckbett, Haken zeigen nach oben |
| `stift_4x_drucken.stl` | **4×** | Ø 4 mm Passstifte zum Ausrichten der Hälften (alternativ Filamentstücke oder Holzdübel Ø 4) |
| `zusammenbau_vorschau.stl` | – | nur zum Ansehen |

![Würfelkörper](bilder/3_wuerfelkoerper.png)

## Druckeinstellungen

- **Rahmen: am besten PETG** (federt besser). PLA geht auch, die Haken sind dann etwas
  spröder. Holz-PLA oder ein dunkles Braun vor einem hellen Würfel sieht sehr edel aus.
  Schichthöhe 0,16 bis 0,2 mm, 3 Wandlinien (damit die Haken vollwandig werden),
  keine Stützen. Ein texturiertes PEI-Bett gibt der Rahmen-Front eine schöne Struktur.
- **Würfelhälften:** PLA oder PETG, 0,2 mm, 3 Wände, 10–15 % Gyroid-Infill, keine Stützen.
  Die Taschen-Oberkanten der Seitenflächen sind kurze 3-mm-Überhänge. Die Schlitze sind
  kleine Brücken, das schafft jeder Drucker. Pro Hälfte etwa 120–140 g (bei 15 % Infill).
- Druckbett: Eine Hälfte braucht 100 × 100 mm, ein Rahmen 85 × 84 mm.

## Zusammenbau

1. Die 4 Stifte in die Löcher einer Hälfte stecken.
2. Die Trennflächen dünn mit Sekundenkleber (oder 2K-Kleber) bestreichen, die zweite
   Hälfte aufsetzen und zusammenpressen. Die Klebefuge liegt in einer bewusst gesetzten
   umlaufenden Schattenfuge und ist kaum zu sehen.
3. Probelauf: Einen Rahmen ohne Kärtchen eindrücken. Er muss hörbar klicken. Sitzt er zu
   stramm, die Rastnasen mit Schleifpapier leicht brechen. Sitzt er zu lose, mit 0,1 mm
   weniger `CLR` oder 0,1 mm mehr Nase (`NOSE_OUT`) neu erzeugen.

## Kärtchen

- Vorlage: `kaertchen_vorlage.html` im Browser öffnen, Texte anklicken und ändern, dann auf A4 mit
  **100 % Skalierung** drucken. Eine fertige PDF mit 6 klassischen Tischgebeten liegt als
  `kaertchen_vorlage.pdf` bei.
- Papier auf **70 × 70 mm** ausschneiden und in eine normale Laminierfolie (2 × 80–125 µm) legen.
  Danach die Folie auf **76 × 76 mm** zuschneiden, so bleibt rundum ein 3 mm geschlossener Rand.
  Ecken leicht abrunden.
- Text innerhalb von etwa 62 × 62 mm halten, denn sichtbar sind 68 × 68 mm.

**Kärtchen wechseln:** Rahmen an der Fingermulde aushebeln, Kärtchen tauschen, dann den Rahmen
mit den Haken passend zu den Schlitzen aufsetzen und eindrücken, bis er klickt. Der Rahmen
passt nur in zwei Lagen (180° gedreht). Die Haken zeigen dir, wie herum er gehört.
Für die Seitenflächen hat es sich bewährt, das Kärtchen zuerst in die Rahmen-Unterseite zu
legen, dann sitzt es zentriert.

## Anpassen

Alles ist parametrisch in `gebetswuerfel.py` (Python, `pip install manifold3d trimesh`):

```bash
python3 gebetswuerfel.py   # erzeugt alle STLs in ./stl neu
```

Beispiele: Spiel `CLR`, Rastnase `NOSE_OUT`, Kartengröße `CARD`, Fenster `WINDOW`.
Wenn du die Würfelgröße `S` änderst, müssen Taschen-, Karten- und Hakenmaße
mitwachsen. Danach meldet das Skript in der Ausgabe, ob alle Teile dicht (watertight) sind.
