const fs=require('node:fs'),assert=require('node:assert/strict');
const html=fs.readFileSync('index.html','utf8');
const {cast,solve}=new Function(fs.readFileSync('moulage.js','utf8')+';return {cast,solve}')();
const obstacles=new Function(html.slice(html.indexOf('function obstacles('),html.indexOf('function plan(')).replace('if(!angle)return D.b;', '')+';return obstacles')();
let seed=20261220;
const rnd=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
let counts=[0,0,0,0],blocked=0,remaining=0;
for(let n=0;n<10000;n++){
 const p=cast(rnd),ids=p.map((_,i)=>i);
 const r=solve(p,3);
 blocked+=!!r.left;remaining+=24-r.moves.length;
 for(const [,d] of r.moves)counts[Math.ceil(d/2)]++;
 if(n>=100)continue;
 let area=0;
 for(const q of p)q.forEach(([x,y],j)=>{
  const [u,v]=q[(j+1)%q.length];area+=x*v-y*u;
 });
 assert.equal(area,2*840*400);
 const rays=[0,...Array.from({length:15},(_,i)=>[i+1,-1-i]).flat()];
 const masks=rays.map(a=>obstacles(a,{p},ids));
 for(const limit of [0,1,2,3,5,15]){
  const left=new Set(ids),expected=[];
  search:while(left.size){
   for(let d=0;d<=2*limit;d++)for(const i of left)
    if(!masks[d][i].some(j=>left.has(j))){expected.push([i,d]);left.delete(i);continue search}
   break;
  }
  assert.deepEqual(solve(p,limit).moves,expected);
 }
}
console.log({counts,blocked,remaining});
assert.equal(counts.reduce((a,b)=>a+b)+remaining,240000);
