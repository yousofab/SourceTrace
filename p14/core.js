const $=id=>document.getElementById(id);
let fa=true;
const L=(f,e)=>fa?f:e;
function add(tag,t='',parent=$('panel')){
 const x=document.createElement(tag);x.textContent=t;parent.append(x);return x
}
function button(t,fn,primary=false,parent){
 const b=add('button',t,parent);if(primary)b.className='primary';b.onclick=fn;return b
}
function page(t,status=''){
 document.getElementById('panel').className='';
 for(const id of ['panel','foot','message'])$(id).replaceChildren();
 $('status').textContent=status;document.documentElement.dir=fa?'rtl':'ltr';document.documentElement.lang=fa?'fa':'en';
 add('h1',t);window.scrollTo(0,0)
}
function download(data,name){
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(data)],{type:'application/json'}));a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),3000)
}
function plan(v){
 return Array.from({length:24},(_,k)=>({id:8*((v+k)%8)+((v>>3)+(k>>3))%8,i:Math.floor(k%12/6),e:Math.floor(k%6/3),j:k%3-1}))
}
function validate(d){
 const ok=x=>{if(!x)throw Error('schema')},num=(x,m)=>Number.isInteger(x)&&x>=0&&x<=m;
 ok(d&&Object.keys(d).sort().join()==='consent,duration,id,lang,list,rows,study,version');
 ok(d.version==='14.0'&&['pilot14-v1','pilot14-cloud'].includes(d.consent)&&['fa','en'].includes(d.lang)&&num(d.list,63)&&num(d.duration,86400000));
 ok(typeof d.id==='string'&&/^[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12}$/.test(d.id));
 const ids=plan(d.list).map(x=>x.id);
 for(const a of [d.rows,d.study]){
  ok(Array.isArray(a)&&a.length===24&&new Set(a.map(x=>x[0])).size===24);
  for(const x of a)ok(Array.isArray(x)&&ids.includes(x[0]))
 }
 let ms=0;
 for(const [k,r] of d.rows.entries()){
  const [id,a,c,b,t,u,h]=r;
  ok(r.length===7&&[0,1,2,3].includes(a)&&[0,1,2,3].includes(b)&&num(c,4)&&(a<2||c===0)&&num(t,86400000)&&num(u,86400000)&&num(h,3));
  ok(Math.floor(ids.indexOf(id)/12)===Math.floor(k/12));ms+=t+u
 }
 for(const r of d.study){ok(r.length===2&&num(r[1],86400000));ms+=r[1]}
 ok(ms<=d.duration+40);return d
}
