"""Erzeugt fertig angeordnete Druckplatten (256 x 256 mm, Bambu A1 / P1 / X1) als 3MF."""
import trimesh, numpy as np
L = lambda f: trimesh.load(f"stl/{f}")
half, frame, pin = L("wuerfel_haelfte_2x_drucken.stl"), L("rahmen_6x_drucken.stl"), L("stift_4x_drucken.stl")

def put(m, x, y, name):
    m = m.copy(); b = m.bounds
    m.apply_translation([x - b[0][0], y - b[0][1], -b[0][2]])
    return name, m

def save(items, path):
    sc = trimesh.Scene()
    for n, m in items: sc.add_geometry(m, node_name=n, geom_name=n)
    sc.export(path)
    bb = np.vstack([m.bounds for _, m in items])
    print(path, "Belegung x %.1f-%.1f  y %.1f-%.1f" % (bb[:,0].min(), bb[:,0].max(), bb[:,1].min(), bb[:,1].max()))

# Platte 1: beide Würfelhälften, 2 Rahmen, 4 Stifte
p1 = [put(half, 8, 8, "Wuerfelhaelfte_1"), put(half, 118, 8, "Wuerfelhaelfte_2"),
      put(frame, 8, 120, "Rahmen_1"), put(frame, 103, 120, "Rahmen_2")]
p1 += [put(pin, 228 + 10 * (i % 2), 20 + 10 * (i // 2), f"Stift_{i+1}") for i in range(4)]
save(p1, "druckplatten/platte1_wuerfel_2rahmen_stifte.3mf")
# Platte 2: 4 Rahmen
p2 = [put(frame, 30 + 100 * (i % 2), 30 + 100 * (i // 2), f"Rahmen_{i+3}") for i in range(4)]
save(p2, "druckplatten/platte2_4rahmen.3mf")
