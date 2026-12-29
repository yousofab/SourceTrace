const {stripTypeScriptTypes}=require('node:module'),{DatabaseSync}=require('node:sqlite'),fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const db=new DatabaseSync(':memory:');
db.exec('CREATE TABLE sessions (id TEXT PRIMARY KEY NOT NULL,body TEXT NOT NULL)');
const DB={prepare(sql){const stmt=db.prepare(sql);return {bind(...args){return {all:()=>({results:stmt.all(...args)}),first:k=>stmt.get(...args)[k],run:()=>({meta:stmt.run(...args)})}}}},batch(stmts){
 db.exec('BEGIN');try{for(const s of stmts)s.run();db.exec('COMMIT')}catch(e){db.exec('ROLLBACK');throw e}
}};
let user=null;
const ctx=vm.createContext({env:{DB},getChatGPTUser:()=>user,URL,Response});
const read=f=>fs.readFileSync(__dirname+'/'+f,'utf8');
vm.runInContext(read('core.js'),ctx);
vm.runInContext(stripTypeScriptTypes(read('records.ts').replace(/^import.*$|^export.*$/gm,'')),ctx);
const origin='https://test.invalid';
const send=(method='GET',d,from=origin)=>ctx.handle(new Request(origin+'/api/records',{method,headers:{Origin:from,'Content-Type':'application/json','X-SourceTrace':'14'},body:JSON.stringify(d)}));
(async()=>{
 const f=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
 assert.equal((await send()).status,403);
 user={userId:'test'};
 assert.equal((await send('POST',[{...f,consent:'pilot14-v1'}])).status,400);
 assert.equal((await send('POST',[f],'https://other.invalid')).status,403);
 assert.equal((await send('POST',[f])).status,201);
 const f2={...f,id:'00000000-0000-4000-8000-000000000001'};
 assert.equal((await send('POST',[f2,f])).status,400);
 assert.equal((await (await send()).json()).length,1);
 user.userId='second';
 assert.equal((await (await send()).json()).length,0);
 assert.equal((await send('DELETE',{id:f.id})).status,404);
 user.userId='test';
 assert.equal((await send('DELETE',{id:f.id})).status,200);
 assert.equal((await (await send()).json()).length,0);
 console.log('PASS: SQLite-backed handler, permissions, withdrawal, duplicate rollback')
})().catch(e=>{console.error(e);process.exit(1)});
