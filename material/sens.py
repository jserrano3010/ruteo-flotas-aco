from motor import *
import statistics as st, json
from pathlib import Path
out=[]
for h in [False,True]:
    for p in [dict(b=2,rho=0.1),dict(b=2,rho=0.3),dict(b=5,rho=0.1)]:
        r=[aco(seed=s,hibrido=h,**p) for s in range(5)]
        Ls=[x['L'] for x in r]; its=[x['it'] for x in r]
        out.append(dict(m='ACO + 2-OPT' if h else 'ACO',p=f"β={p['b']}, ρ={p['rho']}",mejor=min(Ls),prom=st.mean(Ls),desv=round(st.pstdev(Ls),1),it=st.mean(its),brecha=round(100*(st.mean(Ls)/682-1),2)))
        print(out[-1])
json.dump(out,open(Path(__file__).resolve().parent / 'sens.json','w'),ensure_ascii=False)
