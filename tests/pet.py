import asyncio
from playwright.async_api import async_playwright
src=open('full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
async def start(pg,name,col,slot):
    await pg.goto(ns['BASE']+'#debug');await pg.reload();await pg.wait_for_function('window.BOOT&&!BOOT.big',timeout=120000);await pg.wait_for_timeout(300)
    await pg.fill('#pName',name);await pg.click(f'.sw[data-c="{col}"]');await pg.click('#w1Form button[type=submit]');await pg.wait_for_timeout(300);await pg.click('#gSeg button[data-g=b]');await pg.wait_for_timeout(200);await pg.click('#w2Next');await pg.wait_for_timeout(200);await pg.click('#w2Next');await pg.wait_for_timeout(300)
    await pg.wait_for_function("[...document.querySelectorAll('.wr')].some(b=>b.textContent.includes('Leo Ocean')&&!b.disabled)",timeout=60000);await pg.evaluate("[...document.querySelectorAll('.wr')].find(b=>b.textContent.includes('Leo Ocean')).click()");await pg.wait_for_timeout(900);await pg.click(f'#wzMap .hb[data-s="{slot}"]');await pg.wait_for_timeout(1200)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']);ctx=await b.new_context(viewport={'width':1024,'height':640})
        a=await ctx.new_page();ea=await ns['prep'](a);a.on('pageerror',lambda x:print('PAGEERR A',x));await a.goto(ns['BASE']);await a.evaluate('localStorage.clear()')
        await start(a,'Leo',0,1)
        # into the pet shop, adopt the dog and the cat
        await a.evaluate("__dbg.enterInside(__dbg.DOORS.find(D=>D.I.key==='pet'))");await a.wait_for_timeout(1200)
        for k in ['dog','cat']:
            await a.evaluate(f"()=>{{const d=__dbg,sp=d.PETSHOP.spots.find(q=>q.k==='{k}');d.W.x=sp.x;d.W.z=sp.z;d.W.y=3;}}");await a.wait_for_timeout(900)
            print('pet btn',await a.is_visible('#petBtn'),await a.text_content('#petBtn'));await a.screenshot(path=f'q_{k}.png')
            await a.click('#petBtn');await a.wait_for_timeout(300);await a.fill('#pnIn','Rex' if k=='dog' else 'Mimi');await a.click('#pnDone');await a.wait_for_timeout(400)
        print('pets',await a.evaluate('JSON.stringify(__dbg.PETS)'),await a.text_content('#tip'))
        await a.evaluate("__dbg.leaveInside(true,true)");await a.wait_for_timeout(500);await a.evaluate("()=>{const d=__dbg;d.W.x+=6;}");await a.wait_for_timeout(2500);print('dog dist',await a.evaluate('Math.hypot(__dbg.DOG.x-__dbg.W.x,__dbg.DOG.z-__dbg.W.z).toFixed(1)'))
        await a.screenshot(path='q1.png')
        # A drives the police car; B rides along
        await a.evaluate("()=>{__dbg.carIn('police');const C=__dbg.CAR;C.x=0;C.z=36;C.h=Math.PI/2;C.v=0}");await a.wait_for_timeout(800)
        c=await ctx.new_page();ec=await ns['prep'](c);c.on('pageerror',lambda x:print('PAGEERR B',x));await start(c,'Dad',6,0)
        await c.evaluate("()=>{const d=__dbg;d.W.x=0;d.W.z=39;d.W.y=3;}");await c.wait_for_timeout(1500)
        print('ride btn',await c.is_visible('#rideBtn'),await c.text_content('#rideBtn'));await c.click('#rideBtn');await c.wait_for_timeout(500)
        await a.keyboard.down('ArrowUp');await a.wait_for_timeout(2500);await a.keyboard.up('ArrowUp');await a.wait_for_timeout(1500)
        print('B riding',await c.evaluate('!!__dbg.W.ride'),'B pos',await c.evaluate('[__dbg.W.x.toFixed(1),__dbg.W.z.toFixed(1)]'),'A car',await a.evaluate('[__dbg.CAR.x.toFixed(1),__dbg.CAR.z.toFixed(1)]'),'dog in car',await a.evaluate('!!__dbg.DOG.inV'))
        await a.screenshot(path='q2.png');await c.screenshot(path='q3.png')
        await c.click('#outBtn');await c.wait_for_timeout(500);print('B out',await c.evaluate('!__dbg.W.ride'))
        print('errors',ea[:3],ec[:3]);await b.close()
asyncio.run(main())
