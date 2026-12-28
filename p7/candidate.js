function candidate(v){
 if(!Number.isInteger(v)||v<0||v>255)throw Error('list');
 const rot=v%4,arm=(v>>2)%16,flip=v>>6;
 const ids=shuffle(Array.from({length:64},(_,i)=>i),1007);
 const target=ids.filter(i=>i%4!==rot),foil=ids.filter(i=>i%4===rot);
 function cues(ft,r){
   const b=ft^flip^r;
   return {F:ft&1,T:ft>>1,J:b&1,order:b>>1,K:(r+rot)%3}
 }
 const list=[];
 // Within each topic, assign complementary workflows at fixed presentation cues.
 const used=Array(8).fill(0);
 for(let r=0;r<3;r++)for(let t=0;t<4;t++){
   const ft=t^(arm>>2);
   for(let side=0;side<2;side++){
     const d=2*((t+r)%4)+side;
     const pool=target.filter(i=>(i>>3)===d);
     for(let j=0;j<2;j++){
       const w=side^(r%2)^(3*j)^(arm&3);
       list.push({id:pool[2*r+j],I:w&1,E:w>>1,...cues(ft,r),old:1})
     }
     if(side===((r%2)^(arm&1))){
       const fresh=foil.filter(i=>(i>>3)===d);
       list.push({id:fresh[((arm>>1)+used[d]++)%2],...cues(ft,r),old:0})
     }
   }
 }
 return list
}
