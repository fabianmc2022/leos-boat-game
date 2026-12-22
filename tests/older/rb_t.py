import asyncio,math
from playwright.async_api import async_playwright
src=open('../full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']);pg=await (await b.new_context(viewport={'width':1000,'height':600})).new_page();errs=[]
        pg.on('pageerror',lambda x:errs.append(str(x)))
        await ns['prep'](pg);await pg.goto(ns['BASE']+'#debug');await pg.evaluate("localStorage.clear()");await pg.reload();await pg.wait_for_function('BOOT.ready',timeout=180000)
        await pg.fill('#pName','Leo');await pg.click('#w1Form button[type=submit]');await pg.click('#gSeg button[data-g=b]');await pg.click('#w2Next');await pg.click('#w2Next');await pg.click('#wSolo');await pg.click('#wzMap .hb[data-s="1"]');await pg.wait_for_timeout(2500)
        J=pg.evaluate
        await J("window.__camv=[28,26,28,0,0,0]");await pg.wait_for_timeout(1800);await pg.screenshot(path='rb_1.png')
        await J("window.__camv=[0,70,1,0,0,0]");await pg.wait_for_timeout(1500);await pg.screenshot(path='rb_2.png')
        d=await J("(()=>{const D=__dbg.DTHRU;return D?[D.x,D.z,D.g.rotation.y,D.menu.x,D.menu.z,D.win.x,D.win.z]:null})()");print('dt',d)
        x,z,ry=d[0],d[1],d[2];fx,fz=math.sin(ry),math.cos(ry)
        await J(f"window.__camv=[{x+fx*20+fz*12},10,{z+fz*20-fx*12},{x},1.5,{z}]");await pg.wait_for_timeout(1500);await pg.screenshot(path='rb_dt.png')
        await J("document.querySelector('#todBtn').click()");await pg.wait_for_timeout(1500);await pg.screenshot(path='rb_dtn.png');await J("document.querySelector('#todBtn').click()")
        await J("window.__camv=null");await J("__dbg.carIn('family')");await pg.wait_for_timeout(400);await J("const a=document.querySelector('#misAskNo');a&&a.click()")
        await J(f"(()=>{{const C=__dbg.CAR;C.x={d[3]};C.z={d[4]};C.v=0}})()");await pg.wait_for_timeout(800);print('order btn',await pg.is_visible('#dtBtn'),await pg.text_content('#dtBtn'))
        await pg.click('#dtBtn');await pg.wait_for_timeout(300);await pg.click('#dtList button[data-id=burger]');await pg.click('#dtList button[data-id=shake]');await pg.screenshot(path='rb_menu.png');await pg.click('#dtGo')
        h0=await J("__dbg.S.hunger");await J(f"(()=>{{const C=__dbg.CAR;C.x={d[5]};C.z={d[6]};C.v=0}})()");await pg.wait_for_timeout(800);print('pickup btn',await pg.text_content('#dtBtn'));await pg.click('#dtBtn');await pg.wait_for_timeout(800)
        print('hunger',h0,'->',await J("__dbg.S.hunger"));await pg.screenshot(path='rb_win.png')
        # car around roundabout: drive into centre island
        await J("(()=>{const C=__dbg.CAR;C.x=0;C.z=30;C.h=0;C.v=0})()");await pg.keyboard.down('ArrowUp');await pg.wait_for_timeout(4000);await pg.keyboard.up('ArrowUp');await pg.wait_for_timeout(300)
        print('car r from centre',await J("Math.hypot(__dbg.CAR.x,__dbg.CAR.z).toFixed(1)"),'(>= ~10)')
        print('errors',errs);await b.close()
asyncio.run(main())
