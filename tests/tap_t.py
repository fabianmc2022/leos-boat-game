import asyncio
from playwright.async_api import async_playwright
src=open('full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']);pg=await (await b.new_context(viewport={'width':390,'height':760},has_touch=True)).new_page();errs=[]
        pg.on('pageerror',lambda x:errs.append(str(x)))
        await ns['prep'](pg);await pg.goto(ns['BASE']+'#debug');await pg.evaluate("localStorage.clear()");await pg.reload();await pg.wait_for_function('BOOT.ready',timeout=180000)
        await pg.fill('#pName','Leo');await pg.click('#w1Form button[type=submit]');await pg.click('#gSeg button[data-g=b]');await pg.click('#w2Next');await pg.click('#w2Next');await pg.click('#mapC .on');await pg.click('#wSolo');await pg.click('#wzMap .hb[data-s="1"]');await pg.wait_for_timeout(2500)
        J=pg.evaluate;await J("__dbg.setTod('day',true)");E="__dbg.enterInside(__dbg.DOORS.find(d=>d.I.key==='home'&&d.slot===%d))"
        await J(E%1);await pg.wait_for_timeout(2500);x,z=await J("[__dbg.INTS[0].x,__dbg.INTS[0].z]")
        async def go(px,pz): await J(f"(()=>{{const W=__dbg.W;W.x={x}+{px};W.z={z}+{pz};}})()");await pg.wait_for_timeout(900)
        await pg.set_viewport_size({'width':1024,'height':700});await go(2.5,1.5);await pg.wait_for_timeout(1500)
        for n,p3 in {'tv':(7.55,1.35,3.3),'lamp':(4.5,2.75,-1.6),'bed':(-5.5,.8,-3.4)}.items():
            pt=await J(f"(()=>{{const v=new THREE.Vector3({x}+{p3[0]},{p3[1]},{z}+{p3[2]}).project(__dbg.camera);return [(v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight]}})()");await pg.mouse.click(*pt);await pg.wait_for_timeout(500);print(n,await J("[__dbg.HF.tv,__dbg.HF.lamps,document.querySelector('#esWord')&&document.querySelector('#esWord').textContent]"))
        print(errs)
        await b.close()
asyncio.run(main())
