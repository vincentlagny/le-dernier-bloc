"""Run against the built site served on localhost:8080 with Playwright."""
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME'))
 p=b.new_page(viewport=dict(width=390,height=844),has_touch=True)
 errors=[]
 p.on('pageerror',lambda e: errors.append(str(e)))
 p.goto("http://127.0.0.1:8080/")
 ev=p.evaluate
 ev("navigator.serviceWorker.ready")
 p.wait_for_function('navigator.serviceWorker.controller')
 p.context.set_offline(True)
 p.reload()
 assert ev("document.querySelector('img[alt^=Pierre]').naturalWidth")==1024
 p.context.set_offline(False)
 p.emulate_media(reduced_motion='reduce')
 p.tap('#auto')
 p.wait_for_function('done.length===8 && !mode')
 p.tap('#focus')
 assert ev('done.join()')=='25,33,24,32,34,21,23,22'
 assert ev('inspect(20,ids.filter(i=>!done.includes(i)),0).first.map(p=>[p.j,p.x,p.y])')==[[19,1652,331]]
 p.tap('#try')
 assert ev('probe===2')
 p.tap('#lift')
 assert ev('limit===5')
 p.tap('#lift')
 p.wait_for_function('done.length===9')
 p.tap('#b10 polygon')
 assert ev('selected===10 && !inspect(10,ids.filter(i=>!done.includes(i)),0).solution')
 assert ev('Array.from({length:31},(_,i)=>blockers(i-15)[10].includes(19)).every(Boolean)')
 p.tap('#fit')
 assert ev('zoom===1')
 c=p.context.new_cdp_session(p)
 p.locator('#wall').scroll_into_view_if_needed()
 y=p.locator('#wall').bounding_box()['y']+100
 for t,d in [('touchStart',30),('touchMove',65),('touchEnd',0)]:
  c.send('Input.dispatchTouchEvent',dict(type=t,touchPoints=[dict(x=190+j*d,y=y,id=j+1) for j in [-1,1]] if d else []))
 p.wait_for_timeout(200)
 print(ev('[zoom,fingers.size]'))
 assert ev('zoom>1.5')
 for w in [320,390,768,1280]:
  p.set_viewport_size(dict(width=w,height=880))
  assert ev('document.documentElement.scrollWidth<=innerWidth')
 p.set_input_files('#file','exemple.json')
 p.wait_for_function('D===data[importIndex]')
 assert ev("D.order.join()===data[0].order.join()")
 counts=ev("""()=>data.map((d,index)=>{
  $('sel').selectedIndex=index;init();
  return [0,1,2,3,4,5,15].map(n=>{
   limit=n;const remaining=ids.slice(),moves=[];
   while(remaining.length){
    choices(remaining);if(!nextId)break;
    moves.push([nextId,available[nextId]]);remaining.splice(remaining.indexOf(nextId),1)
   }
   for(const [i,a] of moves.reverse()){
    if(blockers(a)[i].some(j=>remaining.includes(j)))throw Error('reverse');
    remaining.push(i)
   }
   return moves.length
  })
 })""")
 print(counts)
 assert counts[5:-1]==[[n]*7 for n in (11,11,10,11,12,13,13,8,11,12)]
 assert counts[:5]+counts[-1:]==[[11]*7,[8,8,9,9,12,35,35],[4]*7,[40]*7,[4,4,4,5,12,12,12],[11]*7]
 ev("""()=>{const animate=Element.prototype.animate;Element.prototype.animate=function(f,o){return animate.call(this,f,{...o,duration:1})}}""")
 p.select_option('#sel',index=1)
 p.click('[data-limit="5"]')
 p.click('#auto')
 p.wait_for_function('done.length===35')
 assert ev('historyAngles.filter(Boolean)')==[2,4,-5,-5]
 p.click('#back')
 p.wait_for_function('!done.length')
 assert not errors,errors
 print('OK')
