import asyncio
from playwright.async_api import async_playwright
src=open('../full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']);pg=await (await b.new_context(viewport={'width':900,'height':560})).new_page();errs=[]
        pg.on('pageerror',lambda x:errs.append(str(x)))
        await ns['prep'](pg);await pg.goto(ns['BASE']+'#debug');await pg.evaluate("localStorage.clear()");await pg.reload();await pg.wait_for_function('BOOT.ready',timeout=180000)
        await pg.fill('#pName','Leo');await pg.click('#w1Form button[type=submit]');await pg.click('#gSeg button[data-g=b]');await pg.click('#w2Next');await pg.click('#w2Next');await pg.click('#wSolo');await pg.click('#wzMap .hb[data-s="1"]');await pg.wait_for_timeout(2500)
        J=pg.evaluate
        await J("__dbg.setTod('day',true)")
        r=await J("(()=>{const R=__dbg.ROCKET;return [R.suit.x,R.suit.z,R.board.x,R.board.z]})()")
        await J(f"(()=>{{const W=__dbg.W;W.x={r[0]};W.z={r[1]};}})()");await pg.wait_for_timeout(1000);await pg.click('#rkBtn');await pg.wait_for_timeout(500)
        await J(f"(()=>{{const W=__dbg.W;W.x={r[2]};W.z={r[3]};}})()");await pg.wait_for_timeout(1000);print('btn',await pg.text_content('#rkBtn'));await pg.click('#rkBtn')
        shots=[("cruise",1.5),("cruise",5),("cruise",8),("approach",2),("approach",3.4),("land",2)]
        for i,(ph,tt) in enumerate(shots):
            await pg.wait_for_function(f"__dbg.ROCKET.ph==='{ph}'&&__dbg.ROCKET.t>{tt}",timeout=180000);await pg.screenshot(path=f'cu_{i}.png')
        await pg.wait_for_function("!__dbg.ROCKET.ph",timeout=120000);await pg.wait_for_timeout(1000)
        await J("(()=>{const W=__dbg.W,P=__dbg.MOONW.pad;W.x=P.x+6;W.z=P.z;})()");await pg.wait_for_timeout(1000);await pg.click('#rkBtn')
        shots=[("mlift",2),("cruise",3),("approach",2.5),("eland",3),("eland",7)]
        for i,(ph,tt) in enumerate(shots):
            await pg.wait_for_function(f"__dbg.ROCKET.ph==='{ph}'&&__dbg.ROCKET.t>{tt}",timeout=180000);await pg.screenshot(path=f'ch_{i}.png')
        await pg.wait_for_function("!__dbg.ROCKET.ph",timeout=120000);await pg.wait_for_timeout(4000)
        print('end',await J("[__dbg.ROCKET.where,__dbg.MOON.on,__dbg.ROCKET.g.visible,__dbg.SPC.g.visible]"))
        print(errs);await b.close()
asyncio.run(main())
