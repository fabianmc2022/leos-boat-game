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
        await go(6.0,-4.4);await pg.screenshot(path='E9.png');print(await J("[...document.querySelectorAll('#acts button,#talkBtn')].filter(b=>b.offsetParent).map(b=>[b.id,...['left','top','right','bottom'].map(k=>b.getBoundingClientRect()[k]|0)])"),await J("getComputedStyle(document.querySelector('#fridgeBtn').parentElement).cssText.slice(0,0)+document.querySelector('#fridgeBtn').parentElement.id"));await pg.click('#fridgeBtn',timeout=5000);await pg.wait_for_timeout(500);await pg.locator('#foodPick .food:not([disabled])').first.click();await pg.wait_for_timeout(700);print('carry',await J("!!__dbg.W.carry"))
        await go(3.0,-.9);print('eat btn',await pg.is_visible('#eatBtn'));await pg.click('#eatBtn');await pg.wait_for_timeout(1800);await pg.screenshot(path='E0.png');await pg.wait_for_function("!__dbg.W.eat",timeout=60000);print('ate')
        await go(4.25,3.3);await pg.wait_for_timeout(500);await pg.screenshot(path='E1.png');await pg.click('#hfBtn');await pg.wait_for_timeout(1200);await pg.click('#hfTvBtn');await pg.wait_for_timeout(500);await pg.screenshot(path='E2.png')
        ov=await J("(()=>{const r=['#hfBtn','#hfTvBtn','#jump','#joy'].map(q=>{const b=document.querySelector(q).getBoundingClientRect();return [q,b.left|0,b.top|0,b.right|0,b.bottom|0]});return r})()");print(ov)
        await pg.click('#jump');await pg.wait_for_timeout(500);await pg.click('#hfBtn');await pg.wait_for_timeout(500);print('up',await J("!__dbg.W.hfs"))
        # tap the TV on the screen
        tv=await J("__dbg.HF.tv");pt=await J(f"__dbg.scr({x}+7.5,1.35,{z}+3.3)") if await J("__dbg.scr.length>=3") else None;print('scr',pt)
        await pg.click('#exitBtn');await pg.wait_for_timeout(2500);await J(E%2);await pg.wait_for_timeout(2500);print('friend house',await J("[__dbg.W.inside.slot,__dbg.HF.toys.visible]"));print(errs)
        await b.close()
asyncio.run(main())
