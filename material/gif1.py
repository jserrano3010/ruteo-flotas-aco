from pathlib import Path
from comun import *
import numpy as np
SEM=4
res=aco(seed=SEM); pasos=res['paso1']
frames=[];durs=[]
def dibujar(k,frac,fase):
    fig=plt.figure(figsize=(10.4,6.2)); ax=fig.add_axes([0.0,0.04,0.56,0.86]); base_mapa(ax)
    pn=fig.add_axes([0.58,0.04,0.40,0.86]); pn.axis('off'); pn.set_xlim(0,1); pn.set_ylim(0,1)
    fig.text(0.02,0.95,'ACO con capacidad · una hormiga construye su solución (iteración 1)',fontsize=13,fontweight='bold',color=NAVY)
    # recorrido hecho
    vis=set(); viaje=0; dist=0; carga=0
    for p in pasos[:k]:
        a,b=p['desde'],p['hacia']; (x1,y1),(x2,y2)=XY[a],XY[b]
        ax.plot([x1,x2],[y1,y2],color=VC[viaje%4],lw=2.2,zorder=3,ls='--' if p['regreso'] else '-')
        dist+=D[a][b]
        if p['regreso']: viaje+=1; carga=0
        else: vis.add(b); carga+=q[b]
    p=pasos[k] if k<len(pasos) else None
    est={i:'visitado' for i in vis}
    if p and not p['regreso'] and fase=='decide':
        for j in p['bloqueados']: est[j]='bloqueado'
    nodos(ax,est)
    if p is None:
        pn.text(0,0.92,'Hormiga terminada',fontsize=13,fontweight='bold',color=TEAL)
        pn.text(0,0.82,f'Atendió los 23 clientes en {viaje} viajes',fontsize=10.5,color=INK)
        pn.text(0,0.74,f'Longitud total  L = {dist}',fontsize=12,fontweight='bold',color=INK)
        pn.text(0,0.62,'Al terminar las 24 hormigas de la iteración:',fontsize=10,color=INK)
        pn.text(0,0.55,'1. Evaporación:  τ ← (1 − ρ)·τ   (ρ = 0,1)',fontsize=10,color=INK)
        pn.text(0,0.48,f'2. Depósito: esta hormiga suma Q/L = 1/{dist}',fontsize=10,color=INK)
        pn.text(0,0.42,'    en cada arco que usó (regresos incluidos)',fontsize=10,color=INK)
        pn.text(0,0.33,'3. Con la feromona nueva cambian las',fontsize=10,color=INK)
        pn.text(0,0.27,'    probabilidades de la siguiente iteración',fontsize=10,color=INK)
        return a_frame(fig)
    a,b=p['desde'],p['hacia']
    if fase=='mueve':
        (x1,y1),(x2,y2)=XY[a],XY[b]; x=x1+(x2-x1)*frac; y=y1+(y2-y1)*frac
        ax.plot([x1,x],[y1,y],color=VC[viaje%4],lw=2.2,zorder=3,ls='--' if p['regreso'] else '-')
        hx,hy=x,y
    else: hx,hy=XY[a]
    ax.scatter(hx,hy,s=230,marker='o',c='#7a3b12',edgecolors='white',linewidths=1.5,zorder=9)
    ax.text(hx,hy,'🐜' if False else '',zorder=10)
    # panel
    pn.text(0,0.96,f'Viaje {viaje+1} (camión {viaje+1})   ·   paso {k+1}',fontsize=11,fontweight='bold',color=VC[viaje%4])
    pn.text(0,0.885,f'Carga: {carga} / 250',fontsize=10,color=INK)
    pn.add_patch(plt.Rectangle((0,0.83),1,0.03,color='#e8eef5')); pn.add_patch(plt.Rectangle((0,0.83),carga/250,0.03,color=VC[viaje%4]))
    pn.text(0,0.77,f'Distancia acumulada: {dist}',fontsize=10,color=INK)
    if p['regreso']:
        msg='Fin: todos atendidos → regresa al depósito' if p.get('fin') else 'Ningún cliente cabe en el camión → REGRESA al 0'
        pn.text(0,0.66,msg,fontsize=10.5,fontweight='bold',color='#b5651d')
        pn.text(0,0.59,f'Costo del regreso d({a},0) = {D[a][0]}',fontsize=10,color=INK)
        if not p.get('fin'): pn.text(0,0.52,'Descarga, carga = 0 y sale de nuevo',fontsize=10,color=INK)
    else:
        pn.text(0,0.69,f'Desde el nodo {a}: probabilidad de cada cliente que cabe',fontsize=9.5,color=INK)
        pn.text(0,0.645,r'$p_{ij}=\tau_{ij}^{\alpha}\eta_{ij}^{\beta}\,/\,\Sigma\,\tau_{ik}^{\alpha}\eta_{ik}^{\beta}$   (α=1, β=2)',fontsize=10,color=INK)
        top=p['probs'][:6]
        for r,(j,pr) in enumerate(top):
            y=0.56-r*0.062; elegido=(j==b)
            pn.text(0,y,f'→ {j}',fontsize=9.5,fontweight='bold' if elegido else 'normal',color=GOLD if elegido else INK,va='center')
            pn.add_patch(plt.Rectangle((0.12,y-0.017),0.62*pr/top[0][1],0.034,color=GOLD if elegido else '#9fc9c3'))
            pn.text(0.77,y,f'{100*pr:.1f} %  (d={D[a][j]})',fontsize=8.5,color=INK,va='center')
        extra=len(p['probs'])-len(top)
        yb=0.56-len(top)*0.062
        if extra>0: pn.text(0.12,yb,f'+ {extra} clientes con menor probabilidad',fontsize=8,color='#74869d')
        if p['bloqueados']: pn.text(0,yb-0.06,f'En gris: {len(p["bloqueados"])} clientes que ya no caben',fontsize=8.5,color='#8a97a6')
        if fase=='mueve' or True: pn.text(0,0.08,f'Elegido al azar con esas probabilidades: {b}',fontsize=10,fontweight='bold',color=GOLD)
    fig.text(0.02,0.015,'Trazo esquemático; la distancia sale de la matriz Manhattan. Iteración 1: la feromona es igual en todos los arcos, por eso decide la distancia.',fontsize=7.5,color='#74869d')
    return a_frame(fig)
for k in range(len(pasos)):
    frames.append(dibujar(k,0,'decide')); durs.append(1300 if k<4 else 650)
    for f in np.linspace(0.2,1,4): frames.append(dibujar(k,f,'mueve')); durs.append(70)
frames.append(dibujar(len(pasos),0,'')); durs.append(6000)
guardar(frames,durs,str(Path(__file__).resolve().parent.parent/'assets'/'gif1_hormiga_paso_a_paso.gif')); print(len(frames))
