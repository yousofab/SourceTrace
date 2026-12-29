const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const ctx=vm.createContext({});
for(const file of ['core.js','stats.js'])vm.runInContext(fs.readFileSync(__dirname+'/'+file,'utf8'),ctx)
let seed=140029;
const u=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
function session(scenario){
 const list=Math.floor(u()*64),offset=(u()-.5)*.24;
 const rows=ctx.plan(list).map(x=>{
  const c=Math.floor(u()*4),p=({positive:[.51,.60,.72,.83],null:[.66,.66,.66,.66],reverse:[.83,.72,.60,.51],select:[.51,.60,.72,.83]})[scenario][c]+offset;
  const ok=u()<p;
  return [x.id,ok?x.i:1-x.i,scenario==='select'&&!ok&&c===3&&u()<.8?0:c+1]
 });
 return {list,rows}
}
const output=['scenario,n,groups,base,raw,shrunk,beats_base,beats_raw,usable'];
for(const scenario of ['positive','null','reverse','select'])for(const n of [5,10,20,40]){
 const sums=Array(6).fill(0);
 for(let b=0;b<300;b++){
  const data=Array.from({length:n},()=>session(scenario));
  const {scores:[x,y,z],totals}=ctx.reliability(data);
  [x,y,z,+(z<x),+(z<y),totals.reduce((s,r)=>s+r[1],0)/(24*n)].forEach((v,j)=>sums[j]+=v)
 }
 output.push([scenario,n,300,...sums.map(x=>(x/300).toFixed(6))].join(','))
}
const a=ctx.plan(0)[0].i;
const result=ctx.reliability([{list:0,rows:[[0,a,1]]},{list:0,rows:[[0,1-a,1]]}]);
assert(Math.abs(result.scores[0]-4/9)<1e-10);
assert.equal(result.scores[1],1);
assert(Math.abs(result.scores[2]-81/169)<1e-10);
fs.writeFileSync(__dirname+'/audit.csv',output.join('\n')+'\n');
