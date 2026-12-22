import asyncio
from playwright.async_api import async_playwright
src=open('../full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']);pg=await (await b.new_context(viewport={'width':800,'height':500})).new_page();errs=[]
        pg.on('pageerror',lambda x:errs.append(str(x)));pg.on('console',lambda m:m.type=='error' and 'ERR_FAILED' not in m.text and errs.append(m.text))
        await ns['prep'](pg);await pg.goto(ns['BASE']+'#debug');await pg.evaluate("localStorage.clear()");await pg.reload();await pg.wait_for_function('BOOT.ready',timeout=180000)
        await pg.fill('#pName','Leo');await pg.click('#w1Form button[type=submit]');await pg.click('#gSeg button[data-g=b]');await pg.click('#w2Next');await pg.click('#w2Next');await pg.click('#wSolo');await pg.click('#wzMap .hb[data-s="1"]');await pg.wait_for_timeout(2500)
        J=pg.evaluate
        print("init",await J("[__dbg.SEAS.umb.filter(g=>Math.hypot(g.position.x,g.position.z)<130).length,__dbg.SEAS.s,__dbg.TOD.mode,__dbg.todPhase().toFixed(3),__dbg.SEAS.umb.length,__dbg.SEAS.pump.length,__dbg.SEAS.piles.length]"))
        await J("__dbg.setTod('day',true)")
        await J("(()=>{const W=__dbg.W,P=__dbg.PG;W.x=P.x*0.75;W.z=P.z*0.75-4;W.h=Math.atan2(P.x,P.z)+Math.PI;W.camYaw=W.h})()")
        for s in ['spring','summer','fall','winter']:
            await pg.click('#menuBtn') if await pg.is_visible('#menuBtn') else None
            await J(f"__dbg.setSeason('{s}')");await pg.wait_for_timeout(1500);await pg.screenshot(path=f'ss_{s}.png')
        await J("__dbg.setSeason('summer',true)");await J("(()=>{const W=__dbg.W;W.x=0;W.z=-__dbg.CEN.r*0.86;W.h=0;W.camYaw=0})()");await pg.wait_for_timeout(1500);await pg.screenshot(path='ss_beach.png')
        # sunset and night in auto mode: shift the clock
        await J("__dbg.setTod('auto',true)")
        for nm,ph in [('sunset',.73),('night',.85),('sunrise',.02)]:
            await J(f"(()=>{{const T=__dbg.TOD,p=__dbg.todPhase();T.off+=(({ph}-p+1)%1)*1200;T.d=-1;}})()");await pg.wait_for_timeout(1500)
            print(nm,await J("[__dbg.todPhase().toFixed(3),__dbg.TOD.d.toFixed(2),__dbg.TOD.w.toFixed(2),__dbg.S.night]"));await pg.screenshot(path=f'ss_{nm}.png')
        # rain: force via clock is shared (Date.now); just check toggling by faking Date
        await J("__dbg.setTod('day',true);__dbg.setSeason('spring',true)")
        await J("(()=>{const o=Date.now;window.__dn=o;const k=240-(o()/1000)%240;Date.now=()=>o()+(k+20)*1000;})()");await pg.wait_for_timeout(1500);print('rain',await J("__dbg.SEAS.rain.visible"));await pg.screenshot(path='ss_rain.png')
        await J("(()=>{const o=window.__dn;const k=240-(o()/1000)%240;Date.now=()=>o()+(k+80)*1000;})()");await pg.wait_for_timeout(1500);print('bow',await J("__dbg.SEAS.rb.visible"));await pg.screenshot(path='ss_bow.png')
        await J("Date.now=window.__dn")
        # leaf pile jump
        await J("__dbg.setSeason('fall',true)");q=await J("(()=>{const q=__dbg.SEAS.piles[0];return [q.x,q.z]})()")
        await J(f"(()=>{{const W=__dbg.W;W.x={q[0]}-4;W.z={q[1]};W.h=-Math.PI/2;W.camYaw=W.h;}})()");await pg.wait_for_timeout(600);await pg.keyboard.down('ArrowUp');await pg.wait_for_timeout(1600);await pg.keyboard.up('ArrowUp');await pg.wait_for_timeout(200);await pg.screenshot(path='ss_pile.png')
        print('burst',await J("__dbg.SEAS.burst.filter(l=>l.life>0).length"))
        # menu dialog
        await J("document.querySelector('#xmasBtn').click()");await pg.wait_for_timeout(400);await pg.screenshot(path='ss_dlg.png');print('dlg',await pg.is_visible('#ssDlg'))
        print(errs[:5]);await b.close()
asyncio.run(main())
