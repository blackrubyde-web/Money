"""Zeichnet den Detail-Schnitt durch einen Clip -> bilder/5_clip_schnitt.png"""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
exec(open('gebetswuerfel.py').read().split('if __name__')[0])

body = cube_body(); fr = to_face(frame(), FACES[0], H - DEPTH)
card = to_face(box(-CARD/2, CARD/2, -CARD/2, CARD/2, 0.05, 0.75), FACES[0], H - DEPTH)
f = plt.figure(figsize=(7, 5), dpi=140); ax = f.add_subplot(111)
for m, c in [(body, '#e4dccb'), (fr, '#7a5a3a'), (card, '#4a7bd0')]:
    mm = m.transform([[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, -20]])   # Schnitt bei x = 20
    for poly in mm.slice(0.0).to_polygons():
        p = np.asarray(poly); ax.fill(p[:, 0], p[:, 1], color=c, ec='k', lw=0.4)
ax.set_xlim(30, 51); ax.set_ylim(33, 51); ax.set_aspect('equal'); ax.grid(alpha=.3)
ax.set_title('Schnitt durch einen Clip (mm) – Würfel / Rahmen / Kärtchen (blau)')
plt.tight_layout(); plt.savefig('bilder/5_clip_schnitt.png')
