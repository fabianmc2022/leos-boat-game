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
        R=await J("(()=>{const R=__dbg.RINK;return [R.x,R.z,R.es,R.y]})()");print('rink',[round(v,1) for v in R])
        print('others',await J("[__dbg.CAMP&&[__dbg.CAMP.x|0,__dbg.CAMP.z|0],__dbg.CSTORE&&[__dbg.CSTORE.x|0,__dbg.CSTORE.z|0],__dbg.DTHRU&&[__dbg.DTHRU.x|0,__dbg.DTHRU.z|0],__dbg.HOTDOG&&[__dbg.HOTDOG.x|0,__dbg.HOTDOG.z|0]]"))
        await J("(()=>{const W=__dbg.W;W.x=0;W.z=-30;})()");await J("window.__camv=[0,230,1,0,0,0]");await pg.wait_for_timeout(2000);await pg.screenshot(path='rink_top.png')
        await J(f"window.__camv=[{R[0]}+{R[2]}*4,9,{R[1]}+{R[2]}*16,{R[0]},1,{R[1]}]");await pg.wait_for_timeout(1500);await pg.screenshot(path='rink_view.png')
        # skate: walk in through the gap
        await J("window.__camv=null");await J(f"(()=>{{const W=__dbg.W;W.x={R[0]};W.z={R[1]}+{R[2]}*7;W.h={0 if R[2]<0 else 3.14159};W.camYaw=W.h}})()");await pg.wait_for_timeout(800)
        await pg.keyboard.down('ArrowUp');await pg.wait_for_timeout(2500);await pg.keyboard.up('ArrowUp');await pg.wait_for_timeout(300)
        print('onIce',await J("[__dbg.W.onIce,__dbg.W.x.toFixed(1),__dbg.W.z.toFixed(1)]"));await pg.screenshot(path='rink_skate.png')
        RK=await J("(()=>{const I=__dbg.RKI;return [I.x,I.z]})()")
        await J(f"window.__camv=[{RK[0]*.45},12,{RK[1]*.45}+0,{RK[0]*.55},0,{RK[1]*.55}]");await pg.wait_for_timeout(1500);await pg.screenshot(path='rk_bridge.png')
        print(errs);await b.close()
asyncio.run(main())
