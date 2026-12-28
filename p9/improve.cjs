const P=require('./policy.js'),fs=require('fs');
function fit(rows,mode){
 let p=P.prior;
 const plan=new Map();
 return rows.map(x=>{
  let d=plan.get(P.key(x));
  if(!d){
   const z=rows.find(y=>y.id!==x.id&&P.key(y)===P.key(x));
   d=P.choose(p,x,z,mode,x.u);
   const pred=z=>P.prob(z).reduce((s,v,i)=>s+p[i]*(v-.5),0);
   d.center=pred(x);d.partner=pred(z);
   plan.set(P.key(x),d)
  }else d={pi:1-d.pi,first:!d.first,center:d.partner};
  if(d.first)p=P.update(p,x,x.y);
  return [+d.first,d.pi,d.center]
 })
}
const input=JSON.parse(fs.readFileSync(0,'utf8'));
console.log(JSON.stringify(input.map(rows=>['fixed','adaptive','guarded'].map(m=>fit(rows,m)))))
