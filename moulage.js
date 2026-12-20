// Fixed-width bit sets, one bit per block, bottom row first.
const N=24, full=(1<<N)-1;
const slopes=Array.from({length:31},(_,i)=>Math.tan((i%2?1:-1)*Math.ceil(i/2)*Math.PI/180));

function cast(random=Math.random){
 const jitter=n=>Math.floor(random()*(2*n+1))-n;
 const blocks=[],forms=[];
 let bed=[[0,400],[840,400]];
 for(let row=0;row<4;row++){
  const y=300-row*100;
  const top=[[0,y]], feet=[bed[0]], sides=[null];
  // Plan the formwork before casting so no hardened face is changed.
  for(let col=1;col<6;col++){
   const x=140*col+(row%2?22:-22)+jitter(10);
   const foot=[x,400-row*100+(row?jitter(10):0)];
   const head=[x+jitter(5),y+(row===3?0:jitter(10))];
   feet.push(foot);top.push(head);
   const bend=random()<.06?(random()<.5?-1:1)*(2+Math.floor(random()*4)):0;
   sides.push(bend?[(x+head[0])/2+bend,(head[1]+foot[1])/2]:null);
  }
  top.push([840,y]);feet.push(bed[6]||bed[1]);
  forms.push({top,feet,sides,bed});
  bed=top;
 }
 // Pour left to right, bottom to top. Each new face follows the
 // adjacent hardened edges in reverse vertex order.
 for(let row=0;row<4;row++){
  const {top,feet,sides,bed}=forms[row];
  for(let col=0;col<6;col++){
   const p=[top[col]];
   if(row<3)for(const v of forms[row+1].feet)
    if(v[0]>top[col][0]&&v[0]<top[col+1][0])p.push(v);
   p.push(top[col+1]);
   if(sides[col+1])p.push(sides[col+1]);
   p.push(feet[col+1]);
   for(let j=bed.length-2;j>0;j--)
    if(bed[j][0]>feet[col][0]&&bed[j][0]<feet[col+1][0])p.push(bed[j]);
   p.push(feet[col]);
   if(sides[col])p.push(sides[col]);
   blocks.push(p);
  }
 }
 return blocks;
}

// Same swept-ray test and tolerances as Levage. Project once per
// direction, skip disjoint bounds, memoize only the rows actually tried.
function projection(blocks,k){
 return blocks.map(p=>{
  let l=Infinity,r=-Infinity,t=Infinity,b=-Infinity;
  const edges=[];
  for(let j=0;j<p.length;j++){
   const a=p[j],z=p[(j+1)%p.length],y=a[1],x=a[0]+k*y,u=z[0]+k*z[1];
   l=Math.min(l,x);r=Math.max(r,x);t=Math.min(t,y);b=Math.max(b,y);
   if(Math.abs(x-u)>1e-10)edges.push(Math.min(x,u),Math.max(x,u),x,y,(z[1]-y)/(u-x));
  }
  return {l,r,t,b,edges,mask:-1};
 });
}
function above(a,b){
 if(a.b<=b.t||a.l>=b.r||a.r<=b.l)return false;
 if(a.t>=b.b&&Math.min(a.r,b.r)-Math.max(a.l,b.l)>1e-7)return true;
 const e=a.edges,f=b.edges;
 for(let i=0;i<e.length;i+=5)for(let j=0;j<f.length;j+=5){
  const u=Math.max(e[i],f[j]),v=Math.min(e[i+1],f[j+1]);
  if(v-u<=1e-7)continue;
  const x=e[i+2],X=f[j+2],y=e[i+3],Y=f[j+3],m=e[i+4],M=f[j+4];
  if(Math.max(y+m*(u-x)-Y-M*(u-X),y+m*(v-x)-Y-M*(v-X))>1e-6)return true;
 }
 return false;
}
function solve(blocks,limit){
 const views=[],moves=[];
 let left=full;
 function obstacles(i,d){
  const view=views[d]??=projection(blocks,slopes[d]),a=view[i];
  if(a.mask===-1){
   a.mask=0;
   for(let j=0;j<N;j++)if(i!==j&&above(a,view[j]))a.mask|=1<<j;
  }
  return a.mask;
 }
 search:while(left){
  for(let d=0;d<=2*limit;d++){
   for(let bits=left;bits;bits&=bits-1){
    const i=31-Math.clz32(bits&-bits);
    if(!(obstacles(i,d)&left)){
     moves.push([i,d]);left^=1<<i;
     continue search;
    }
   }
  }
  break;
 }
 let fixed=left;
 for(let j=moves.length-1;j>=0;j--){
  const [i,d]=moves[j];
  if((fixed&(1<<i))||(obstacles(i,d)&fixed))throw Error('Repose impossible');
  fixed|=1<<i;
 }
 if(fixed!==full)throw Error('Repose incomplète');
 return {blocks,left,moves};
}

if(typeof self!=='undefined'){
 let limit,stats,last,blocked,success,start,elapsed,running,timer;
 function snapshot(state){
  const ms=elapsed+(running?performance.now()-start:0);
  self.postMessage({state,stats,ms,...(running?{}:{last,blocked,success})});
 }
 function run(){
  start=performance.now();running=true;
  let previous=start;
  function batch(){
    last=solve(cast(),limit);
    last.number=++stats.walls;
    if(last.left){stats.blocked++;blocked=last}else success=last;
    for(const [,d] of last.moves)stats.counts[Math.ceil(d/2)]++;
    stats.remaining+=N-last.moves.length;

  }
  // Yield frequently for pause and stop, send only counters four times per second.
  function tick(){
   if(!running)return;
   const until=performance.now()+32;
   do{batch()}while(performance.now()<until);
   if(performance.now()-previous>=250){previous=performance.now();snapshot('running')}
   timer=setTimeout(tick,0);
  }
  tick();
 }
 self.onmessage=({data})=>{
  if(data.command==='start'){
   limit=data.limit;elapsed=0;
   stats={walls:0,blocked:0,remaining:0,counts:Array(limit+1).fill(0)};
   last=blocked=success=null;run();
  }else if(data.command==='resume')run();
  else{
   if(running)elapsed+=performance.now()-start;
   clearTimeout(timer);running=false;snapshot(data.command);
  }
 };
}
