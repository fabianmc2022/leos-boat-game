import asyncio,math
from playwright.async_api import async_playwright
src=open('../full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']);pg=await (await b.new_context(viewport={'width':900,'height':560})).new_page();errs=[]
        pg.on('pageerror',lambda x:errs.append(str(x)))
        await ns['prep'](pg);await pg.goto(ns['BASE']+'#debug');await pg.evaluate("localStorage.clear()");await pg.reload();await pg.wait_for_function('BOOT.ready',timeout=180000)
        await pg.fill('#pName','Leo');await pg.click('#w1Form button[type=submit]');await pg.click('#gSeg button[data-g=b]');await pg.click('#w2Next');await pg.click('#w2Next');await pg.click('#wSolo');await pg.click('#wzMap .hb[data-s="1"]');await pg.wait_for_timeout(2500)
        J=pg.evaluate
        await J("(()=>{const R=__dbg.ROCKET;R.where='moon';__dbg.MOON.on=true;document.body.classList.add('moon');const W=__dbg.W,P=__dbg.MOONW.pad;W.x=P.x+8;W.z=P.z;W.y=3;})()")
        B=await J("[__dbg.MOON.base.x,__dbg.MOON.base.z,__dbg.MOONW.pad.x,__dbg.MOONW.pad.z]")
        bx,bz,px,pz=B;dx,dz=px-bx,pz-bz;L=math.hypot(dx,dz);ux,uz=dx/L,dz/L
        h=math.atan2(ux,uz)  # face the base: forward=(-sin h,-cos h)
        await J(f"(()=>{{const W=__dbg.W;W.x={bx+ux*14};W.z={bz+uz*14};W.h={h};W.camYaw={h};}})()");await pg.wait_for_timeout(1500);await pg.screenshot(path='base_out.png')
        await pg.keyboard.down("ArrowUp");await pg.wait_for_timeout(6000);await pg.keyboard.up('ArrowUp');await pg.wait_for_timeout(800)
        print('dist to centre',await J(f"Math.hypot(__dbg.W.x-({bx}),__dbg.W.z-({bz})).toFixed(2)"),'inBase',await J("!!__dbg.MOON.inBase"))
        await pg.screenshot(path='base_in.png');await J(f"(()=>{{const W=__dbg.W;W.h+=1.6;W.camYaw=W.h;}})()");await pg.wait_for_timeout(900);await pg.screenshot(path='base_in2.png')
        await J(f"(()=>{{const W=__dbg.W;W.h={h+math.pi};W.camYaw=W.h;}})()");await pg.keyboard.down('ArrowUp');await pg.wait_for_timeout(5000);await pg.keyboard.up('ArrowUp');await pg.wait_for_timeout(500)
        print('after walking out',await J(f"Math.hypot(__dbg.W.x-({bx}),__dbg.W.z-({bz})).toFixed(2)"),await J("!!__dbg.MOON.inBase"))
        await pg.screenshot(path='base_exit.png');print(errs);await b.close()
asyncio.run(main())
