import asyncio, json
from playwright.async_api import async_playwright
BASE = 'http://localhost:8765/index.html'
THREE = open('node_modules/three/build/three.min.js').read()
SB = open('mock.js').read()
ARGS = ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']

async def prep(pg):
    errs = []
    await pg.add_init_script('try{delete Navigator.prototype.serviceWorker}catch(e){}')
    import os
    if os.environ.get('MAP')=='lake': await pg.add_init_script("try{if(!localStorage.getItem('map'))localStorage.setItem('map','lake')}catch(e){}")
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.route('**/three.min.js', lambda r: r.fulfill(body=THREE, content_type='application/javascript'))
    await pg.route('**/supabase.js', lambda r: r.fulfill(body=SB, content_type='application/javascript'))
    await pg.route('**/fonts.g*/**', lambda r: r.abort())
    return errs

async def swipe(pg, x, y, dy):
    cdp = await pg.context.new_cdp_session(pg)
    steps = 8
    await cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': x, 'y': y}]})
    for i in range(1, steps + 1):
        await cdp.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': [{'x': x, 'y': y - dy * i / steps}]})
        await pg.wait_for_timeout(16)
    await cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
    await pg.wait_for_timeout(400)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=ARGS)
        # 1) scrolling on screens where the picker overflows; swipe starting ON a boat card
        for name, w, h in [('tiny-port', 320, 480), ('se-port', 375, 560), ('tiny-land', 480, 320), ('iphone-port', 390, 664)]:
            ctx = await b.new_context(viewport={'width': w, 'height': h}, has_touch=True, is_mobile=True)
            pg = await ctx.new_page(); await prep(pg)
            await pg.goto(BASE); await pg.wait_for_timeout(600)
            info = await pg.evaluate('({sh:document.querySelector("#menu").scrollHeight,h:innerHeight})')
            box = await pg.locator('.card').first.bounding_box()
            await swipe(pg, box['x'] + box['width'] / 2, min(h - 40, box['y'] + box['height'] / 2), 200)
            st = await pg.evaluate('document.querySelector("#menu").scrollTop')
            # tap a card after scrolling still works
            await pg.locator('.card').nth(3).tap(); await pg.wait_for_timeout(300)
            mode = await pg.evaluate('!document.querySelector("#hud").classList.contains("hide")')
            # sheet list scroll
            print(f'{name}: content {info["sh"]} vs screen {info["h"]} -> scrolled {st}px, tap after scroll opens game: {mode}')
            await ctx.close()
        # 2) world list, colours, full world, two players
        ctx = await b.new_context(viewport={'width': 844, 'height': 390}, has_touch=True)
        a = await ctx.new_page(); ea = await prep(a)
        await a.goto(BASE + '#debug'); await a.evaluate('localStorage.clear()'); await a.reload(); await a.wait_for_timeout(600)
        await a.click('#mpOpen'); await a.wait_for_timeout(500)
        print('list:', await a.locator('.wr').all_inner_texts())
        await a.screenshot(path='sheet-land.png')
        await a.fill('#pName', 'Leo'); await a.click('.sw[data-c="4"]')
        await a.evaluate("document.querySelector('#wOther').click()");await a.locator('.wr', has_text='Full Bay').click(force=True); await a.wait_for_timeout(300)
        print('full msg:', await a.text_content('#mpMsg'))
        await a.click('#mapC .on') if await a.locator('#mapC').is_visible() else None;await a.evaluate("document.querySelector('#wOther').click()");await a.locator('.wr', has_text='Leo Ocean').click(); await a.wait_for_timeout(600)
        print('A chip:', await a.text_content('#mpInfo'))
        c = await ctx.new_page(); ec = await prep(c)
        await c.set_viewport_size({'width': 390, 'height': 844})
        await c.goto(BASE); await c.wait_for_timeout(600)
        await c.click('#mpOpen'); await c.wait_for_timeout(400)
        await c.fill('#pName', 'Dad'); await c.click('.sw[data-c="4"]')
        await c.click('#mapC .on') if await c.locator('#mapC').is_visible() else None;await c.evaluate("document.querySelector('#wOther').click()");await c.locator('.wr', has_text='Leo Ocean').click(); await c.wait_for_timeout(400)
        print('B same colour msg:', await c.text_content('#mpMsg'), '| greyed:', await c.locator('.sw.taken').count())
        await c.screenshot(path='sheet-port.png')
        await c.click('.sw[data-c="6"]'); await c.click('#mapC .on') if await c.locator('#mapC').is_visible() else None;await c.evaluate("document.querySelector('#wOther').click()");await c.locator('.wr', has_text='Leo Ocean').click(); await c.wait_for_timeout(600)
        print('B chip:', await c.text_content('#mpInfo'))
        # 3) fire: put fire boat next to the burning island and spray
        await a.locator('.card').nth(3).click(); await a.wait_for_timeout(300)
        await a.evaluate('''()=>{const d=window.__dbg,I=d.FIRE.isle;const dx=0-I.x,dz=0-I.z,L=Math.hypot(dx,dz);
          const dist=I.r*1.08+2.6;d.S.x=I.x+dx/L*dist;d.S.z=I.z+dz/L*dist;d.S.h=Math.atan2(dx/L,dz/L);d.S.v=0;}''')
        fire0 = await a.evaluate('({hp:__dbg.FIRE.hp,isle:!!__dbg.FIRE.isle})')
        await a.wait_for_timeout(500)
        await a.screenshot(path='fire-before.png')
        await a.keyboard.down(' '); await a.wait_for_timeout(1500)
        await a.screenshot(path='fire-during.png')
        mid = await a.evaluate('__dbg.FIRE.hp')
        await a.wait_for_timeout(5000); await a.keyboard.up(' ')
        fin = await a.evaluate('({hp:__dbg.FIRE.hp,count:__dbg.FIRE.count})')
        print('fire start', fire0, 'after 1.5s', mid, 'end', fin, '| A tip:', await a.text_content('#tip'))
        await c.wait_for_timeout(300)
        print('B tip:', await c.text_content('#tip'))
        await a.screenshot(path='fire-after.png')
        print('errors', ea[:3], ec[:3])
        await b.close()
asyncio.run(main())
