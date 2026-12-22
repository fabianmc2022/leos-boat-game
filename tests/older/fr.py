import asyncio,math
from playwright.async_api import async_playwright
src=open('../full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
exec(open('../pet.py').read().split('async def main')[0].split("ns={};exec(src,ns)")[1])
TAP="""(()=>{const d=__dbg,p=[...d.NET.peers.values()][0];if(!p||!p.wk)return null;const v=p.wk.position.clone();v.y+=1.0;v.project(d.camera);return[(v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight];})()"""
async def tap(pg):
    await pg.wait_for_function('!__dbg.W.act&&__dbg.actFree()',timeout=60000);await pg.wait_for_timeout(1500)
    xy=await pg.evaluate(TAP);
    if not xy: return print('no peer');
    await pg.mouse.move(xy[0],xy[1]);await pg.mouse.down();await pg.mouse.up();await pg.wait_for_timeout(300)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']+['--disable-renderer-backgrounding','--disable-background-timer-throttling','--disable-backgrounding-occluded-windows']);ctx=await b.new_context(viewport={'width':700,'height':440})
        errs=[]
        a=await ctx.new_page();await ns['prep'](a);a.on('pageerror',lambda x:errs.append('A '+str(x)));await a.goto(ns['BASE']);await a.evaluate('localStorage.clear()')
        await start(a,'Leo',0,1)
        c=await ctx.new_page();await ns['prep'](c);c.on('pageerror',lambda x:errs.append('B '+str(x)));await start(c,'Dad',6,0)
        print('camp',await a.evaluate("(()=>{const C=__dbg.CAMP,A=112.5*Math.PI/180,dx=Math.cos(A),dz=Math.sin(A),ox=C.x-__dbg.PG?.x||0;return [C.x.toFixed(1),C.z.toFixed(1)]})()"))
        # place both near campfire, facing each other
        await a.evaluate("(()=>{const C=__dbg.CAMP,W=__dbg.W;W.x=C.x+5;W.z=C.z+4;W.y=C.y;W.h=Math.PI/2;W.camYaw=W.h})()")
        await c.evaluate("(()=>{const C=__dbg.CAMP,W=__dbg.W;W.x=C.x+2.5;W.z=C.z+4;W.y=C.y;W.h=-Math.PI/2;W.camYaw=W.h})()")
        await a.wait_for_timeout(7000)
        print('dbg',await a.evaluate("(()=>{const d=__dbg,p=[...d.NET.peers.values()][0];return [d.actFree(),d.S.mode,d.W.on,!!p,p&&p.walk,p&&!!p.wk,p&&p.wk&&p.wk.visible,p&&p.root.visible,p&&[p.wx,p.wz],[d.W.x,d.W.z]]})()"),await a.evaluate(TAP));print('Bself',await c.evaluate('[__dbg.W.x,__dbg.W.z,__dbg.W.on,__dbg.S.mode]'),'A sees target',await a.evaluate('(()=>{const p=[...__dbg.NET.peers.values()][0];return [p.twx,p.twz,p.wx,p.wz,__dbg.S.t]})()'));await a.wait_for_timeout(3000);print('A sees target later',await a.evaluate('(()=>{const p=[...__dbg.NET.peers.values()][0];return [p.twx,p.twz,p.wx,p.wz,__dbg.S.t]})()'));xy=await a.evaluate(TAP);print('elem',await a.evaluate(f"(()=>{{const e=document.elementFromPoint({xy[0]},{xy[1]});return e.tagName+'#'+e.id}})()"))
        0 and print('direct',await a.evaluate(f"(()=>{{const d=__dbg;const V=new THREE.Vector2({xy[0]}/innerWidth*2-1,-{xy[1]}/innerHeight*2+1);d.RC.setFromCamera(V,d.camera);return d.friendTap()}})()"));await tap(a);print('bubble',await a.is_visible('#frBubble'),await a.text_content('#frBubble'))
        await a.click('#frBubble button[data-k=hi5]');await a.wait_for_timeout(2200);await a.screenshot(path='f_hi5.png')
        print('A act',await a.evaluate("__dbg.W.act&&__dbg.W.act.k"),'B act',await c.evaluate("__dbg.W.act&&__dbg.W.act.k"))
        await a.wait_for_timeout(1800)
        await tap(a);await a.click('#frBubble button[data-k=hug]');await a.wait_for_timeout(3000);await a.screenshot(path='f_hug.png');await c.screenshot(path='f_hugB.png');await a.wait_for_timeout(1800)
        await tap(a);await a.click('#frBubble button[data-k=dance]');await a.wait_for_timeout(4000);await a.screenshot(path='f_dance.png');await a.wait_for_timeout(5000)
        await tap(a);await a.click('#frBubble button[data-k=piggy]');await a.wait_for_timeout(800)
        print('B ask',await c.is_visible('#askCard'),await c.text_content('#askTx'));await c.screenshot(path='f_ask.png')
        await c.click('#askYes');await a.wait_for_timeout(1200)
        print('A pig',await a.evaluate("!!__dbg.W.pig"),'B act',await c.evaluate("__dbg.W.act&&__dbg.W.act.k"),'pigBtn A',await a.is_visible('#pigBtn'),'B',await c.is_visible('#pigBtn'))
        await c.keyboard.down('ArrowUp');await c.wait_for_timeout(1500);await c.keyboard.up('ArrowUp');await a.wait_for_timeout(800);await c.evaluate('__dbg.W.camYaw+=1.3');await c.wait_for_timeout(2500)
        print('follow dist',await a.evaluate("(()=>{const p=[...__dbg.NET.peers.values()][0];return Math.hypot(__dbg.W.x-p.wx,__dbg.W.z-p.wz).toFixed(2)})()"))
        await a.screenshot(path='f_pigA.png');await c.screenshot(path='f_pigB.png')
        await a.click('#pigBtn');await a.wait_for_timeout(800);print('after down A pig',await a.evaluate("!!__dbg.W.pig"),'B act',await c.evaluate("__dbg.W.act&&__dbg.W.act.k"))
        # chat
        print('chatBtn',await a.is_visible('#talkBtn'));await a.click('#talkBtn');await a.wait_for_timeout(300);await a.screenshot(path='f_chatp.png')
        await a.click('#chatPanel button[data-i="6"]');await a.wait_for_timeout(700);await c.screenshot(path='f_chatB.png')
        print('B bubbles',await c.evaluate("[...__dbg.BUBS.entries()].map(([k,B])=>k+':'+B.el.textContent+':'+B.el.classList.contains('hide'))"))
        # campfire together
        await a.evaluate("(()=>{const q=__dbg.CAMP.seats[0],W=__dbg.W;W.x=q.x;W.z=q.z})()");await c.evaluate("(()=>{const q=__dbg.CAMP.seats[3],W=__dbg.W;W.x=q.x;W.z=q.z})()");await a.wait_for_timeout(600)
        await a.click('#campBtn');await c.click('#campBtn');await a.wait_for_timeout(400);await a.click('#roastBtn');await c.click('#roastBtn');await a.wait_for_timeout(4500)
        await a.evaluate("__dbg.S.night=false");await a.screenshot(path='f_campA.png');await c.screenshot(path='f_campB.png')
        print('B sees A kit',await c.evaluate("(()=>{const p=[...__dbg.NET.peers.values()][0];return !!(p.ck&&p.ck.stick.visible)})()"))
        await a.click('#roastBtn');await a.wait_for_timeout(300);await a.click('#roastBtn');await a.wait_for_timeout(1200);await c.screenshot(path='f_campB2.png')
        # townie hi5 (A solo-style)
        await a.keyboard.down('ArrowDown');await a.wait_for_timeout(700);await a.keyboard.up('ArrowDown')
        await a.evaluate("(()=>{const q=__dbg.TOWN[0],W=__dbg.W;W.x=q.m.position.x+1.5;W.z=q.m.position.z+1.5;W.y=q.m.position.y})()");await a.wait_for_timeout(300)
        await a.evaluate("__dbg.actStart('hi5',{tw:0})");await a.wait_for_timeout(600);await a.screenshot(path='f_town.png');print('town act',await a.evaluate("!!__dbg.TOWN[0].act"))
        await a.wait_for_timeout(1500);print('errors',errs)
        await b.close()
asyncio.run(main())
