# KNOSPE – der Drehturm mit 12 Schubladen

Deckel gegen den Uhrzeigersinn drehen: sechs Schubladen fahren gleichzeitig heraus. Im Uhrzeigersinn: die anderen sechs. In der Mitte ist alles zu.
Durchmesser 160 mm, Höhe 137 mm. Jede Schublade fährt 41 mm heraus, etwa drei Viertel ihrer Fläche liegen dann frei.
Für Schrauben, Düsen, Batterien, Speicherkarten, Schmuck. Kein Kleber, keine gekauften Schrauben.

**Noch nicht gedruckt.** Alles hier ist am Rechner entworfen und geprüft. Lass jemanden mit Erfahrung draufschauen, bevor du es benutzt. Wegen der kleinen Gleiter nichts für Kleinkinder.

## Drucken (P1S, 0,4-mm-Düse, 0,2 mm Schicht, PLA)

| Datei | Anzahl | Farbe | je Druck |
|---|---|---|---|
| 01_sockel | 1 | Creme | 73 g, 2:39 h |
| 02_deckel | 1 | Creme | 96 g, 3:51 h |
| 03_etage | 2 | Creme | 46 g, 1:46 h |
| 04_etage_oben | 1 | Creme | 40 g, 1:18 h |
| 05_rotor_1 | 1 | Grau | 46 g, 1:32 h |
| 06_rotor_2 | 1 | Grau | 53 g, 1:58 h |
| 07_rotor_3 | 1 | Grau | 53 g, 1:57 h |
| 08_achse | 1 | Grau | 12 g, 0:34 h |
| 09_4_schubladen | 3, je Farbe einmal | Beere, Rot, Apricot | 114 g, 4:41 h |
| 10_12_gleiter | 1 | Grau | 10 g, 0:35 h |

Zusammen rund 820 g und 32 Stunden, gerechnet mit PrusaSlicer. Bambu Studio zeigt andere Werte.

- 2 Wände, 12 % Gyroid. Achse: 4 Wände, 60 %. Gleiter: 100 %, 3 mm Rand (Brim).
- Die Dateien liegen richtig herum. Nicht drehen.
- Keine Stützen. Der Slicer warnt trotzdem bei Sockel und Rotoren. Gemeint sind die Decken der Rillen (bis 7,4 mm Brücke) und vier Mulden unter dem Sockel (16 mm). Beides sieht man nicht.

## Zuerst eine Etage testen

Sockel, Rotor 1, eine Etage, die Gleiter und eine Platte Schubladen drucken (rund 11 Stunden). Schritte 1 bis 5 aufbauen und Rotor 1 mit dem Finger durch das Loch in der Mitte drehen: Die zwei Schubladen ohne Zapfen müssen leicht fahren. Erst dann den Rest drucken.

## Zusammenbauen

1. Alle Rillen und Schlitze mit Kerzenwachs oder PTFE-Trockenspray behandeln. Sockel hinstellen.
2. Rotor 1 einlegen, Rillen nach oben.
3. Etage auf die vier Zapfen drücken.
4. Vier Gleiter einsetzen: die zwei mit langem Zapfen in gegenüberliegende Schlitze, die zwei ohne in die anderen. Rotor drehen, bis beide Zapfen ganz innen in der Rille sitzen.
5. Vier Schubladen aufsetzen. Die mit Zapfen oben gehören auf die Gleiter ohne Zapfen. Ganz nach innen schieben.
6. Rotor 2 aufsetzen. Das Rohr greift in Rotor 1, die Zapfen der Schubladen in die unteren Rillen. Erst dann sinkt er ganz ab.
7. Schritte 3 bis 6 für Etage 2 mit Rotor 3 wiederholen, dann 3 bis 5 für die oberste Etage (die ohne Pfosten).
8. Deckel aufsetzen, Achse von unten handfest einschrauben.

Beim Drehen den Sockel festhalten. Vier Filzgleiter (16 mm) passen in die Mulden darunter.

## Geprüft

- Keine Kollision in 33 Stellungen von ganz links bis ganz rechts. Die Prüfung schlägt an, wenn man eine Schublade absichtlich falsch stellt.
- Alle zwölf Teile sind geschlossene, gültige Volumenkörper.
- Rechnerisch läuft die Mechanik bis zu einem Reibwert von etwa 0,6. Gewachstes PLA sollte deutlich darunter liegen. Verkanten und Durchhang sind nicht mitgerechnet.
- Offen hält der Rotor darüber jede Schublade hinten fest. Mit 0,5 mm Luft wird sie vorn leicht absinken. Für schwere Sachen ist sie nicht gedacht.

## Dateien

`KNOSPE_STEP.zip` (alle Teile und die Baugruppe), `KNOSPE_Druck_STL.zip` (druckfertig), `quelle/` (CadQuery-Code und Prüfungen).
