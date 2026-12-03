from pathlib import Path
from comun import *
SEM=4
A=aco(seed=SEM,registrar=True); H=aco(seed=SEM,hibrido=True,registrar=True)
print(A['L'],A['it'],H['L'],H['it'])
its=[1,2,3,4,5,6,8,10,12,15,18,22,26,30,35,40,45,50,55,58,60,65,70,75,80,85,90,92,95,100,110,120,130,140,150,160,170,180,190,200]
def panel(ax,R,t,titulo,color):
    base_mapa(ax); tau=R['snaps'][t]; mx=max(max(r) for r in tau)
    for i in range(N):
        for j in range(i+1,N):
            v=tau[i][j]/mx
            if v>0.04: (x1,y1),(x2,y2)=XY[i],XY[j]; ax.plot([x1,x2],[y1,y2],color='#c0392b',alpha=min(1,v*0.9),lw=0.5+5*v,zorder=2)
    r=R['hist'][t-1]['ruta']
    for k,v in enumerate(viajes(r)):
        ax.plot([XY[n][0] for n in v],[XY[n][1] for n in v],color=VC[k%4],lw=2.0,ls='-',alpha=0.9,zorder=4)
    nodos(ax,etiquetas=True)
    L=R['hist'][t-1]['mejor']
    ax.set_title(f'{titulo}\nmejor hasta ahora: {L}',fontsize=11,fontweight='bold',color=color)
frames=[];durs=[]
for t in its:
    fig=plt.figure(figsize=(11,6.6))
    fig.text(0.02,0.955,f'La colonia aprende · iteración {t} de 200   (24 hormigas por iteración)',fontsize=13,fontweight='bold',color=NAVY)
    fig.text(0.02,0.92,'Rojo = feromona τ (más grueso = más reforzado).  Líneas de color = mejor solución encontrada (4 viajes).  Cada iteración: evaporar 10 % y depositar Q/L.',fontsize=8.5,color='#526881')
    panel(fig.add_axes([0.0,0.25,0.37,0.56]),A,t,'ACO puro',GOLD)
    panel(fig.add_axes([0.36,0.25,0.37,0.56]),H,t,'ACO + 2-OPT',TEAL)
    g=fig.add_axes([0.77,0.40,0.21,0.42])
    for R,c,lab in [(A,GOLD,'ACO puro'),(H,TEAL,'ACO + 2-OPT')]:
        g.plot(range(1,t+1),[h['mejor'] for h in R['hist'][:t]],color=c,lw=2,label=lab)
        g.plot(range(1,t+1),[h['prom'] for h in R['hist'][:t]],color=c,lw=0.9,alpha=0.5)
    g.axhline(682,color=NAVY,ls='--',lw=1); g.text(200,686,'óptimo 682',ha='right',fontsize=7.5,color=NAVY)
    g.set_xlim(1,200); g.set_ylim(640,1150); g.set_xlabel('iteración',fontsize=8); g.set_ylabel('distancia',fontsize=8); g.tick_params(labelsize=7)
    g.legend(fontsize=7.5,loc='upper right',frameon=False); g.set_title('Convergencia\n(línea delgada = promedio hormigas)',fontsize=8.5,color=INK)
    for s in ['top','right']: g.spines[s].set_visible(False)
    tx=fig.add_axes([0.02,0.01,0.96,0.21]); tx.axis('off')
    ha=A['hist'][t-1]; hh=H['hist'][t-1]
    tx.text(0,0.85,f"ACO puro: promedio de las hormigas {ha['prom']:.0f} · mejor de esta iteración {ha['mejor_it']}",fontsize=9.5,color=GOLD)
    tx.text(0,0.62,f"ACO + 2-OPT: promedio {hh['prom']:.0f} · a la mejor hormiga de cada iteración se le aplica 2-OPT en cada viaje y deposita con su ruta mejorada",fontsize=9.5,color=TEAL)
    msg=''
    if t>=H['it']: msg=f"ACO + 2-OPT llegó al óptimo 682 en la iteración {H['it']}. "
    if t>=A['it']: msg+=f"ACO puro se estabiliza en {A['L']} (iteración {A['it']}): brecha {100*(A['L']/682-1):.1f} %."
    tx.text(0,0.30,msg,fontsize=10.5,fontweight='bold',color=NAVY)
    tx.text(0,0.04,'Misma semilla, mismos parámetros: m = 24, α = 1, β = 2, ρ = 0,1, Q = 1, capacidad 250. Trazo esquemático; distancias Manhattan.',fontsize=7.5,color='#74869d')
    frames.append(a_frame(fig)); durs.append(2200 if t in (1,H['it'],A['it']) else 450)
durs[-1]=6000
guardar(frames,durs,str(Path(__file__).resolve().parent.parent/'assets'/'gif2_colonia_aprende.gif')); print(len(frames))
