const assert=require('node:assert/strict');
const fs=require('node:fs');
const source=fs.readFileSync('task.js','utf8').split('const origin=')[0];
const schedule=Function('bank','words',source+';return schedule')(Array(64).fill(0),Array(48).fill(0));
for(const mode of ['balanced','focused','words']){
 for(let run=0;run<1000;run++){
  const rows=schedule(mode),word=mode==='words';
  assert.equal(new Set(rows.map(x=>x.id)).size,word?48:60);
  if(word){
   for(let j=0;j<2;j++)for(let k=0;k<2;k++)assert.equal(rows.filter(x=>x.pos===j&&x.truth===k).length,12);
   continue
  }
  for(const block of [0,1]){
   const a=rows.filter(x=>x.block===block);
   assert.equal(a.length,30);
   assert.equal(a.filter(x=>x.filler).length,3);
  }
  for(let j=0;j<9;j++){
   const a=rows.filter(x=>!x.filler&&3*x.cue+x.probe===j);
   const n=mode==='balanced'?6:[4,4,6,8,8,4,8,8,4][j];
   assert.equal(a.length,n);
   for(const k of ['loc','pos','block'])assert.equal(a.filter(x=>x[k]).length,n/2);
   for(const k of ['truth','other'])assert.equal(new Set(a.map(x=>x[k])).size,3);
   assert(a.every(x=>x.truth!==x.other));
   assert.equal(new Set(a.map(x=>x.truth*3+x.other)).size,Math.min(n,6))
  }
 }
}
console.log('3000 schedules passed')
