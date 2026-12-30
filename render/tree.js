const {chromium}=require('playwright'),fs=require('fs'),http=require('http');
const S=__dirname;const srv=http.createServer((q,r)=>{const m={'/three.js':'/tw/package/build/three.module.js','/ez.js':'/ez/package/build/ez-tree.es.js'}[q.url];
 if(m){r.setHeader('content-type','text/javascript');r.end(fs.readFileSync(S+m))}else{r.setHeader('content-type','text/html');r.end('<script type="importmap">{"imports":{"three":"/three.js"}}</script><script type="module">import {Tree} from "/ez.js";window.T=Tree;</script>')}}).listen(8123);
(async()=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log(e.message));await p.goto('http://localhost:8123/');await p.waitForFunction(()=>window.T);
for(const [n,preset,seed] of [['oak1','Oak Medium',11],['ash1','Ash Medium',5],['ash2','Ash Small',9],['bush1','Bush 1',3],['bush2','Bush 2',7],['aspen','Aspen Small',4]]){
 const o=await p.evaluate(([pr,sd])=>{const t=new T();t.loadPreset(pr);t.options.seed=sd;t.generate();const g=m=>({p:[...m.geometry.attributes.position.array].map(v=>+v.toFixed(3)),u:[...m.geometry.attributes.uv.array].map(v=>+v.toFixed(3)),i:[...m.geometry.index.array]});return{b:g(t.branchesMesh),l:g(t.leavesMesh),leaf:t.options.leaves.type,bark:t.options.bark.type}},[preset,seed]);
 fs.writeFileSync(S+'/as/'+n+'.json',JSON.stringify(o));const y=o.b.p.filter((_,i)=>i%3==1);console.log(n,o.leaf,o.bark,'h',Math.max(...y),'tri',o.b.i.length/3,o.l.i.length/3)}
await b.close();srv.close()})()
