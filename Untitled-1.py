import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

H, S = 2.7, []
COL = dict(MUROS="wheat", VENTANAS="skyblue", PUERTAS="saddlebrown", PISO="tan", MUEBLES="chocolate",
           TELAS="royalblue", EQUIPOS="lightgray", SANITARIOS="white", COCINA="dimgray",
           TECHO="firebrick", SOLAR="navy", COLUMNAS="gray")
CARAS = [(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)]

box = lambda c,x,y,z,dx,dy,dz: S.append((c, [(x+i*dx, y+j*dy, z+k*dz) for k in (0,1) for j in (0,1) for i in (0,1)]))
z_t = lambda y: H + 1.5 * (1 - abs(y - 4.5) / 4.5)
losa = lambda c,x0,x1,y0,y1,dz,e: S.append((c, [(x,y,z_t(y)+dz+k*e) for k in (0,1) for y in (y0,y1) for x in (x0,x1)]))

def muro(h, fijo, a, b, vanos=()):
    t = lambda c,p,q,z0,z1,e=0.15: (q>p and z1>z0) and (box(c,p,fijo-e/2,z0,q-p,e,z1-z0) if h else box(c,fijo-e/2,p,z0,e,q-p,z1-z0))
    p = a
    for i,w,base,alto,c in sorted(vanos):
        t("MUROS",p,i,0,H); t("MUROS",i,i+w,0,base); t("MUROS",i,i+w,base+alto,H)
        if c: t(c,i,i+w,base,base+alto,0.04)
        p = i + w
    t("MUROS",p,b,0,H)

V, P = lambda i,w: (i,w,0.9,1.3,"VENTANAS"), lambda i,w=0.9: (i,w,0,2.1,None)

# 1. Muros y columnas
for m in [(1,0,0,12,[V(.5,1.8),(2.8,1,0,2.2,"PUERTAS"),V(5.2,2),V(9,2)]),
          (1,9,0,12,[V(1,2),(5.4,.8,1.7,.6,"VENTANAS"),V(8.3,1.4),V(10.5,1)]),
          (0,0,0,9,[V(1.5,1.6),V(6.6,1.4)]), (0,12,0,9,[V(1.5,1.6),(4.6,1,0,2.1,"PUERTAS")]),
          (1,4.5,0,12,[P(1.5,2),P(5,2.5),P(9,2)]), (1,5.7,0,12,[P(3.2),P(5.2,.8),P(7.4),P(10.4)]),
          (0,4.5,0,4.5,[P(1,2.5)]), (0,8,0,4.5,[P(1.5,1.5)]), (0,4.5,5.7,9), (0,7,5.7,9), (0,10,5.7,9)]: muro(*m)
for x in (0,4.5,8,12):
    for y in (0,4.5,9): box("COLUMNAS", x-0.12, y-0.12, 0, 0.24, 0.24, H)

# 2. Piso, muebles y equipos
for b in [("PISO",0,0,-.1,12,9,.1),("PISO",2.3,-1.5,-.1,2,1.5,.1),("TELAS",.2,.6,0,.9,2.8,.45),
          ("TELAS",.2,.6,.45,.25,2.8,.5),("MUEBLES",1.7,1.4,0,.7,1.2,.45),("MUEBLES",1.2,4,0,2,.4,.5),
          ("MUEBLES",5.6,1.4,0,1.2,1.9,.8),("MUEBLES",8.6,.1,0,3.3,.6,.9),("MUEBLES",11.3,.7,0,.6,2.2,.9),
          ("EQUIPOS",11.15,3.5,0,.75,.75,1.8),("COCINA",8.6,.1,.9,3.3,.6,.05),("MUEBLES",1.3,6.9,0,1.6,2,.35),
          ("TELAS",1.3,6.9,.35,1.6,1.6,.18),("MUEBLES",8.55,6.9,0,1.2,2,.35),("TELAS",8.55,6.9,.35,1.2,1.6,.18),
          ("MUEBLES",.1,5.8,0,2,.55,2.2),("MUEBLES",7.1,7.2,0,.55,1.6,2.2),("SANITARIOS",4.65,8.2,0,.45,.65,.4),
          ("SANITARIOS",5.9,7.9,0,1,1,.1),("EQUIPOS",11.2,8.2,0,.65,.65,.9),("COCINA",12.5,7.5,2.5,1.2,1.2,1.2)]: box(*b)

# 3. Techo, tímpanos y paneles solares
losa("TECHO",-.5,12.5,-.5,4.5,0,.08); losa("TECHO",-.5,12.5,4.5,9.5,0,.08)
for x in (0,11.85):
    for a,b in ((0,4.5),(4.5,9)): S.append(("MUROS", [(x+i*.15, y, H if k==0 else z_t(y)) for k in (0,1) for y in (a,b) for i in (0,1)]))
for i in range(4): losa("SOLAR", 5+i*1.15, 6+i*1.15, 6, 7.8, .12, .05)

# 4. Dibujo 3D (con techo y sin techo)
fig = plt.figure(figsize=(12, 5))
for pos, tit, off, el in [(1,"Casa con techo",(),25), (2,"Casa sin techo",("TECHO","SOLAR"),60)]:
    ax = fig.add_subplot(1, 2, pos, projection="3d")
    caras = [([v[i] for i in f], COL[c]) for c,v in S if c not in off for f in CARAS]
    ax.add_collection3d(Poly3DCollection([p for p,_ in caras], facecolors=[k for _,k in caras], edgecolors="gray", linewidths=.2))
    ax.set(title=tit, xlim=(-1,14), ylim=(-2,11), zlim=(0,6)); ax.set_box_aspect((15,13,6)); ax.view_init(el,-65); ax.axis("off")

plt.tight_layout(); plt.savefig("casa_con_y_sin_techo.png", dpi=150); plt.show()