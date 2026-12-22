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
        r=await J("(()=>{const R=__dbg.ROCKET,I=__dbg.RKI;return [R.pad.x,R.pad.z,R.pad.y,I.x,I.z]})()")
        import math;dx,dz=r[0]-r[3],r[1]-r[4];L=math.hypot(dx,dz);px,pz=-dz/L,dx/L;sx,sz=r[0]+px*12,r[1]+pz*12;h=math.atan2(px,pz)
        await J(f"(()=>{{const W=__dbg.W;W.x={sx};W.z={sz};W.h={h};W.camYaw={h};}})()");await pg.wait_for_timeout(600)
        await pg.keyboard.down('ArrowUp');await pg.wait_for_timeout(2200);await pg.keyboard.up('ArrowUp');await pg.wait_for_timeout(600)
        print('on pad',await J("[__dbg.W.x,__dbg.W.z,__dbg.W.y]"),r[:3])
        await pg.screenshot(path='padw.png');print(errs);await b.close()
asyncio.run(main())
