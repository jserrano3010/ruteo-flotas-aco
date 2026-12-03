(function(){
const $=id=>document.getElementById(id);
const DATA=JSON.parse($('datos-json').textContent);
const C={teal:'#0a958a',blue:'#3a76bd',gold:'#d2934c',plum:'#a15fa2',navy:'#142943',grey:'#9fb0c2',ink:'#1d3550'};
const VEH=[C.teal,C.blue,C.gold,C.plum];
const fmt=(x,d=0)=>x.toLocaleString('es-CO',{minimumFractionDigits:d,maximumFractionDigits:d});
const XY={};DATA.nodos.forEach(n=>XY[n.id]=[n.x,n.y]);
const baseLayout=(extra={})=>Object.assign({margin:{l:46,r:14,t:10,b:40},paper_bgcolor:'rgba(0,0,0,0)',plot_bgcolor:'#f8fbff',font:{family:'Inter,Segoe UI,Arial,sans-serif',size:11,color:'#4d6179'},showlegend:false,hovermode:'closest'},extra);
const mapAxes={xaxis:{showgrid:true,gridcolor:'#e9eff6',zeroline:false,dtick:10,range:[-50,46],title:'',constrain:'domain'},yaxis:{showgrid:true,gridcolor:'#e9eff6',zeroline:false,dtick:10,range:[-52,54],scaleanchor:'x',title:'',constrain:'domain'}};
const cfg={displayModeBar:false,responsive:true};

// navegación
function setupNav(){
 const links=[...document.querySelectorAll('.side-link[href^="#"]')];
 const secs=links.map(l=>document.querySelector(l.getAttribute('href'))).filter(Boolean);
 const obs=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){links.forEach(l=>l.classList.toggle('active',l.getAttribute('href')==='#'+e.target.id))}})},{rootMargin:'-20% 0px -70% 0px'});
 secs.forEach(s=>obs.observe(s));
 const btn=$('mobile-menu');if(btn)btn.onclick=()=>{const sb=$('sidebar');const o=sb.classList.toggle('mobile-open');btn.setAttribute('aria-expanded',o)};
 // abrir glosario completo al seguir un enlace de símbolo
 document.querySelectorAll('a[href^="#g-"]').forEach(a=>a.addEventListener('click',()=>{const d=$('glosario-completo');if(d)d.open=true}));
 if(location.hash.startsWith('#g-')){const d=$('glosario-completo');if(d)d.open=true}
}
function renderMath(){if(window.renderMathInElement)renderMathInElement(document.body,{delimiters:[{left:'$$',right:'$$',display:true},{left:'\\(',right:'\\)',display:false}],throwOnError:false})}

// distancias
function setupDistances(){
 const f=$('from-node'),t=$('to-node');
 DATA.nodos.forEach(n=>{f.add(new Option(n.id,n.id));t.add(new Option(n.id,n.id))});
 f.value=0;t.value=17;
 const upd=()=>{const i=+f.value,j=+t.value,[xi,yi]=XY[i],[xj,yj]=XY[j];
  $('distance-result').textContent=`Nodo ${i} a ${j} · |${xi} − ${xj}| + |${yi} − ${yj}| = ${DATA.dist[i][j]}`;
  document.querySelectorAll('.matrix-cell').forEach(c=>c.classList.toggle('selected',+c.dataset.i===i&&+c.dataset.j===j))};
 f.onchange=upd;t.onchange=upd;
 const mx=Math.max(...DATA.dist.flat());
 let h='<table class="matrix-table"><thead><tr><th></th>'+DATA.dist.map((_,j)=>`<th>${j}</th>`).join('')+'</tr></thead><tbody>';
 DATA.dist.forEach((r,i)=>{h+=`<tr><th>${i}</th>`+r.map((v,j)=>`<td class="matrix-cell" data-i="${i}" data-j="${j}" style="background:rgba(10,149,138,${(0.05+0.5*v/mx).toFixed(2)})">${v}</td>`).join('')+'</tr>'});
 $('distance-matrix').innerHTML=h+'</tbody></table>';
 $('distance-matrix').addEventListener('click',e=>{const c=e.target.closest('.matrix-cell');if(c){f.value=c.dataset.i;t.value=c.dataset.j;upd()}});
 upd();
}

// trazos
function nodeTrace(){
 const cl=DATA.nodos.filter(n=>n.id>0);
 return [{x:cl.map(n=>n.x),y:cl.map(n=>n.y),mode:'markers+text',text:cl.map(n=>n.id),textposition:'middle center',textfont:{size:8,color:C.ink},marker:{size:15,color:'#fff',line:{color:C.ink,width:1.2}},hovertext:cl.map(n=>`Cliente ${n.id}<br>q = ${n.demanda}`),hoverinfo:'text'},
  {x:[0],y:[0],mode:'markers+text',text:['0'],textfont:{color:'#fff',size:9},marker:{size:20,symbol:'square',color:C.navy},hovertext:['Centro de distribución'],hoverinfo:'text'}];
}
function lineTrace(seq,color,dash,name){return{x:seq.map(i=>XY[i][0]),y:seq.map(i=>XY[i][1]),mode:'lines',line:{color,width:2.4,dash:dash||'solid'},hoverinfo:'skip',name}}
function routeTraces(viajes){
 const tr=[];viajes.forEach((v,k)=>{const r=v.ruta;
  tr.push(lineTrace(r.slice(0,-1),VEH[k%4],'solid',`Vehículo ${k+1}`));
  tr.push(lineTrace(r.slice(-2),VEH[k%4],'dot',`Regreso ${k+1}`));});
 return tr;
}
function plots(){
 if(!window.Plotly)return;
 // nodos con demanda
 const cl=DATA.nodos.filter(n=>n.id>0);
 Plotly.newPlot('plot-nodos',[{x:cl.map(n=>n.x),y:cl.map(n=>n.y),mode:'markers+text',text:cl.map(n=>n.id),textfont:{size:8,color:'#fff'},marker:{size:cl.map(n=>8+n.demanda/2.2),color:C.teal,opacity:.85,line:{color:'#fff',width:1}},hovertext:cl.map(n=>`Cliente ${n.id}<br>(${n.x}, ${n.y})<br>q = ${n.demanda}`),hoverinfo:'text'},nodeTrace()[1]],baseLayout(mapAxes),cfg);
 Plotly.newPlot('plot-tsp',[lineTrace(DATA.tsp.slice(0,-1),C.grey),lineTrace(DATA.tsp.slice(-2),C.grey,'dot'),...nodeTrace()],baseLayout(mapAxes),cfg);
 Plotly.newPlot('plot-cvrp',[...routeTraces(DATA.aco2.viajes),...nodeTrace()],baseLayout(mapAxes),cfg);
 // convergencia
 const it=DATA.aco.hist.map(h=>h.it);
 Plotly.newPlot('plot-conv-aco',[
  {x:it,y:DATA.aco.hist.map(h=>h.prom),name:'Promedio de las hormigas',line:{color:C.gold,width:1},opacity:.55},
  {x:it,y:DATA.aco.hist.map(h=>h.mejor),name:'Mejor encontrada',line:{color:C.gold,width:2.6}},
  {x:[1,200],y:[682,682],name:'Óptimo 682',line:{color:C.navy,dash:'dash',width:1}}],
  baseLayout({showlegend:true,legend:{orientation:'h',y:1.12},xaxis:{title:'Iteración',gridcolor:'#e9eff6'},yaxis:{title:'Distancia',gridcolor:'#e9eff6',range:[650,1150]}}),cfg);
 Plotly.newPlot('plot-conv-both',[
  {x:it,y:DATA.aco.hist.map(h=>h.mejor),name:'ACO',line:{color:C.gold,width:2.6}},
  {x:it,y:DATA.aco2.hist.map(h=>h.mejor),name:'ACO + 2-OPT',line:{color:C.teal,width:2.6}},
  {x:[1,200],y:[682,682],name:'Óptimo 682',line:{color:C.navy,dash:'dash',width:1}}],
  baseLayout({showlegend:true,legend:{orientation:'h',y:1.12},xaxis:{title:'Iteración',gridcolor:'#e9eff6'},yaxis:{title:'Mejor distancia',gridcolor:'#e9eff6',range:[670,780]}}),cfg);
 // feromona
 Plotly.newPlot('plot-heat',[{z:DATA.aco2.heat,type:'heatmap',colorscale:[[0,'#f8fbff'],[0.15,'#f3d9cf'],[0.5,'#d98468'],[1,'#8e2a1c']],hovertemplate:'Arco %{y}–%{x}<br>τ = %{z:.4f}<extra></extra>',colorbar:{thickness:10,len:.8}}],
  baseLayout({margin:{l:34,r:6,t:6,b:30},xaxis:{dtick:1,tickfont:{size:8}},yaxis:{dtick:1,tickfont:{size:8},autorange:'reversed'}}),cfg);
 // utilización
 const V=DATA.aco2.viajes;
 Plotly.newPlot('plot-util',[{type:'bar',x:V.map((v,k)=>`Vehículo ${k+1}`),y:V.map(v=>100*v.carga/250),marker:{color:VEH},text:V.map(v=>`${fmt(100*v.carga/250,1)} %`),textposition:'outside',hovertemplate:'%{x}: %{y:.1f} %<extra></extra>'}],
  baseLayout({margin:{l:40,r:10,t:16,b:30},yaxis:{range:[0,115],title:'Utilización %',gridcolor:'#e9eff6'}}),cfg);
 // comparación
 const cp=DATA.comp.filter(c=>!/α = 0,[35]/.test(c.m));
 const col=m=>/mejorado/.test(m)?C.teal:/^ACO$/.test(m)?C.gold:/exacto/.test(m)?C.blue:/GRASP/.test(m)?'#8fa3b8':'#b5c8d8';
 Plotly.newPlot('plot-comp-dist',[{type:'bar',orientation:'h',y:cp.map(c=>c.m),x:cp.map(c=>c.best),marker:{color:cp.map(c=>col(c.m))},text:cp.map(c=>c.best),textposition:'outside',hovertemplate:'%{y}: %{x}<extra></extra>'}],
  baseLayout({margin:{l:170,r:30,t:6,b:36},xaxis:{range:[0,980],title:'Mejor distancia',gridcolor:'#e9eff6'},yaxis:{autorange:'reversed'}}),cfg);
 Plotly.newPlot('plot-comp-time',[{type:'bar',orientation:'h',y:cp.map(c=>c.m),x:cp.map(c=>c.t),marker:{color:cp.map(c=>col(c.m))},text:cp.map(c=>c.t<0.001?'< 0,001 s':`${fmt(c.t,c.t<0.1?3:2)} s`),textposition:'outside',hovertemplate:'%{y}: %{x:.4f} s<extra></extra>'}],
  baseLayout({margin:{l:170,r:50,t:6,b:36},xaxis:{type:'log',title:'Segundos (escala log)',gridcolor:'#e9eff6',range:[-4.3,1.7]},yaxis:{autorange:'reversed'}}),cfg);
}
window.addEventListener('DOMContentLoaded',()=>{setupNav();setupDistances()});
window.addEventListener('load',()=>{renderMath();try{plots()}catch(e){console.error(e)}});
})();
