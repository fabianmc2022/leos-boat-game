import asyncio,math
from playwright.async_api import async_playwright
src=open('../full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']);pg=await (await b.new_context(viewport={'width':900,'height':520})).new_page();errs=[]
        pg.on('pageerror',lambda x:errs.append(str(x)))
        await ns['prep'](pg);await pg.goto(ns['BASE']+'#debug');await pg.evaluate("localStorage.clear()");await pg.reload();await pg.wait_for_function('BOOT.ready',timeout=180000)
        await pg.fill('#pName','Leo');await pg.click('#w1Form button[type=submit]');await pg.click('#gSeg button[data-g=b]');await pg.click('#w2Next');await pg.click('#w2Next');await pg.click('#wSolo');await pg.click('#wzMap .hb[data-s="1"]');await pg.wait_for_timeout(2500)
        J=pg.evaluate
        print('calm',await J("[__dbg.NPCS.filter(n=>n.on).length,__dbg.FIRE.on]"))
        await pg.click('#misBtn');await pg.wait_for_timeout(300);await pg.screenshot(path='ms_board.png')
        await pg.click('#misPanel button[data-s=r]');await pg.wait_for_timeout(1500);await pg.screenshot(path='ms_start.png')
        print('MS',await J("__dbg.MS&&[__dbg.MS.k,__dbg.MS.id]"),'npcs on',await J("__dbg.NPCS.filter(n=>n.on).map(n=>n.kind+':'+n.id)"))
        # drive police car to robber: teleport into car via carIn and move near
        await J("__dbg.carIn('police')");await pg.wait_for_timeout(600);print('ask visible',await pg.is_visible('#misAsk'))
        await J("(()=>{const n=__dbg.NPCS.find(q=>q.on);const C=__dbg.CAR;C.x=n.x+3;C.z=n.z;C.v=0})()");await pg.wait_for_timeout(800)
        print('catch btn',await pg.is_visible('#missBtn'));await pg.click('#missBtn');await pg.wait_for_timeout(400)
        await J("(()=>{const C=__dbg.CAR,d=__dbg.DROP?__dbg.DROP.police:null;})()")
        dp=await J("(()=>{const L=__dbg.misList();return L[0]?[L[0].x,L[0].z,L[0].t]:null})()");print('drop',dp)
        c0=await J("__dbg.COINS");await J(f"(()=>{{const C=__dbg.CAR;C.x={dp[0]};C.z={dp[1]};C.v=0}})()");await pg.wait_for_timeout(1500)
        print('coins',c0,'->',await J("__dbg.COINS"),'MS',await J("!!__dbg.MS"),'coinHud',await pg.text_content('#coinHud'));await pg.screenshot(path='ms_done.png')
        # fire mission
        await J("__dbg.misStart('f')");await pg.wait_for_timeout(800);print('fire on',await J("__dbg.FIRE.on"),await J("__dbg.FIRE.cycle"))
        await J("__dbg.FIRE.hp=1");c1=await J("__dbg.COINS")
        await J("(()=>{const F=__dbg.FIRE;window.__fo=F.cycle})()")
        print('errors',errs);await b.close()
asyncio.run(main())
