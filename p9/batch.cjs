const P=require('./policy.js'),fs=require('fs');
function simulate(rows,mode){
 let p=P.prior,decisions=new Map(),log=[];
 for(const x of rows){
   const k=P.key(x);
   let d=decisions.get(k);
   if(!d){
     const other=rows.find(y=>y.id!==x.id&&P.key(y)===k);
     d=P.choose(p,x,other,mode,x.u);
     decisions.set(k,d)
   }else d={pi:1-d.pi,first:!d.first};
   let ask=mode==='full'||d.first;
   if(ask)p=P.update(p,x,x.y,mode==='robust');
   log.push([+ask,mode==='full'?1:d.pi])
 }
 return [P.summary(p),log]
}
if(require.main===module){
 const input=JSON.parse(fs.readFileSync(0,'utf8'));
 console.log(JSON.stringify(input.map(rows=>['full','fixed','prior','adaptive','greedy','robust'].map(m=>simulate(rows,m)))))
}
module.exports=simulate
