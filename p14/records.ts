import {env} from "cloudflare:workers";
import {getChatGPTUser} from "../../chatgpt-auth";
import {validate} from "../../validation";

export const dynamic = 'force-dynamic';
function reply(v:unknown,status=200){
 return Response.json(v,{status,headers:{'Cache-Control':'private, no-store'}})
}
async function handle(req:Request){
 const who=await getChatGPTUser();
 if(!who||req.headers.get("X-SourceTrace")!=="14")return reply(false,403);
 if(req.method!=="GET" && (req.headers.get("Origin")!==new URL(req.url).origin || req.headers.get('Content-Type')!=='application/json'))return reply(false,403);
 const db=env.DB;
 if(!db)return reply(false,503);
 const prefix=who.userId+'|';
 if(req.method==='GET'){
  const r=await db.prepare("SELECT body FROM sessions WHERE substr(id,1,?)=? ORDER BY id").bind(prefix.length,prefix).all<{body:string}>();
  return reply(r.results.map(x=>JSON.parse(x.body)))
 }
 if(Number(req.headers.get('content-length'))>200000)return reply(false,413);
 try{
  const body=await req.text();
  if(body.length>200000)return reply(false,413);
  const x=JSON.parse(body);
  if(req.method==='DELETE'){
   if(typeof x.id!=='string'||!/^[a-f0-9-]{36}$/.test(x.id))return reply(false,400);
   const r=await db.prepare('DELETE FROM sessions WHERE id=?').bind(prefix+x.id).run();
   return reply(true,r.meta.changes?200:404)
  }
  if(!Array.isArray(x)||!x.length||x.length>30)return reply(false,400);
  const statements=x.map(d=>{
   validate(d);
   if(d.consent!=='pilot14-cloud')throw Error();
   return db.prepare('INSERT INTO sessions(id,body) VALUES(?,?)').bind(prefix+d.id,JSON.stringify(d))
  });
  const n=await db.prepare("SELECT COUNT(*) AS n FROM sessions WHERE substr(id,1,?)=?").bind(prefix.length,prefix).first<number>('n');
  if((n||0)+x.length>500)return reply(false,409);
  await db.batch(statements);
  return reply(true,201)
 }catch{return reply(false,400)}
}
export const GET=handle, POST=handle, DELETE=handle;
