import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, io
from PIL import Image
from motor import *
plt.rcParams['font.family']='DejaVu Sans'
NAVY='#142943'; TEAL='#0a958a'; GOLD='#d2934c'; GRIS='#c5cfda'; INK='#1d3550'
VC=['#0a958a','#3a76bd','#d2934c','#a15fa2']
def base_mapa(ax):
    ax.set_xlim(-50,46); ax.set_ylim(-52,55); ax.set_aspect('equal'); ax.axis('off')
def nodos(ax,estado=None,etiquetas=True):
    estado=estado or {}
    for i,(x,y) in XY.items():
        if i==0:
            ax.scatter(x,y,s=260,marker='s',c=NAVY,zorder=6); ax.text(x,y,'0',color='w',ha='center',va='center',fontsize=8,fontweight='bold',zorder=7); continue
        e=estado.get(i,'libre')
        fc={'libre':'white','visitado':e if False else '#dfeee9','bloqueado':'#eef1f4'}.get(e,e)
        ec={'libre':INK,'visitado':TEAL,'bloqueado':'#b7c2ce'}.get(e,INK)
        ax.scatter(x,y,s=150,c=fc,edgecolors=ec,linewidths=1.3,zorder=5)
        if etiquetas: ax.text(x,y,str(i),ha='center',va='center',fontsize=6.5,color='#9aa8b6' if e=='bloqueado' else INK,zorder=6)
def a_frame(fig):
    b=io.BytesIO(); fig.savefig(b,format='png',dpi=90,facecolor='white'); plt.close(fig); b.seek(0)
    return Image.open(b).convert('RGB')
def guardar(frames,durs,ruta):
    pal=[f.convert('P',palette=Image.ADAPTIVE,colors=128) for f in frames]
    pal[0].save(ruta,save_all=True,append_images=pal[1:],duration=durs,loop=0,optimize=True)
