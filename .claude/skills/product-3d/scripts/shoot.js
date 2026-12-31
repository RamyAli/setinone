// Test the viewer in a browser. Usage: node shoot.js models/<product> <out_dir>
// Saves desktop and phone screenshots, runs all four downloads, and reports errors.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),http=require('http'),{execSync}=require('child_process');
const dir=path.resolve(process.argv[2],'viewer'),out=path.resolve(process.argv[3]);fs.mkdirSync(out,{recursive:true});
const lib=path.join(out,'.lib');fs.mkdirSync(lib,{recursive:true}); // CDN copies from npm, for networks where the CDN is blocked
for(const [n,v,f] of [['@google/model-viewer','4.3.1','model-viewer.min.js'],['jszip','3.10.1','jszip.min.js']])if(!fs.existsSync(path.join(lib,f)))
 execSync(`curl -sf https://registry.npmjs.org/${n}/-/${n.split('/').pop()}-${v}.tgz | tar xz -C "${lib}" --strip-components=2 package/dist/${f}`);
(async()=>{let bad=0;const say=(...a)=>{bad++;console.log('PROBLEM',...a)};
const srv=http.createServer((q,r)=>{const f=path.join(dir,q.url==='/'?'index.html':decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,b)=>{if(e)say('missing file',q.url);r.writeHead(e?404:200,{'content-type':f.endsWith('.html')?'text/html':'application/octet-stream'});r.end(b)})}).listen(0);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),C=JSON.parse(fs.readFileSync(dir+'/product.json'));
const run=async(name,vp,fn)=>{const p=await b.newPage({viewport:vp,acceptDownloads:true});p.on('pageerror',e=>say(name,e.message));
 await p.route(/cdn\.jsdelivr\.net/,r=>r.fulfill({path:lib+'/model-viewer.min.js',contentType:'text/javascript'}));await p.route(/cdnjs\.cloudflare\.com/,r=>r.fulfill({path:lib+'/jszip.min.js',contentType:'text/javascript'}));await p.route(/fonts\./,r=>r.abort());await p.route(/favicon/,r=>r.abort());
 await p.goto(`http://localhost:${srv.address().port}/`,{waitUntil:'domcontentloaded'});const ready=()=>p.waitForFunction(()=>document.getElementById('msg').textContent==='',null,{timeout:45000});await ready();
 await p.click('#dims');await p.waitForTimeout(2500);const shot=n=>p.screenshot({path:`${out}/${name}-${n}.png`});
 if(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth))say(name,'page scrolls sideways');
 if(await p.evaluate(()=>document.getElementById('get').getBoundingClientRect().bottom>innerHeight))say(name,'controls do not fit on one screen');
 await fn(p,shot,ready);await p.close()};
await Promise.all([run('desktop',{width:1280,height:760},async(p,shot)=>{await shot('angle');for(const v of ['Front','Side','Top']){await p.click(`[data-v="${v}"]`);await p.waitForTimeout(2500);await shot(v.toLowerCase())}
 await p.click('#get');await p.waitForTimeout(300);await shot('download');
 for(const u of ['ios','android','arch','model']){await p.check('#use-'+u);const want=await p.textContent('#mb-'+u),[d]=await Promise.all([p.waitForEvent('download',{timeout:30000}),p.click('#go')]);const f=`${out}/${d.suggestedFilename()}`;await d.saveAs(f);console.log('download',d.suggestedFilename(),(fs.statSync(f).size/1e6).toFixed(1)+' MB, menu says',want)}
 await p.click('#shut');await p.evaluate(()=>document.querySelectorAll('img').forEach(i=>i.loading='eager'));await p.waitForTimeout(800);await p.locator('#review').screenshot({path:out+'/images.png'});
 // the outline as a square image file for each size, ready to upload as a product image
 for(const z of C.sizes){if(C.sizes.length>1){await p.click(`#size [data-v="${z.id}"]`);await p.waitForTimeout(300)}
  const svg=await p.evaluate(()=>document.getElementById('outline').innerHTML),vb=await p.getAttribute('#outline','viewBox'),n=await b.newPage({viewport:{width:1600,height:1600}});
  await n.setContent(`<body style="margin:0;background:#fff"><svg viewBox="${vb}" width="1600" height="1600" style="color:#13322b;font:500 20px Inter,sans-serif"><style>[vector-effect]{stroke-width:4.5px}text{fill:currentColor}.v{fill:#5f6b66;font-weight:400}</style>${svg}</svg>`);
  await n.screenshot({path:`${dir}/image-outline-${z.id}.png`});await n.close()}}),
run('phone',{width:390,height:844},async(p,shot,ready)=>{const z=C.sizes.at(-1).id;if(C.sizes.length>1){await p.click(`#size [data-v="${z}"]`);await p.waitForTimeout(300);await ready()}await p.waitForTimeout(1500);await shot('angle')})]);
await b.close();srv.close();console.log(bad?bad+' problems':'ALL OK');process.exit(bad?1:0)})().catch(e=>{console.log('PROBLEM',e.message);process.exit(1)});
