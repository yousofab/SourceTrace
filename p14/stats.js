const mean=a=>a.length?a.reduce((x,y)=>x+y,0)/a.length:null;
function median(a){
 const x=a.slice().sort((x,y)=>x-y),i=Math.floor(x.length/2);
 return x.length?(x[i]+x[x.length-1-i])/2:null
}
function metrics(d){
 validate(d);
 const map=new Map(plan(d.list).map(x=>[x.id,x]));
 const r={id:d.id,lang:d.lang,min:d.duration/60000,fast:0,hidden:0,skip:0,unknown:0,skipPlus:0,skipMinus:0,
          yes:[],no:[],none:[],before:[],after:[],time:[],low:[],high:[],delta:[],lower:0,upper:0,change:[]};
 for(const [id,a,c,b,t,u,h] of d.rows){
  const {i,j}=map.get(id);
  r.fast+=Number(t<250||u<250);r.hidden+=Number(h>0);
  r.skip+=Number(a===3||b===3);r.unknown+=Number(a===2||b===2);
  if(a<2){
   r.before.push(+(a===i));
   if(c>0)r[c>2?'high':'low'].push(+(a===i));
   if(!(h&1)&&t>=250&&t<=60000)r.time.push(t)
  }
  if(b<2)r.after.push(+(b===i));
  if(a<2&&b<2)r[j<0?'none':j?'yes':'no'].push(+(a!==b));
  if(j<0)continue;
  if(a===3||b===3)r[j?'skipPlus':'skipMinus']++;
  const sign=j?1:-1;
  const diff=sign*((b===1)-(a===1))/8;
  r.delta.push(diff);
  r.lower+=diff-Number((j? a:b)===3)/8;
  r.upper+=diff+Number((j? b:a)===3)/8;
 }
 r.effect=r.delta.reduce((x,y)=>x+y,0);r.rt=median(r.time);
 r.flag=r.fast>=5||r.hidden>=3||r.skip>=5;
 return r
}
function interval(x){
 if(x.length<5)return null;
 let seed=13;
 const random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const a=Array.from({length:2000},()=>mean(x.map(()=>x[Math.floor(random()*x.length)]))).sort((a,b)=>a-b);
 return [a[49],a[1949]]
}
function merge(map,items){
 const tmp=new Map(map);
 for(const d of items){
  validate(d);
  const old=tmp.get(d.id);
  if(old&&Object.keys(old).some(k=>JSON.stringify(old[k])!==JSON.stringify(d[k])))throw Error('conflict');
  tmp.set(d.id,d)
 }
 return tmp
}
// Each validation fold omits the entire session, including all its outcomes.
function reliability(records,strength=12){
 const counts=records.map(d=>{
  const truth=new Map(plan(d.list).map(x=>[x.id,x.i]));
  const a=Array.from({length:4},()=>[0,0]);
  for(const [id,y,c] of d.rows)if(y<2&&c){a[c-1][0]+=+(y===truth.get(id));a[c-1][1]++}
  return a
 }).filter(row=>row.some(v=>v[1]));
 const totals=Array.from({length:4},(_,j)=>[0,1].map(k=>counts.reduce((s,r)=>s+r[j][k],0)));
 const losses=counts.map(row=>{
  const train=totals.map(([h,n],j)=>[h-row[j][0],n-row[j][1]]);
  const base=(1+train.reduce((s,r)=>s+r[0],0))/(2+train.reduce((s,r)=>s+r[1],0));
  const sum=row.reduce((s,r)=>s+r[1],0);
  return [0,1,2].map(method=>row.reduce((s,[h,n],j)=>{
   const [right,total]=train[j],p=method===0?base:method===1?(total?right/total:base):(right+strength*base)/(total+strength);
   return s+h*(1-p)**2+(n-h)*p*p
  },0)/sum)
 });
 return {totals,n:counts.length,scores:[0,1,2].map(i=>mean(losses.map(l=>l[i])))}
}
