import asyncio
from playwright.async_api import async_playwright
src=open('../full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
exec(open('../pet.py').read().split('async def main')[0].split("ns={};exec(src,ns)")[1])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']+['--disable-renderer-backgrounding','--disable-background-timer-throttling','--disable-backgrounding-occluded-windows']);ctx=await b.new_context(viewport={'width':700,'height':440})
        errs=[]
        a=await ctx.new_page();await ns['prep'](a);a.on('pageerror',lambda x:errs.append('A '+str(x)));await a.goto(ns['BASE']);await a.evaluate('localStorage.clear()')
        await start(a,'Leo',0,1);await a.evaluate("__dbg.setSeason('fall',true);__dbg.setTod('day',true)")
        c=await ctx.new_page();await ns['prep'](c);c.on('pageerror',lambda x:errs.append('B '+str(x)));await start(c,'Dad',6,0)
        await c.wait_for_timeout(5000)
        print('B adopted',await c.evaluate("[__dbg.SEAS.s,__dbg.TOD.mode]"))
        await c.evaluate("__dbg.setSeason('spring')");await a.wait_for_timeout(2500)
        print('A after B change',await a.evaluate("[__dbg.SEAS.s,__dbg.TOD.mode]"))
        print(errs);await b.close()
asyncio.run(main())
