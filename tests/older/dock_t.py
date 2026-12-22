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
        D=await J("(()=>{const d=__dbg.RKI.dock;return [d.cx,d.cz,__dbg.RKI.x,__dbg.RKI.z]})()");print('dock',[round(v,1) for v in D])
        await J(f"(()=>{{const W=__dbg.W;W.x={D[0]};W.z={D[1]};}})()");await pg.wait_for_timeout(1500)
        btns=await J("[...document.querySelectorAll('.rb.go:not(.hide)')].map(b=>b.textContent.trim())");print('buttons',btns)
        cx=D[2]+(D[0]-D[2])*1.9+10;cz=D[3]+(D[1]-D[3])*1.9+10;await J(f"window.__camv=[{cx},22,{cz},{D[2]},1,{D[3]}]");await pg.wait_for_timeout(1500);await pg.screenshot(path='rk_dock.png')
        print(errs);await b.close()
asyncio.run(main())
