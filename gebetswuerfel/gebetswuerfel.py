"""
Gebetswürfel – parametrisches Modell (manifold3d)

Würfel 100 mm, auf allen 6 Seiten eine Tasche, in die ein Rahmen bündig
einklipst. Zwischen Rahmen und Würfel liegt ein laminiertes Kärtchen
76 x 76 mm (Papier 70 x 70 mm, sichtbares Fenster 68 x 68 mm).

Clip-System: jeder Rahmen hat 4 federnde Haken (2 pro Seite an zwei
gegenüberliegenden Kanten). Die Haken greifen in Schlitze im Würfel und
rasten in eine Hinterschneidung ein. Jede der 12 Würfelkanten wird von genau
einer Fläche benutzt -> die Schlitze benachbarter Flächen kollidieren nie.
An den beiden hakenfreien Kanten sitzt je eine Fingermulde zum Aushebeln.

Der Würfel wird in zwei identischen Hälften gedruckt (Trennfläche liegt
unter den Rahmen, nur als feine Schattenfuge sichtbar) -> keine Stützen.

Aufruf: python3 gebetswuerfel.py   (schreibt die STL-Dateien in ./stl)
"""
import os
import numpy as np
import manifold3d as mf
from manifold3d import Manifold as M, CrossSection as CS

SEG = 64

# ---------------------------------------------------------------- Parameter
S        = 100.0   # Kantenlänge Würfel
R_EDGE   = 5.0     # Kantenrundung Würfel
POCKET   = 84.0    # Taschenmaß
POCKET_R = 4.0
DEPTH    = 3.0     # Taschentiefe = Rahmendicke (bündig)
CLR      = 0.2     # Spiel Rahmen <-> Tasche je Seite
FRAME    = POCKET - 2 * CLR
FRAME_R  = POCKET_R - CLR
CARD     = 76.0    # laminiertes Kärtchen
CARD_REC = CARD + 0.6
CARD_T   = 0.8     # Tiefe Kartenaufnahme im Rahmen (Laminat 0,4-0,7 mm)
WINDOW   = 68.0    # sichtbares Fenster
WIN_TOP  = 70.4    # Fenster oben (Fase)

# Clip
HOOK_POS   = 20.0  # Abstand Hakenmitte von Kantenmitte
HOOK_W     = 12.0
ARM_IN     = 40.4  # Arm innen (lokale u-Koordinate)
ARM_OUT    = 41.8  # Arm außen -> Armstärke 1,4 mm
NOSE_OUT   = 42.6  # Nase 0,8 mm
ARM_LEN    = 10.5
SLOT_IN    = 38.8
SLOT_DEPTH = 11.5
GROOVE_OUT = 42.9
GROOVE_TOP = -8.0
GROOVE_BOT = -10.8

PIN_D, PIN_HOLE_D, PIN_HOLE_DEPTH = 4.0, 4.4, 6.0
PIN_POS = 25.0

H = S / 2


# ---------------------------------------------------------------- Helfer
def rsq(size, r):
    """abgerundetes Quadrat (CrossSection), zentriert"""
    return CS.square((size - 2 * r, size - 2 * r), True).offset(r, mf.JoinType.Round, 2.0, SEG)


def slab(cs, z0, z1):
    return M.extrude(cs, z1 - z0).translate((0, 0, z0))


def box(x0, x1, y0, y1, z0, z1):
    return M.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def prism_uw(pts, v0, v1):
    """Polygon in der (u,w)-Ebene, entlang v extrudiert -> lokale Koords (u,v,w)"""
    cs = CS([pts])
    m = M.extrude(cs, v1 - v0)            # (x=u, y=w, z=v)
    # (u, w, v) -> (u, v, w)
    m = m.transform([[1, 0, 0, 0], [0, 0, 1, v0], [0, 1, 0, 0]])
    return m


def rounded_cube(size, r):
    c = size / 2 - r
    pts = [M.sphere(r, SEG).translate((sx * c, sy * c, sz * c))
           for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    return M.batch_hull(pts)


# Flächen: n = Normale, a = Richtung quer zu den Hakenkanten, b = n x a
FACES = []
for n, a in [((0, 0, 1), (0, 1, 0)), ((0, 0, -1), (0, 1, 0)),
             ((0, 1, 0), (1, 0, 0)), ((0, -1, 0), (1, 0, 0)),
             ((1, 0, 0), (0, 0, 1)), ((-1, 0, 0), (0, 0, 1))]:
    n, a = np.array(n, float), np.array(a, float)
    b = np.cross(n, a)
    FACES.append((n, a, b))


def to_face(m, face, w0):
    """lokal (u,v,w) -> Welt; w=0 liegt bei Abstand w0 vom Zentrum"""
    n, a, b = face
    t = n * w0
    mat = [[a[i], b[i], n[i], t[i]] for i in range(3)]
    return m.transform(mat)


# ---------------------------------------------------------------- Würfel
def face_cutter():
    """alles, was pro Fläche abgezogen wird; lokal: w=0 = Taschenboden"""
    parts = [slab(rsq(POCKET, POCKET_R), 0, DEPTH + 2)]
    for sa in (-1, 1):
        for sb in (-1, 1):
            v0, v1 = sb * HOOK_POS - (HOOK_W + 1) / 2, sb * HOOK_POS + (HOOK_W + 1) / 2
            slot = box(SLOT_IN, POCKET / 2 + 0.01, v0, v1, -SLOT_DEPTH, 0.1)
            groove = box(POCKET / 2 - 0.01, GROOVE_OUT, v0, v1, GROOVE_BOT, GROOVE_TOP)
            g = slot + groove
            if sa < 0:
                g = g.mirror((1, 0, 0))
            parts.append(g)
    # Fingermulden an den hakenfreien Kanten
    for sb in (-1, 1):
        scoop = M.sphere(1.0, SEG).scale((7.0, 3.8, 3.8)).translate((0, sb * (POCKET / 2 + 1.0), 0.6))
        parts.append(scoop)
    return M.batch_boolean(parts, mf.OpType.Add)


def cube_body():
    body = rounded_cube(S, R_EDGE)
    cut = face_cutter()
    cutters = [to_face(cut, f, H - DEPTH) for f in FACES]
    body = body - M.batch_boolean(cutters, mf.OpType.Add)
    # Schattenfuge an der Trennfläche (kaschiert die Klebefuge)
    ring = box(-60, 60, -60, 60, -0.5, 0.5) - rounded_cube(S - 1.0, R_EDGE - 0.5)
    body = body - ring
    return body


def cube_half(body):
    half = body ^ box(-60, 60, -60, 60, 0, 60)
    holes = [M.cylinder(PIN_HOLE_DEPTH + 0.1, PIN_HOLE_D / 2, PIN_HOLE_D / 2, SEG)
             .translate((sx * PIN_POS, sy * PIN_POS, -0.1))
             for sx in (-1, 1) for sy in (-1, 1)]
    return half - M.batch_boolean(holes, mf.OpType.Add)


# ---------------------------------------------------------------- Rahmen
def frame():
    """lokal: w=0 Unterseite (liegt auf Taschenboden), w=DEPTH = Sichtfläche"""
    plate = M.batch_hull([slab(rsq(FRAME, FRAME_R), 0, DEPTH - 0.5),
                          slab(rsq(FRAME - 1.0, FRAME_R - 0.5), DEPTH - 0.01, DEPTH)])
    window = M.batch_hull([slab(rsq(WINDOW, 2.0), -1, DEPTH - 1.2),
                           slab(rsq(WIN_TOP, 3.2), DEPTH, DEPTH + 1)])
    card = slab(rsq(CARD_REC, 1.0), -1, CARD_T)
    f = plate - window - card
    hooks = []
    for sa in (-1, 1):
        for sb in (-1, 1):
            v0, v1 = sb * HOOK_POS - HOOK_W / 2, sb * HOOK_POS + HOOK_W / 2
            arm = box(ARM_IN, ARM_OUT, v0, v1, -ARM_LEN + 0.6, 0.5)
            # Arm-Spitze innen angefast (Einführhilfe)
            tip = prism_uw([(ARM_IN + 0.6, -ARM_LEN), (ARM_OUT, -ARM_LEN),
                            (ARM_OUT, -ARM_LEN + 0.6), (ARM_IN, -ARM_LEN + 0.6)], v0, v1)
            # Nase: Rastfläche ~32° (lösbar), Einführschräge unten
            nose = prism_uw([(ARM_OUT - 0.01, GROOVE_TOP + 0.1),
                             (ARM_OUT - 0.01, -ARM_LEN),
                             (NOSE_OUT, -9.0),
                             (NOSE_OUT, GROOVE_TOP - 0.4)], v0, v1)
            h = arm + tip + nose
            if sa < 0:
                h = h.mirror((1, 0, 0))
            hooks.append(h)
    return f + M.batch_boolean(hooks, mf.OpType.Add)


def pin():
    L = 2 * PIN_HOLE_DEPTH - 0.6
    p = M.cylinder(L, PIN_D / 2, PIN_D / 2, SEG)
    ch = 0.4
    p = p ^ M.batch_hull([M.cylinder(L - 2 * ch, PIN_D / 2, PIN_D / 2, SEG).translate((0, 0, ch)),
                          M.cylinder(L, PIN_D / 2 - ch, PIN_D / 2 - ch, SEG)])
    return p


# ---------------------------------------------------------------- Export
def save(m, path):
    import trimesh
    mesh = m.to_mesh()
    tm = trimesh.Trimesh(vertices=np.asarray(mesh.vert_properties)[:, :3],
                         faces=np.asarray(mesh.tri_verts), process=True)
    tm.export(path)
    bb = tm.bounds
    print(f"{os.path.basename(path):34s} {tm.is_watertight=} vol={tm.volume/1000:7.1f} cm3 "
          f"size={np.round(bb[1]-bb[0],2)}")
    return tm


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stl")
    os.makedirs(out, exist_ok=True)

    body = cube_body()
    half = cube_half(body)
    fr = frame()

    # Druckausrichtung
    save(half, f"{out}/wuerfel_haelfte_2x_drucken.stl")              # Trennfläche unten
    fr_print = fr.mirror((0, 0, 1)).translate((0, 0, DEPTH))          # Sichtseite aufs Druckbett
    save(fr_print, f"{out}/rahmen_6x_drucken.stl")
    save(pin(), f"{out}/stift_4x_drucken.stl")

    # Zusammenbau (Vorschau): Würfel + 6 Rahmen + Kärtchen
    frames = [to_face(fr, f, H - DEPTH) for f in FACES]
    save(body + M.batch_boolean(frames, mf.OpType.Add), f"{out}/zusammenbau_vorschau.stl")
