import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np, io
from PIL import Image
plt.rcParams['font.family']='DejaVu Sans'
NAVY='#142943'; INK='#1d3550'; MUT='#5e7189'; RED='#c0392b'; GOLD='#d2934c'; TEAL='#0a958a'; BLUE='#3a76bd'
# 3 rutas alternativas (bucles desde el depósito)
R={'A':[(0,0),(2.2,2.2),(4.2,1.2),(0,0)],'B':[(0,0),(2.6,-0.2),(4.6,-1.4),(0,0)],'C':[(0,0),(1.0,-2.4),(3.6,-3.4),(0,0)]}
L={'A':10.0,'B':13.0,'C':16.0}; COL={'A':TEAL,'B':BLUE,'C':GOLD}
M=6; RHO=0.1; Q=1.0; E=6
def probs(t):
    w={k:t[k]*(1/L[k])**2 for k in L}; s=sum(w.values()); return {k:w[k]/s for k in L}
def reparto(p):  # 6 hormigas repartidas según la probabilidad (redondeo de mayor resto)
    raw={k:p[k]*M for k in p}; n={k:int(raw[k]) for k in p}
    for k in sorted(p,key=lambda k:raw[k]-n[k],reverse=True)[:M-sum(n.values())]: n[k]+=1
    return n
def paso(esq,t):
    n=reparto(probs(t)); t={k:(1-RHO)*v for k,v in t.items()}
    if esq=='AS':
        for k in n: t[k]+=n[k]*Q/L[k]
    elif esq=='EAS':
        for k in n: t[k]+=n[k]*Q/L[k]
        t['A']+=E*Q/L['A']                      # refuerzo extra a la mejor ruta conocida
    else:
        mejor=min((k for k in n if n[k]>0),key=lambda k:L[k]); t[mejor]+=Q/L[mejor]
        tmax=1/(RHO*L['A']); tmin=tmax/3
        t={k:min(tmax,max(tmin,v)) for k,v in t.items()}
    return n,t
ESQ=[('AS','Ant System','Todas las hormigas depositan Q/L'),
     ('EAS','Elitista','Todas depositan + refuerzo extra\na la mejor ruta conocida (e·Q/L)'),
     ('MMAS','MAX-MIN','Solo deposita la mejor hormiga;\nla feromona tiene piso y techo')]
USO={'AS':['Problemas pequeños o medianos','Se combina con búsqueda local (2-OPT)','Se necesita explicar cada paso','Se quiere mantener la diversidad'],
     'EAS':['Hay poco tiempo de cómputo','Ya se conoce una buena ruta','Se busca convergencia rápida','Se quiere explotar esa ruta'],
     'MMAS':['Problemas grandes','Hay muchos óptimos locales','Corridas largas','Hay riesgo de estancamiento']}
t0={'AS':{k:0.02 for k in L},'EAS':{k:0.02 for k in L},'MMAS':{k:1/(RHO*L['A']) for k in L}}
IT=12
hist={e:[dict(t=t0[e],n=None)] for e,_,_ in ESQ}
for e,_,_ in ESQ:
    t=t0[e]
    for _ in range(IT):
        n,tn=paso(e,t); hist[e][-1]['n']=n; hist[e].append(dict(t=tn,n=None)); t=tn
def punto(ruta,f):
    P=np.array(R[ruta]); seg=np.linalg.norm(np.diff(P,axis=0),axis=1); d=f*seg.sum()
    for i,s in enumerate(seg):
        if d<=s: return P[i]+(P[i+1]-P[i])*d/s
        d-=s
    return P[-1]
def frame(it,fase,f,final=False):
    fig=plt.figure(figsize=(13.3,7.5),dpi=90)
    fig.text(0.5,0.955,'Tres formas de actualizar la feromona en ACO',ha='center',fontsize=19,fontweight='bold',color=NAVY)
    sub={'recorren':'1 · Las hormigas recorren las rutas (elección por probabilidad)','evapora':'2 · Evaporación: toda la feromona pierde el 10 %','deposita':'3 · Depósito: aquí es donde se diferencian los tres esquemas'}[fase] if not final else '¿Dónde conviene usar cada uno?'
    fig.text(0.5,0.91,f'Iteración {it+1}  ·  {sub}' if not final else sub,ha='center',fontsize=12.5,color=MUT if not final else NAVY,fontweight='normal' if not final else 'bold')
    for c,(e,nom,regla) in enumerate(ESQ):
        x0=0.035+c*0.325
        tc=hist[e][it]['t'] if fase=='recorren' else ({k:(1-RHO)*v for k,v in hist[e][it]['t'].items()} if fase=='evapora' else hist[e][it+1]['t'])
        if final: tc=hist[e][IT]['t']
        ax=fig.add_axes([x0,0.40,0.29,0.42]); ax.set_xlim(-0.8,5.9); ax.set_ylim(-4.0,3.0); ax.axis('off')
        ax.add_patch(plt.Rectangle((-0.8,-4.0),6.7,7.0,facecolor='#f6f9fc',edgecolor='#dbe4ee',lw=1,zorder=0))
        ax.text(2.2,2.65,nom,ha='center',fontsize=15,fontweight='bold',color=NAVY)
        mx=max(max(hist[e][k]['t'].values()) for k in range(IT+1))
        for k in R:
            P=np.array(R[k]); w=1+16*tc[k]/mx
            ax.plot(P[:,0],P[:,1],color=RED,lw=w,alpha=0.35+0.55*min(1,tc[k]/mx),solid_capstyle='round',zorder=1)
            ax.plot(P[:,0],P[:,1],color='white',lw=0.8,ls=':',zorder=2)
            lx,ly=P[2]; ax.text(lx+0.25,ly,f'Ruta {k}\nL = {int(L[k])}',fontsize=8.5,color=INK,va='center',zorder=4)
        for p in [R['A'][1],R['A'][2],R['B'][1],R['B'][2],R['C'][1],R['C'][2]]:
            ax.scatter(*p,s=70,c='white',edgecolors=INK,zorder=3)
        ax.scatter(0,0,s=200,marker='s',c=NAVY,zorder=5); ax.text(0,0,'0',color='w',ha='center',va='center',fontsize=8,fontweight='bold',zorder=6)
        if fase=='recorren' and not final:
            n=hist[e][it]['n']; idx=0
            for k in L:
                for a in range(n[k]):
                    pnt=punto(k,(f+0.06*a)%1); ax.scatter(*pnt,s=55,c='#7a3b12',edgecolors='white',lw=1,zorder=7); idx+=1
        if fase=='deposita' and not final:
            n=hist[e][it]['n']
            if e=='AS': msg='Las 6 hormigas refuerzan\nsu ruta según su longitud'; hl=[k for k in L if n[k]>0]
            elif e=='EAS': msg='Las 6 refuerzan su ruta\n+ refuerzo extra a la Ruta A'; hl=['A']
            else:
                mj=min((k for k in n if n[k]>0),key=lambda k:L[k]); msg=f'Solo refuerza la mejor hormiga\n(Ruta {mj}); luego se aplica piso y techo'; hl=[mj]
            for k in hl:
                P=np.array(R[k]); ax.plot(P[:,0],P[:,1],color='#ffd166',lw=3,alpha=0.9*(0.4+0.6*f),zorder=2)
            ax.text(2.2,-3.7,msg,ha='center',fontsize=9,color=INK,va='bottom',bbox=dict(boxstyle='round,pad=0.3',fc='white',ec='#dbe4ee'))
        # barras de feromona
        bx=fig.add_axes([x0+0.02,0.235,0.25,0.13]); ks=list(L)
        bx.bar(ks,[tc[k] for k in ks],color=[COL[k] for k in ks],width=0.55)
        bx.set_ylim(0,mx*1.12); bx.set_yticks([]); bx.tick_params(labelsize=9)
        for s in ['top','right','left']: bx.spines[s].set_visible(False)
        bx.set_title('Feromona τ por ruta',fontsize=8.5,color=MUT,pad=2)
        if e=='MMAS':
            tmax=1/(RHO*L['A']); tmin=tmax/3
            bx.axhline(tmax,color=NAVY,ls='--',lw=1); bx.axhline(tmin,color=NAVY,ls='--',lw=1)
            bx.text(2.42,tmax,'techo',fontsize=7.5,va='center',color=NAVY); bx.text(2.42,tmin,'piso',fontsize=7.5,va='center',color=NAVY)
        if final:
            box=fig.add_axes([x0,0.015,0.29,0.165]); box.axis('off')
            box.add_patch(plt.Rectangle((0,0),1,1,facecolor='#eaf5f2',edgecolor=TEAL,lw=1.2,transform=box.transAxes))
            box.text(0.5,0.86,'Conviene usarlo cuando…',ha='center',fontsize=10,fontweight='bold',color=TEAL,transform=box.transAxes)
            for i,l in enumerate(USO[e]): box.text(0.05,0.64-i*0.19,'• '+l,fontsize=9.3,color=INK,transform=box.transAxes)
        else:
            fig.text(x0+0.145,0.15,regla,ha='center',va='top',fontsize=10,color=INK,linespacing=1.4)
    if not final: fig.text(0.5,0.02,'Esquema ilustrativo: 3 rutas alternativas y 6 hormigas por iteración. El grosor rojo es la cantidad de feromona.',ha='center',fontsize=8.5,color=MUT)
    b=io.BytesIO(); fig.savefig(b,format='png',facecolor='white'); plt.close(fig); b.seek(0)
    return Image.open(b).convert('RGB')
frames=[];durs=[]
for it in range(IT):
    nmov=10 if it<2 else 4
    for i in range(nmov): frames.append(frame(it,'recorren',i/nmov)); durs.append(110)
    frames.append(frame(it,'evapora',0)); durs.append(1300 if it<2 else 350)
    for f in [0.3,1.0]: frames.append(frame(it,'deposita',f)); durs.append(300 if f<1 else (2600 if it<2 else 600))
frames.append(frame(IT-1,'deposita',1,final=True)); durs.append(9000)
pal=[fr.convert('P',palette=Image.ADAPTIVE,colors=128) for fr in frames]
from pathlib import Path
pal[0].save(str(Path(__file__).resolve().parent.parent/'assets'/'gif4_esquemas_feromona.gif'),save_all=True,append_images=pal[1:],duration=durs,loop=0,optimize=True)

print(len(frames))
for e,_,_ in ESQ: print(e,[ {k:round(v,3) for k,v in h['t'].items()} for h in hist[e][::2]], [h['n'] for h in hist[e][:3]])
