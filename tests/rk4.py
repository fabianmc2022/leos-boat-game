import asyncio,sys
from playwright.async_api import async_playwright
src=open('full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
M=sys.argv[1]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']);pg=await (await b.new_context(viewport={'width':900,'height':560})).new_page();errs=[]
        pg.on('pageerror',lambda x:errs.append(str(x)))
        await ns['prep'](pg);await pg.goto(ns['BASE']+'#debug');await pg.evaluate("localStorage.clear()");await pg.reload();await pg.wait_for_function('BOOT.ready',timeout=180000)
        await pg.fill('#pName','Leo');await pg.click('#w1Form button[type=submit]');await pg.click('#gSeg button[data-g=b]');await pg.click('#w2Next');await pg.click('#w2Next');await pg.click('#mapC .on');await pg.click('#wSolo');await pg.click('#wzMap .hb[data-s="1"]');await pg.wait_for_timeout(2500)
        J=pg.evaluate
        await J("__dbg.setTod('day',true);__dbg.setSeason('summer',true)")
        r=await J("(()=>{const R=__dbg.ROCKET;return [R.suit.x,R.suit.z,R.board.x,R.board.z,R.pad.x,R.pad.z]})()")
        await J(f"(()=>{{const W=__dbg.W;W.x={r[0]};W.z={r[1]};}})()");await pg.wait_for_timeout(1000);await pg.click('#rkBtn');await pg.wait_for_timeout(500)
        await J(f"(()=>{{const W=__dbg.W;W.x={r[2]};W.z={r[3]};}})()");await pg.wait_for_timeout(1000);await pg.click('#rkBtn');await pg.wait_for_timeout(500)
        await pg.screenshot(path=f'm_{M}_pick.png');await pg.click(f'#rkList button[data-m={M}]');await pg.wait_for_timeout(1500)
        pre=f'm_{M}'
        seq=[("count",7.5),("lift",2),("lift",5),("lift",8.5),("eorbit",2),("eorbit",5),("eorbit",9),("cruise",5),("morbit",3),("morbit",6.5),("deorbit",2.2),("land",3)]
        for i,(ph,tt) in enumerate(seq):
            await pg.wait_for_function(f"__dbg.ROCKET.ph==='{ph}'&&__dbg.ROCKET.t>{tt}",timeout=180000);await pg.screenshot(path=f'{pre}_{i:02d}.png')
        await pg.wait_for_function("!__dbg.ROCKET.ph",timeout=120000);await pg.wait_for_timeout(1000)
        await J("(()=>{const W=__dbg.W,P=__dbg.MOONW.pad;W.x=P.x+6;W.z=P.z;})()");await pg.wait_for_timeout(1000);await pg.click('#rkBtn')
        last='glide' if M=='shuttle' else 'eland'
        seq=[("cruise",4),("eorbit",3),(last,3),(last,9 if M=='shuttle' else 6),(last,13 if M=='shuttle' else 9)]
        for i,(ph,tt) in enumerate(seq):
            await pg.wait_for_function(f"__dbg.ROCKET.ph==='{ph}'&&__dbg.ROCKET.t>{tt}",timeout=180000);await pg.screenshot(path=f'{pre}_h{i}.png')
        await pg.wait_for_function("!__dbg.ROCKET.ph",timeout=120000);await pg.wait_for_timeout(4500)
        print(M,'end',await J("[__dbg.ROCKET.where,__dbg.ROCKET.g.visible,__dbg.ROCKET.mid,__dbg.W.x.toFixed(0),__dbg.W.z.toFixed(0)]"))
        await J(f"window.__camv=[{r[4]}+30,16,{r[5]}+26,{r[4]},14,{r[5]}]");await pg.wait_for_timeout(1000);await pg.screenshot(path=f'{pre}_back.png')
        print(errs);await b.close()
asyncio.run(main())
