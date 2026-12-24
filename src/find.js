const stop=new Set('hur man jag vi ska kan gör göra det den är att en ett och i på om för med till har vad när av så länge måste får min mitt mina mig oss någon sig'.split(' '));
const norm=s=>s.toLowerCase().replace(/<[^>]*>|\u00ad/g,'').replace(/[^a-zåäö0-9 ]/g,' ').split(/\s+/).filter(x=>x.length>1&&!stop.has(x));
const hit=(q,w)=>q===w?7:(q.length>2&&w.startsWith(q))||(w.length>3&&q.startsWith(w))?2:q.length>4&&w.length>4&&q.slice(0,5)===w.slice(0,5)?1:0;
/* Ger r = artiklar, s = scenarier (bästa först) och first = true om ett scenario passar bättre än bästa artikeln. */
function find(txt){const q=norm(txt),m=(x,l)=>Math.max(0,...l.map(w=>hit(x,w)));
const rank=(L,f)=>L.map(a=>[f(a),a]).filter(x=>x[0]>2).sort((a,b)=>b[0]-a[0]);
const R=rank(AA(),a=>{const t=norm(a.t+' '+a.k),k=norm(a.q),b=norm([a.s,a.w||'',...use(a.ol),...use(a.ul),...use(a.i)].join(' '));return q.reduce((n,x)=>n+m(x,t)*3+m(x,k)*3+m(x,b),0)});
const C=rank(SC,s=>{const t=norm(s.t),k=norm(s.q);return q.reduce((n,x)=>n+m(x,t)*3+m(x,k)*3,0)});
return{r:R.map(x=>x[1]),s:C.map(x=>x[1]),first:C.length>0&&(!R.length||C[0][0]>=R[0][0])}}