import asyncio,math
from playwright.async_api import async_playwright
src=open('../full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']);pg=await (await b.new_context(viewport={'width':900,'height':520},has_touch=True)).new_page();errs=[]
        pg.on('pageerror',lambda x:errs.append(str(x)))
        await ns['prep'](pg);await pg.goto(ns['BASE']+'#debug');await pg.evaluate('localStorage.clear()');await pg.reload();await pg.wait_for_timeout(800)
        await pg.fill('#pName','Leo');await pg.click('#w1Form button[type=submit]');await pg.click('#gSeg button[data-g=b]');await pg.click('#w2Next');await pg.click('#w2Next');await pg.click('#wSolo');await pg.click('#wzMap .hb[data-s="1"]');await pg.wait_for_timeout(3000)
        J=pg.evaluate
        c=await J("(()=>{const C=__dbg.CSTORE;return C?[C.x,C.z,C.g.rotation.y,C.desk.x,C.desk.z]:null})()");print('store',c)
        x,z,ry,dx,dz=c;fx,fz=math.sin(ry),math.cos(ry)
        await J(f"window.__camv=[{x+fx*20+fz*8},9,{z+fz*20-fx*8},{x},1.5,{z}]");await pg.wait_for_timeout(1500);await pg.screenshot(path='cs_day.png')
        await J("document.querySelector('#todBtn').click()");await pg.wait_for_timeout(1500);await pg.screenshot(path='cs_night.png');await J("document.querySelector('#todBtn').click()")
        await J(f"window.__camv=[{x+fx*4},3.5,{z+fz*4},{x-fx*2},1.2,{z-fz*2}]");await pg.wait_for_timeout(1200);await pg.screenshot(path='cs_in.png')
        await J("window.__camv=null");await J(f"(()=>{{const W=__dbg.W;W.x={dx};W.z={dz};W.h={ry}+Math.PI*0;W.camYaw=W.h}})()");await pg.wait_for_timeout(1200)
        print('btn',await pg.is_visible('#carShopBtn'));await pg.click('#carShopBtn');await pg.wait_for_timeout(300)
        await pg.click('#crCars button[data-id=pickup]');await pg.click('#crCols button[data-c="1"]');await pg.screenshot(path='cs_pick.png')
        await pg.click('#crGet');await pg.wait_for_timeout(1500);print('car',await J("[__dbg.CAR.on,__dbg.CAR.id,__dbg.MYCAR]"));await pg.screenshot(path='cs_drive.png')
        await pg.click('#special');await pg.wait_for_timeout(800);print('radio on',await J("document.querySelector('#special').classList.contains('on')"))
        # lineup of all 5 car models
        await J("""(()=>{const ids=['family','taxi','convertible','pickup','jeep'];ids.forEach((id,i)=>{const m=__dbg.dispModels[id];m.visible=true;m.position.set(200+i*6,1,200);m.rotation.y=-0.6;});window.__camv=[212,5,212,212,1.2,200];})()""")
        await J("__dbg.vehTick=()=>0");await pg.wait_for_timeout(200)
        await J("""(()=>{const ids=['family','taxi','convertible','pickup','jeep'];window.__hold=setInterval(()=>ids.forEach((id,i)=>{const m=__dbg.dispModels[id];m.visible=true;}),10)})()""")
        await pg.wait_for_timeout(1500);await pg.screenshot(path='cs_lineup.png')
        print('errors',errs)
        await b.close()
asyncio.run(main())
