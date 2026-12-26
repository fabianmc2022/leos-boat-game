import asyncio
from playwright.async_api import async_playwright
src=open('full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']);pg=await (await b.new_context(viewport={'width':700,'height':440},has_touch=True)).new_page();errs=[]
        pg.on('pageerror',lambda x:errs.append(str(x)))
        await ns['prep'](pg);await pg.goto(ns['BASE']+'#debug');await pg.evaluate("localStorage.clear()");await pg.reload();await pg.wait_for_function('BOOT.ready',timeout=180000)
        await pg.fill('#pName','Leo');await pg.click('#w1Form button[type=submit]');await pg.click('#gSeg button[data-g=b]');await pg.click('#w2Next');await pg.click('#w2Next');await pg.click('#mapC .on');await pg.click('#wSolo');await pg.click('#wzMap .hb[data-s="1"]');await pg.wait_for_timeout(2500)
        J=pg.evaluate
        await J("(()=>{const R=__dbg.ROCKET;__dbg.W.x=R.suit.x;__dbg.W.z=R.suit.z;})()");await pg.wait_for_timeout(1500)
        mem="(()=>{const m=__dbg.renderer.info.memory;return [m.geometries,m.textures,Math.round((performance.memory||{}).usedJSHeapSize/1e6)]})()"
        print('before',await J(mem))
        for i in range(12):
            r=await J("(()=>{const t=performance.now();document.querySelector('#rkBtn').click();return Math.round(performance.now()-t)})()")
            await pg.wait_for_timeout(700);print(i,'click ms',r,await J(mem))
        a=await J("[__dbg.W.x,__dbg.W.z]");await pg.keyboard.down('ArrowUp');await pg.wait_for_timeout(2000);await pg.keyboard.up('ArrowUp');print('moved',a,await J("[__dbg.W.x,__dbg.W.z]"))
        print(errs);await b.close()
asyncio.run(main())
