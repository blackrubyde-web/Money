# 🦔 Investigel – TikTok-Videofabrik

- `STYLE.md` – **die Igel-Bibel**: Persona, Hook-Formeln, Bauplan, Serien, rote Linien. Gilt für jedes Video.
- `render.py` – baut aus `videos/<name>/script.json` + Igel-Posen ein fertiges 1080×1920-Video.
- `poses/` – Igel-Posen als transparente PNGs (aktuell **Platzhalter**, werden durch das echte Maskottchen ersetzt).
- `assets/logo.png` – optional; wird oben links eingeblendet (sonst `@investigel`).
- `tools/make_placeholders.py` – erzeugt die Platzhalter-Posen.

## Ablauf
1. Chef gibt Thema → Igel schreibt `videos/<nr>-<thema>/script.json`.
2. Optional: Voiceover als `voice.wav` in denselben Ordner (Handy-Aufnahme reicht). Die Beats werden automatisch auf die Länge verteilt.
3. `python3 render.py videos/<ordner>/script.json --preview` → Kontaktbogen `preview.jpg` zum schnellen Check.
4. `python3 render.py videos/<ordner>/script.json` → `video.mp4`.

## Posen (Dateinamen)
`neutral` · `lachen` · `wuetend` · `zeigen` · `schock` · `cool` · `denken` · `geld` – PNG mit transparentem Hintergrund, Igel füllt das Bild, möglichst gleiche Größe/Position in allen Posen. Weitere Posen einfach dazulegen und im Skript per Name verwenden.

## script.json
```json
{
  "voice": "voice.wav",
  "disclaimer": "Keine Anlageberatung …",
  "caption": "Text für TikTok #hashtags",
  "beats": [
    {"pose": "schock", "fx": ["punch", "shake"], "sfx": "boom",
     "text": "Headline oben, *gelb* !rot! +grün+",
     "say": "Gesprochener Satz – wird Wort für Wort als Caption eingeblendet.",
     "visual": {"type": "stamp", "text": "ABZOCKE", "color": "red"},
     "dur": 3.0}
  ]
}
```
- **fx**: `punch` (Kamera-Zoom), `shake` (Wut-Wackeln), `tilt`
- **sfx**: `boom`, `whoosh`, `ding`, `pop`, `fail`, `tick` (Whoosh bei Posenwechsel und Pop bei Headlines kommen automatisch)
- **visual**:
  - `stamp` – `text`, `color`, `y`, `rot`, `size`, `at`
  - `number` – zählt hoch: `to`, `from`, `prefix`, `suffix`, `color`, `label`
  - `card` – `lines` (erscheinen nacheinander)
  - `compare` – Balken: `items: [{label, value, color}]`
  - `growth` – Zinseszins-Linien: `start`, `years`, `rates`, `colors`, `labels`
- `"music": false` schaltet den Platzhalter-Beat aus (auf TikTok lieber einen passenden Sound in der App drunterlegen).
