# RELIEFON

Ein mechanischer Plattenspieler für Formen. Die gedruckte Platte trägt 49 Höhenrillen. 49 Stifte fahren darin auf und ab (0 bis 8 mm) und zeigen einen Film aus acht Reliefbildern. Eine Kurbelumdrehung ist ein Bild. Kein Strom, keine Schrauben, keine Stützen.

## Zuerst: die Laufprobe (rund 34 Minuten)

`laufprobe_D4` und `stift_D4` drucken. Der Stift muss durch sein Eigengewicht ins Loch fallen und wieder herausrutschen. Tut er das nicht, Loch von Hand mit einem 5-mm-Bohrer nachgehen oder im Slicer die Loch-Kompensation (X-Y hole compensation) um 0,05 bis 0,1 mm erhöhen. Erst dann die großen Teile starten.

## Drucken (P1S, 0,4-mm-Düse, 0,2-mm-Schichten, PLA, keine Stützen)

| Datei in DRUCK/ | Farbe | Füllung | Gramm | Zeit |
|---|---|---|---|---|
| druck_sockel | Anthrazit | 12 % | 127 | 4:40 h |
| druck_kassette | Anthrazit | 12 % | 118 | 5:39 h |
| druck_platte_YALLA | Rot | 12 % | 219 | 8:38 h |
| druck_kurbel | Creme | 60 % | 24 | 1:34 h |
| druck_stifte_alle | 4 Farben | 100 %, 3 mm Brim | 156 | 7:23 h |
| extra: druck_platte_ARCADE | Rot | 12 % | 209 | 8:21 h |
| extra: druck_platte_OZEAN | Rot | 12 % | 221 | 9:36 h |

Gerechnet mit 2 Wänden. Ein Gerät mit einer Platte: 644 g, 27:54 h. Gerechnet mit PrusaSlicer und `quelle/p1s.ini`, nicht mit Bambu Studio.

Die Platte misst 249,5 mm. Ohne Rand (Skirt/Brim) drucken und mittig auflegen.

**Farbwechsel der Stifte:** Start Creme, ab 1,2 mm Gelb (Schicht 7), ab 4,2 mm Orange (Schicht 22), ab 7,2 mm Rot oder Pink (Schicht 37). Geht mit AMS oder Pause.

## Zusammenbau

1. Jeden Stift trocken in seinem Loch prüfen.
2. Stiftschäfte und Rillen mit Kerzenwachs oder PTFE-Trockenspray einreiben. Pflicht.
3. Platte auf den Sockel legen und drehen, bis die Feder im Rand klickt.
4. Kurbelrad aufstecken. Es greift über den Plattenrand, also immer nach der Platte.
5. Kassette auf die drei Säulen setzen.
6. Stifte einstecken. Die Kennung unter dem Kopf (A1 bis G7) steht auch in der Zelle.

Plattenwechsel: Kassette mit Stiften abheben, Kurbelrad abziehen, Platte tauschen.

## Geprüft, am Rechner

- Alle Körper geschlossen, STEP wieder eingelesen und gültig.
- Alle drei Platten gegen alle 49 Stifte über eine volle Umdrehung (48 Stellungen): keine Überschneidung.
- Zahnluft 0,28 mm, Stift zu Kassette mindestens 0,25 mm, Stift zu Stift 0,4 mm.
- Kraftsimulation an der steilsten Rampe (24,2 Grad): läuft bei Reibwert 0,3 und 0,4, klemmt bei 0,5 und 0,6.

## Nicht geprüft

Das Gerät wurde noch nie gedruckt. Die Federkraft der Bildraste und das Laufgefühl sind nur gerechnet. Die innersten Stifte erreichen bei harten Wechseln bis zu 1,4 mm weniger Hub. Lass die Konstruktion vor dem Gebrauch von jemandem mit Erfahrung ansehen, besonders wenn Kinder damit spielen: Die Stifte sind Kleinteile.

## Eigene Platte

Im Plattenstudio malen und als STL laden. Für STEP den Film sichern, als `film.json` neben die Skripte legen, dort die Ordner `step` und `stl` anlegen und `bash ser.sh EIGEN` starten (Python mit cadquery, trimesh, scipy, manifold3d).
