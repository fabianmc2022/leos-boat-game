import asyncio,json
from playwright.async_api import async_playwright
src=open('full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']);ctx=await b.new_context(viewport={'width':1024,'height':768},has_touch=True);pg=await ctx.new_page();errs=[]
        pg.on('pageerror',lambda x:errs.append(str(x)))
        await ns['prep'](pg);await pg.goto(ns['BASE']+'#debug');await pg.evaluate("localStorage.clear()");await pg.reload();await pg.wait_for_function('BOOT.ready',timeout=180000)
        await pg.fill('#pName','Leo');await pg.click('#w1Form button[type=submit]');await pg.click('#gSeg button[data-g=b]');await pg.click('#w2Next');await pg.click('#w2Next');await pg.click('#mapC .on');await pg.click('#wSolo');await pg.click('#wzMap .hb[data-s="1"]');await pg.wait_for_timeout(2500)
        J=pg.evaluate
        # an error on every frame for a while: the loop must keep going and Leo must walk afterwards
        await J("(()=>{const f=__dbg.CAR,W=__dbg.W;window.__bang=0;const o=Object.getOwnPropertyDescriptor(W,'spd');let v=W.spd;Object.defineProperty(W,'spd',{configurable:true,get:()=>v,set:x=>{if(window.__bang<30){window.__bang++;throw new Error('test bang');}v=x;}});})()")
        await pg.wait_for_timeout(4000);a=await J("[__dbg.W.x,__dbg.W.z]");await pg.keyboard.down('ArrowDown');await pg.wait_for_timeout(2500);await pg.keyboard.up('ArrowDown')
        print('after 30 errors moved',a,await J("[__dbg.W.x,__dbg.W.z]"),'bad',await J("__dbg.LP.bad"),'log',await J("__dbg.DIAG.list().map(q=>[q.k,q.m,q.n])"))
        await pg.click('#menuBtn') if await pg.query_selector('#menuBtn') else await pg.locator('button:has-text("Menu")').first.click()
        await pg.wait_for_timeout(600);await pg.screenshot(path='chk_menu.png');await pg.click('#chkBtn');await pg.wait_for_timeout(300);await pg.click('#chkRun')
        await pg.wait_for_function("!__dbg.SPD.on&&__dbg.SPD.res",timeout=240000);await pg.wait_for_timeout(500);await pg.screenshot(path='chk_dlg.png')
        for v in (await J("__dbg.SPD.res.v")):print('  ',v)
        print('camv',await J("typeof window.__camv"),'report chars',await J("chk=0,document.querySelector('#chkLog').textContent.length"))
        # simulated hard stop: alive record left behind
        await J("__dbg.DIAG.beat()");al=await J("localStorage.getItem('diagalive')");print('alive',al[:200] if al else al)
        pg2=await ctx.new_page();await ns['prep'](pg2);await pg2.goto(ns['BASE']+'#debug');await pg2.wait_for_function('window.BOOT&&!BOOT.big',timeout=180000);print('next start log',await pg2.evaluate("JSON.parse(localStorage.getItem('diaglog')).map(q=>[q.k,q.m])"))
        print(errs);await b.close()
asyncio.run(main())
