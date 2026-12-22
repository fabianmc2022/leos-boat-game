import asyncio
from playwright.async_api import async_playwright
src=open('../full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']);ctx=await b.new_context(viewport={'width':844,'height':390})
        await ctx.route('**/three.min.js', lambda r: r.fulfill(body=ns['THREE'], content_type='application/javascript'))
        await ctx.route('**/supabase.js', lambda r: r.fulfill(body=ns['SB'], content_type='application/javascript'))
        await ctx.route('**/fonts.g*/**', lambda r: r.abort())
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(ns['BASE']);await pg.wait_for_function("navigator.serviceWorker.controller||new Promise(r=>navigator.serviceWorker.ready.then(()=>r(1)))",timeout=30000)
        await pg.wait_for_timeout(2000);await pg.reload();await pg.wait_for_timeout(2000)
        print('controlled',await pg.evaluate("!!navigator.serviceWorker.controller"),await pg.evaluate("caches.keys()"))
        print('libs cached',await pg.evaluate("caches.open('leo-libs-v1').then(c=>c.keys()).then(k=>k.map(r=>r.url))"))
        await ctx.set_offline(True)
        await pg.reload();await pg.wait_for_timeout(4000)
        print('offline: THREE',await pg.evaluate("!!window.THREE"),'supabase',await pg.evaluate("!!window.supabase"),'wizard',await pg.evaluate("!document.querySelector('#wiz').classList.contains('hide')"))
        await pg.fill('#pName','Leo');await pg.click('#w1Form button[type=submit]');await pg.wait_for_timeout(300)
        await pg.click('#gSeg button[data-g=b]');await pg.wait_for_timeout(200);await pg.click('#w2Next');await pg.wait_for_timeout(200);await pg.click('#w2Next');await pg.wait_for_timeout(300)
        await pg.click('#wSolo');await pg.wait_for_timeout(300);await pg.click('#wzMap .hb[data-s="1"]');await pg.wait_for_timeout(3000)
        await pg.screenshot(path='sw_off.png');print('playing offline',await pg.evaluate("!document.querySelector('#hud').classList.contains('hide')"))
        await pg.click('#back');await pg.wait_for_timeout(300);await pg.click('#linkBtn');await pg.wait_for_timeout(800);print('link offline msg',await pg.text_content('#lkMsg'))
        print('errors',errs[:3]);await b.close()
asyncio.run(main())
