"""Render the CadQuery assembly as a 2D isometric technical illustration."""
from pathlib import Path
import importlib.util
import math
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
import numpy as np

base = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('pinsight_pair', base/'pinsight_pair.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
_, parts = mod.build_assembly()

az = math.radians(-55)
el = math.radians(42)
right = np.array([-math.sin(az), math.cos(az), 0.0])
up = np.array([-math.sin(el)*math.cos(az), -math.sin(el)*math.sin(az), math.cos(el)])
view = np.array([math.cos(el)*math.cos(az), math.cos(el)*math.sin(az), math.sin(el)])
polys, colors, depths = [], [], []
for name, wp, color in parts:
    try:
        # Exploded presentation only: lift the removable lid to expose the
        # electronics for the required full-assembly documentation image.
        if name.endswith('_lid'):
            lid_shift = -72 if name.startswith('OBSERVER_A') else 72
            preview_shape = wp.translate((lid_shift, 0, 48))
        else:
            preview_shape = wp
        verts, faces = preview_shape.val().tessellate(0.65, 0.15)
        rgb = color.toTuple()
        for face in faces:
            pts3 = np.array([verts[i].toTuple() for i in face], dtype=float)
            pts2 = np.column_stack((pts3 @ right, pts3 @ up))
            polys.append(pts2)
            colors.append(rgb)
            depths.append(float(np.mean(pts3 @ view)))
    except Exception as exc:
        print('Skip', name, exc)

order = np.argsort(depths)  # far to near for painter's ordering
polys = [polys[i] for i in order]
colors = [colors[i] for i in order]

fig, ax = plt.subplots(figsize=(16, 9), dpi=150)
fig.patch.set_facecolor('#08121b')
ax.set_facecolor('#08121b')
collection = PolyCollection(polys, facecolors=colors, edgecolors=(0.15,0.23,0.30,0.85), linewidths=0.25)
ax.add_collection(collection)
all_xy = np.concatenate(polys, axis=0)
mins = all_xy.min(axis=0); maxs = all_xy.max(axis=0)
pad_x = (maxs[0]-mins[0])*0.08; pad_y=(maxs[1]-mins[1])*0.12
ax.set_xlim(mins[0]-pad_x, maxs[0]+pad_x)
ax.set_ylim(mins[1]-pad_y, maxs[1]+pad_y)
ax.set_aspect('equal')
ax.axis('off')
fig.text(0.05,0.93,'PINSIGHT  /  HARDWARE REV A',color='#73f0d0',fontsize=21,weight='bold')
fig.text(0.05,0.885,'Paired BLE controller pods · exploded enclosure + electronics envelope assembly',color='#d4e7ef',fontsize=12)
fig.text(0.05,0.055,'CAD concept render — component envelope models; verify exact purchased board dimensions before fabrication.',color='#98aebc',fontsize=9)
# Label both top-level nodes at their projected centres.
for x, label in [(-82,'OBSERVER A'),(82,'OBSERVER B')]:
    center = np.array([x,0,31.0])
    p = (center @ right, center @ up)
    ax.text(p[0], p[1], label, color='#72efd0', fontsize=10, ha='center', weight='bold')
plt.savefig(base/'PinSight_CAD_Assembly_Render.png',bbox_inches='tight',facecolor=fig.get_facecolor())
print('Rendered', len(polys), 'triangles')
