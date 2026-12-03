import json, time, statistics as st
from pathlib import Path
from motor import *
AQUI = Path(__file__).resolve().parent
def tm(fn,**kw):
    t=time.perf_counter(); r=fn(**kw); return r,time.perf_counter()-t
S=range(5); SEM=4
# vecino
vc=vecino()
# GRASP
grasp_res={}
for al in [0.1,0.3,0.5]:
    rs=[tm(grasp,alpha=al,seed=s) for s in S]
    grasp_res[str(al)]=dict(costos=[r[0][0] for r in rs],iter=[r[0][2] for r in rs],tiempo=st.mean(r[1] for r in rs),
        tiempo_mejor=st.mean(r[1]*r[0][2]/200 for r in rs),mejor_ruta=min(rs,key=lambda r:r[0][0])[0][1])
# ACO y ACO+2OPT
def corre(h):
    rs=[tm(aco,seed=s,hibrido=h) for s in S]
    return dict(costos=[r[0]['L'] for r in rs],iter=[r[0]['it'] for r in rs],tiempo=st.mean(r[1] for r in rs),
                tiempo_mejor=st.mean(r[1]*r[0]['it']/200 for r in rs))
aco_res=corre(False); hib_res=corre(True)
A=aco(seed=SEM,registrar=True); H=aco(seed=SEM,hibrido=True,registrar=True)
def viajes_info(r):
    return [dict(ruta=v,carga=sum(q[i] for i in v),dist=costo(v),regreso=D[v[-2]][0]) for v in viajes(r)]
def top_tau(R):
    tau=R['snaps'][200]; arr=[(tau[i][j],i,j) for i in range(N) for j in range(i+1,N)]; arr.sort(reverse=True)
    return [dict(arco=f'{i}–{j}',tau=round(t,4),d=D[i][j]) for t,i,j in arr[:10]]
heat=[[round(x,5) for x in row] for row in A['snaps'][200]]
heatH=[[round(x,5) for x in row] for row in H['snaps'][200]]
# exacto (tiempo medido aparte con el script original)
exacto=dict(costo=682,tiempo=11.9,rondas_cortes=35,solver='HiGHS (scipy.optimize.milp)',rutas=[dict(ruta=r,carga=sum(q[i] for i in r),dist=costo(r)) for r in INST['optimo_exacto']['rutas']])
# primer paso desde el depósito
w={j:(1/D[0][j])**2 for j in range(1,N)}; s=sum(w.values())
prob0=[dict(nodo=j,d=D[0][j],p=round(100*w[j]/s,1)) for j in sorted(w,key=w.get,reverse=True)]
# costo por km (ilustrativo)
diesel=11200; rend=25; part=0.402
ckm=round(diesel/rend/part)
dist={'Vecino más cercano':costo(vc),'GRASP sin 2-OPT':min(grasp_res['0.1']['costos']),'ACO':A['L'],'ACO + 2-OPT':H['L']}
costo_ops={k:dict(km=v,costo=v*ckm) for k,v in dist.items()}
dias=300
ahorro={k:dict(km_dia=v-682,ahorro_dia=(v-682)*ckm,ahorro_anual=(v-682)*ckm*dias) for k,v in dist.items()}
sens=json.load(open(AQUI / 'sens.json'))
data=dict(meta=dict(titulo='Ruteo de flota con capacidad limitada mediante colonia de hormigas',programa='Maestría en Ingeniería Industrial · Universidad del Norte',investigadores=['Jairo Andrés Serrano Meléndez','Edwin Yunis'],tutor='Alcides Santander',semilla_ilustrativa=SEM,
  parametros=dict(m=24,iteraciones=200,alpha=1,beta=2,rho=0.1,Q=1,C=250,semillas=5),equipo='2 núcleos · Python 3 · sin paralelizar'),
  nodos=INST['nodos'],dist=D,demanda_total=835,
  vecino=dict(ruta=vc,costo=costo(vc),viajes=viajes_info(vc),tiempo=0.0001),
  grasp=grasp_res,
  aco=dict(resumen=aco_res,ilustrativa=dict(costo=A['L'],it=A['it'],viajes=viajes_info(A['ruta']),hist=[dict(it=h['it'],mejor=h['mejor'],prom=round(h['prom'],1),mejor_it=h['mejor_it']) for h in A['hist']],top=top_tau(A),tau0=A['t0'],Lvc=A['Lvc'],heat=heat)),
  aco2=dict(resumen=hib_res,ilustrativa=dict(costo=H['L'],it=H['it'],viajes=viajes_info(H['ruta']),hist=[dict(it=h['it'],mejor=h['mejor'],prom=round(h['prom'],1),mejor_it=h['mejor_it']) for h in H['hist']],top=top_tau(H),heat=heatH)),
  exacto=exacto,sensibilidad=sens,prob_inicial=prob0,
  ejemplo_2opt=dict(antes=[0,17,20,9,2,1,8,18,0],despues=[0,17,20,18,8,1,2,9,0],costo_antes=172,costo_despues=166,quita=[[20,9,13],[18,0,75]],pone=[[20,18,48],[9,0,34]]),
  economia=dict(supuestos=dict(diesel_cop_galon=diesel,fuente_diesel='Portafolio, 1 de abril de 2026',rendimiento_km_galon=rend,participacion_combustible=part,fuente_participacion='DANE, ICTC, ponderación del grupo Combustibles (40,20 %)',unidad='1 unidad de distancia = 1 km',dias_operacion=dias),
    costo_km=ckm,costo_operacion=costo_ops,ahorro_vs_optimo=ahorro))
json.dump(data,open(AQUI.parent / 'data' / 'resultados_aco.json','w'),ensure_ascii=False)
print(json.dumps(dict(ckm=ckm,ahorro=ahorro,aco=aco_res,hib=hib_res,g={k:(v['costos'],round(v['tiempo'],4)) for k,v in grasp_res.items()}),ensure_ascii=False,indent=0))
