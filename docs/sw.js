const CACHE = 'rumbo-offline-v1.2';
const ROOT = new URL('./', self.location.href);
const SHELL = new URL('index.html', ROOT).href;
const OPTIONAL = ['manifest.webmanifest','icon-192.png','icon-512.png'].map(x=>new URL(x,ROOT).href);
async function validShell(response) {
  return !!response && response.ok && (await response.clone().text()).includes('id="offline-status"');
}
async function installShell() {
  const cache=await caches.open(CACHE);
  const response=await fetch(SHELL,{cache:'reload'});
  if(!await validShell(response)) throw new Error('Rumbo 1.2 app shell not yet available');
  await cache.put(SHELL,response);
  await Promise.allSettled(OPTIONAL.map(async url=>{
    const r=await fetch(url,{cache:'reload'});
    if(r.ok)await cache.put(url,r);
  }));
}
self.addEventListener('install',event=>{
  event.waitUntil(installShell().then(()=>self.skipWaiting()));
});
self.addEventListener('activate',event=>{
  event.waitUntil((async()=>{
    await self.clients.claim();
    // Do not remove the last usable cache unless the new shell exists.
    const cache=await caches.open(CACHE);
    if(await validShell(await cache.match(SHELL))) {
      await Promise.allSettled((await caches.keys()).filter(k=>k.startsWith('rumbo-offline-')&&k!==CACHE).map(k=>caches.delete(k)));
    }
  })());
});
self.addEventListener('message',event=>{
  if(event.data?.type!=='RUMBO_OFFLINE_STATUS'||!event.ports[0])return;
  event.waitUntil((async()=>{
    let ready=false;
    try{ready=await validShell(await (await caches.open(CACHE)).match(SHELL));}catch(e){}
    event.ports[0].postMessage({ready,version:'1.2'});
  })());
});
async function navigation(request) {
  const cache=await caches.open(CACHE);
  const controller=new AbortController();
  const timer=setTimeout(()=>controller.abort(),3500);
  try{
    const response=await fetch(request,{signal:controller.signal,cache:'no-cache'});
    if(await validShell(response)){
      try{await cache.put(SHELL,response.clone());}catch(e){}
      return response;
    }
  }catch(e){}finally{clearTimeout(timer);}
  const hit=await cache.match(SHELL);
  if(hit)return hit;
  return new Response('Rumbo ist noch nicht offline gespeichert. Bitte einmal mit Internetverbindung starten.',{status:503,headers:{'Content-Type':'text/plain; charset=utf-8'}});
}
self.addEventListener('fetch',event=>{
  const request=event.request,url=new URL(request.url);
  if(request.method!=='GET'||url.origin!==ROOT.origin)return;
  // Match by path, not full URL: Home Screen launch URLs may contain queries.
  if(request.mode==='navigate'&&(url.pathname===ROOT.pathname||url.pathname===new URL(SHELL).pathname||url.pathname+'/'===ROOT.pathname)){
    event.respondWith(navigation(request));return;
  }
  if(OPTIONAL.includes(url.href)){
    event.respondWith((async()=>{
      const cache=await caches.open(CACHE),hit=await cache.match(request);
      if(hit)return hit;
      const response=await fetch(request);
      if(response.ok){try{await cache.put(request,response.clone());}catch(e){}}
      return response;
    })());
  }
});
