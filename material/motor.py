"""Motor de ruteo CVRP: ACO con regreso por capacidad, ACO + 2-OPT, GRASP y vecino más cercano.

Lee la instancia de ../data/instancia.json. Solo usa la biblioteca estándar de Python.
"""
import json, random, math
from pathlib import Path
INST = json.loads((Path(__file__).resolve().parent.parent / 'data' / 'instancia.json').read_text(encoding='utf-8'))
D = INST['dist']; q = {n['id']: n['demanda'] for n in INST['nodos']}; XY = {n['id']: (n['x'], n['y']) for n in INST['nodos']}
N = len(D); CAP = INST['capacidad']
def costo(r): return sum(D[a][b] for a,b in zip(r,r[1:]))
def viajes(r):
    out=[];cur=[0]
    for x in r[1:]:
        cur.append(x)
        if x==0: out.append(cur); cur=[0]
    return [v for v in out if len(v)>2]
def unir(vs):
    r=[0]
    for v in vs: r+=v[1:]
    return r
def vecino():
    nv=set(range(1,N)); r=[0]; c=0; carga=0
    while nv:
        f=[j for j in nv if q[j]<=CAP-carga]
        if not f: r.append(0); c=0; carga=0; continue
        j=min(f,key=lambda j:(D[c][j],j)); r.append(j); nv.remove(j); carga+=q[j]; c=j
    return r+[0]
def two_opt(v):
    best=v[:];imp=True
    while imp:
        imp=False
        for i in range(1,len(best)-2):
            for j in range(i+1,len(best)-1):
                n=best[:i]+best[i:j+1][::-1]+best[j+1:]
                if costo(n)<costo(best): best=n;imp=True
    return best
def grasp(alpha=0.3,it=200,seed=0):
    rnd=random.Random(seed); best=None;Lb=1e9;itb=0
    for t in range(it):
        nv=set(range(1,N)); r=[0]; c=0; carga=0
        while nv:
            f=[j for j in nv if q[j]<=CAP-carga]
            if not f: r.append(0); c=0; carga=0; continue
            f.sort(key=lambda j:D[c][j]); lrc=f[:max(1,math.ceil(alpha*len(f)))]
            j=rnd.choice(lrc); r.append(j); nv.remove(j); carga+=q[j]; c=j
        r.append(0); L=costo(r)
        if L<Lb: Lb,best,itb=L,r,t+1
    return Lb,best,itb
def aco(m=24,it=200,a=1,b=2,rho=0.1,Q=1,seed=0,hibrido=False,registrar=False):
    rnd=random.Random(seed)
    Lvc=costo(vecino()); t0=1/(N*Lvc)
    tau=[[t0]*N for _ in range(N)]
    eta=[[0 if i==j else 1/D[i][j] for j in range(N)] for i in range(N)]
    best=None;Lb=1e9;itb=0;hist=[];snaps={};paso1=None
    for t in range(it):
        rutas=[]
        for k in range(m):
            nv=set(range(1,N)); r=[0]; c=0; carga=0; pasos=[]
            while nv:
                f=[j for j in nv if q[j]<=CAP-carga]
                if not f:
                    pasos.append(dict(desde=c,hacia=0,regreso=True,carga=carga)); r.append(0); c=0; carga=0; continue
                w=[tau[c][j]**a*eta[c][j]**b for j in f]; s=sum(w)
                j=rnd.choices(f,weights=w)[0]
                pasos.append(dict(desde=c,hacia=j,regreso=False,carga=carga,probs=sorted([(f[i],w[i]/s) for i in range(len(f))],key=lambda x:-x[1]),bloqueados=[x for x in nv if x not in f]))
                r.append(j); nv.remove(j); carga+=q[j]; c=j
            pasos.append(dict(desde=c,hacia=0,regreso=True,carga=carga,fin=True))
            r.append(0); rutas.append([costo(r),r])
            if t==0 and k==0: paso1=pasos
        if hibrido:
            i_mej=min(range(m),key=lambda i:rutas[i][0])
            mej=unir([two_opt(v) for v in viajes(rutas[i_mej][1])]); rutas[i_mej]=[costo(mej),mej]
        for L,r in rutas:
            if L<Lb: Lb,best,itb=L,r,t+1
        for i in range(N):
            for j in range(N): tau[i][j]*=(1-rho)
        for L,r in rutas:
            for x,y in zip(r,r[1:]): tau[x][y]+=Q/L; tau[y][x]+=Q/L
        hist.append(dict(it=t+1,mejor_it=min(L for L,_ in rutas),prom=sum(L for L,_ in rutas)/m,mejor=Lb,ruta=best))
        if registrar: snaps[t+1]=[row[:] for row in tau]
    return dict(L=Lb,ruta=best,it=itb,hist=hist,snaps=snaps,paso1=paso1,t0=t0,Lvc=Lvc)
