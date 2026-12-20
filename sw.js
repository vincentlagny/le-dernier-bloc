const cacheName='dernier-bloc-v0.4b-lang-3';
const assets=['./fer.html','./demarche.html','./languages.js','./moulage.html','./moulage.js','./','./index.html','./manifest.webmanifest','./manifest.en-GB.webmanifest','./manifest.es-PE.webmanifest','./icon-192.png','./icon-512.png','./plan-1865.jpg','./plan-2008.jpg','./lipa-19bc.jpg',...Array.from({length:10},(_,i)=>'./profils/figure-'+(14+i)+'.jpg')];
self.addEventListener('install',event=>event.waitUntil(caches.open(cacheName).then(cache=>cache.addAll(assets.map(path=>new Request(path,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',event=>event.waitUntil((async()=>{
 for(const key of await caches.keys())if(key.startsWith('dernier-bloc-')&&key!==cacheName)await caches.delete(key);
 await self.clients.claim();
})()));
self.addEventListener('fetch',event=>{
 const url=new URL(event.request.url);
 if(event.request.method!=='GET'||!assets.some(path=>new URL(path,self.registration.scope).href===url.origin+url.pathname))return;
 event.respondWith((async()=>{
  const cache=await caches.open(cacheName);
  try{
   const response=await fetch(event.request,{cache:'no-cache'});
   if(!response.ok)return await cache.match(url.origin+url.pathname)||response;
   await cache.put(url.origin+url.pathname,response.clone());
   return response
  }catch{return cache.match(url.origin+url.pathname)}
 })())
});

