from pathlib import Path
from comun import *
H=aco(seed=4,hibrido=True); V=viajes(H['ruta'])
def puntos(v):  # polilínea Manhattan: primero horizontal, luego vertical
    pts=[XY[v[0]]]; marcas=[0]; L=0
    for a,b in zip(v,v[1:]):
        (x1,y1),(x2,y2)=XY[a],XY[b]; pts+= [(x2,y1),(x2,y2)]; L+=abs(x2-x1)+abs(y2-y1); marcas.append(L)
    return pts,marcas
def pos(pts,s):
    acc=0
    for (x1,y1),(x2,y2) in zip(pts,pts[1:]):
        l=abs(x2-x1)+abs(y2-y1)
        if acc+l>=s:
            f=(s-acc)/l if l else 0; return (x1+(x2-x1)*f,y1+(y2-y1)*f),acc
        acc+=l
    return pts[-1],acc
def traza(pts,s):
    out=[pts[0]];acc=0
    for (x1,y1),(x2,y2) in zip(pts,pts[1:]):
        l=abs(x2-x1)+abs(y2-y1)
        if acc+l<=s: out.append((x2,y2)); acc+=l
        else:
            f=(s-acc)/l if l else 0; out.append((x1+(x2-x1)*f,y1+(y2-y1)*f)); break
    return out
info=[]
for v in V:
    pts,marcas=puntos(v); info.append(dict(v=v,pts=pts,marcas=marcas,L=costo(v),carga=sum(q[i] for i in v)))
    assert marcas[-1]==costo(v)
Smax=max(i['L'] for i in info); pasos=list(range(0,Smax+1,3))+[Smax]
frames=[];durs=[]
for s in pasos+[Smax]*1:
    fig=plt.figure(figsize=(10.6,6.4)); ax=fig.add_axes([0.0,0.05,0.58,0.84]); base_mapa(ax)
    for gx in range(-50,47,10): ax.axvline(gx,color='#eef2f6',lw=0.6,zorder=0)
    for gy in range(-50,56,10): ax.axhline(gy,color='#eef2f6',lw=0.6,zorder=0)
    est={}
    pn=fig.add_axes([0.60,0.05,0.38,0.84]); pn.axis('off'); pn.set_xlim(0,1); pn.set_ylim(0,1)
    fig.text(0.02,0.95,'Ruta óptima CVRP · los 4 camiones (los 4 viajes de la hormiga) recorren sus rutas',fontsize=12.5,fontweight='bold',color=NAVY)
    total=0
    for k,I in enumerate(info):
        sk=min(s,I['L']); tr=traza(I['pts'],sk); total+=sk
        ax.plot([p[0] for p in tr],[p[1] for p in tr],color=VC[k],lw=2.4,zorder=3,alpha=0.9)
        entregado=sum(q[n] for n,m in zip(I['v'],I['marcas']) if m<=sk and n!=0)
        for n,m in zip(I['v'],I['marcas']):
            if n!=0 and m<=sk: est[n]=VC[k]
        (x,y),_=pos(I['pts'],sk)
        ax.scatter(x,y,s=200,marker='s',c=VC[k],edgecolors='white',linewidths=1.5,zorder=9); ax.text(x,y,str(k+1),color='w',fontsize=7,ha='center',va='center',fontweight='bold',zorder=10)
        y0=0.92-k*0.215; fin=sk>=I['L']
        pn.text(0,y0,f'Camión {k+1}' + ('  ✓ de regreso en el depósito' if fin else ''),fontsize=10.5,fontweight='bold',color=VC[k])
        pn.text(0,y0-0.045,'→'.join(map(str,I['v'])),fontsize=7.5,color=INK)
        rest=I['carga']-entregado
        pn.add_patch(plt.Rectangle((0,y0-0.105),1,0.03,color='#e8eef5')); pn.add_patch(plt.Rectangle((0,y0-0.105),rest/250,0.03,color=VC[k]))
        pn.text(0,y0-0.145,f'Carga a bordo {rest} de {I["carga"]} (capacidad 250)   ·   distancia {sk} / {I["L"]}',fontsize=8,color=INK)
    for n in range(1,N):
        x,y=XY[n]; c=est.get(n)
        ax.scatter(x,y,s=150,c=c if c else 'white',edgecolors=c if c else INK,linewidths=1.3,zorder=5)
        ax.text(x,y,str(n),ha='center',va='center',fontsize=6.5,color='white' if c else INK,zorder=6)
    ax.scatter(0,0,s=280,marker='s',c=NAVY,zorder=6); ax.text(0,0,'0',color='w',ha='center',va='center',fontsize=8,fontweight='bold',zorder=7)
    fig.text(0.60,0.035,f'Distancia total recorrida: {total} de 682',fontsize=11,fontweight='bold',color=NAVY)
    fig.text(0.02,0.015,'Movimiento por cuadras (distancia Manhattan). Los camiones salen a la vez; el color del cliente indica qué camión ya lo atendió.',fontsize=7.5,color='#74869d')
    frames.append(a_frame(fig)); durs.append(1500 if s==0 else 90)
durs[-1]=6000
guardar(frames,durs,str(Path(__file__).resolve().parent.parent/'assets'/'gif3_camiones_ruta_optima.gif')); print(len(frames))
