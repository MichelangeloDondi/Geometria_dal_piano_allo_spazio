"""Reproduce the two classroom illustrations from the course scripts."""
import sys
import runpy
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root/'computer'))
optic = runpy.run_path(str(root/'computer/03b_foro.py'))
fig, axes = plt.subplots(1, 4, figsize=(11, 3.1), layout='constrained')
for ax, L in zip(axes, [100, 500, 2000, 8000]):
    x, I = optic['immagine'](5, L, n=801)
    ax.imshow(I/I.max(), cmap='inferno', extent=[x[0],x[-1],x[0],x[-1]], vmin=0, vmax=1)
    ax.set_title(f'{L/1000:g} m', weight='bold', color='#173957')
    ax.set_xlabel('mm')
    ax.tick_params(labelsize=9)
fig.savefig(root/'projection.png', dpi=150)
die = runpy.run_path(str(root/'computer/07_d120.py'))
assert len(die['Fd']) == 120 and len(die['duale']) == 62
assert abs(die['hd'].volume/die['hd'].area - die['d2']/(3*die['R'])) < 1e-8
fig, axes = plt.subplots(1, 2, figsize=(9,4),layout='constrained')
from scipy.spatial.transform import Rotation
rot = Rotation.from_euler('xyz',[19,27,13],degrees=True)
for ax,key,faces,title in zip(axes,['T','duale'],['F','Fd'],['120 vertices','120 triangular faces']):
    points = rot.apply(die[key])
    for f in die[faces]:
        p = points[f]
        c = p.mean(0)
        if c[2] <= 0: continue
        v = p[:,:2]-c[:2]
        order = np.argsort(np.arctan2(v[:,1],v[:,0]))
        color = np.array([.15,.42,.55]) if key=='T' else np.array([.88,.42,.13])
        light = (c @ [-.4,.55,.72])/np.linalg.norm(c)
        ax.add_collection(PolyCollection([p[order,:2]],facecolor=color*(.75+.32*light),edgecolor='white',linewidth=.9))
    ax.set(xlim=(-4.4,4.4),ylim=(-4.4,4.4),aspect='equal')
    ax.axis('off')
    ax.set_title(title, color='#173957',weight='bold')
fig.savefig(root/'duality.png',dpi=150)
