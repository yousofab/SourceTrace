// Plain JavaScript shared by offline page and simulation. No future responses.
const ST9=(()=>{
 const grid=[],prior=[],points=[-Math.sqrt(.6),0,Math.sqrt(.6)],w=[5/18,8/18,5/18];
 for(let i=0;i<81;i++){
   const k=[27,9,3,1].map(n=>Math.floor(i/n)%3);
   grid.push(k.map((j,l)=>[.54,.12,.065,.035][l]+points[j]*[.10,.055,.05,.06][l]));
   prior.push(k.reduce((p,j)=>p*w[j],1))
 }
 const H=p=>p<=0||p>=1?0:-p*Math.log2(p)-(1-p)*Math.log2(1-p);
 const cache=new Map();
 function prob(x,robust=false){
   const {A,B,F,T}=x,key=[A,B,F,T,+robust].join('');
   if(!cache.has(key))cache.set(key,grid.map(([m,d,c,b])=>
    .5+.5*(robust?.86:1)*((m-T*(d+.12*F))*(2*A-1)+c*(2*B-1)-b)));
   return cache.get(key)
 }
 // I(Y; memory,decay | history,x) integrating cross-stage loading and response tilt.
 function gain(p,x,robust=false){
   const a=prob(x,robust);let y=0,h=0;
   for(let j=0;j<81;j+=9){
     let mass=0,z=0;
     for(let i=j;i<j+9;i++){mass+=p[i];z+=p[i]*a[i]}
     if(mass)h+=mass*H(z/mass);
     y+=z
   }
   return Math.max(0,H(y)-h)
 }
 function update(p,x,y,robust=false){
   if(y!==0&&y!==1)return p;
   const a=prob(x,robust);
   let total=0;const next=p.map((v,i)=>{const u=v*(y?a[i]:1-a[i]);total+=u;return u});
   return next.map(v=>v/total)
 }
 function summary(p){
   return [0,1,2,3].map(j=>{
     let mean=0,sq=0;
     for(let i=0;i<81;i++){mean+=p[i]*grid[i][j];sq+=p[i]*grid[i][j]**2}
     return [mean,Math.sqrt(Math.max(0,sq-mean*mean))]
   })
 }
 function key(x){return x.old?[x.T,x.F,x.I,x.E].join(''):'foil'+x.T+x.F}
 function choose(p,x,z,mode,u){
   const robust=mode==='robust',base=mode==='prior'?prior:p;
   const usable=x.old&&[x.A,x.B,z.A,z.B].every(t=>t===0||t===1);
   const a=usable?gain(base,x,robust):0,b=usable?gain(base,z,robust):0;
   const strength=mode==='greedy'?.48:mode==='guarded'?.10:.25;
   const pi=mode==='fixed'||Math.abs(a-b)<1e-12?.5:.5+strength*Math.sign(a-b);
   return {pi,first:u<pi,gainFirst:a,gainSecond:b}
 }
 return {grid,prior,prob,gain,update,summary,key,choose}
})();
if(typeof module!=='undefined')module.exports=ST9;
