import asyncio,sys,json
from playwright.async_api import async_playwright
src=open('full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
VIEWS=json.loads(sys.argv[1]);OUT=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']);pg=await (await b.new_context(viewport={'width':800,'height':500})).new_page();errs=[]
        pg.on('pageerror',lambda x:errs.append(str(x)))
        await ns['prep'](pg);await pg.goto(ns['BASE']+'#debug');await pg.evaluate("localStorage.clear()");await pg.reload();await pg.wait_for_function('BOOT.ready',timeout=180000)
        await pg.fill('#pName','Leo');await pg.click('#w1Form button[type=submit]');await pg.click('#gSeg button[data-g=b]');await pg.click('#w2Next');await pg.click('#w2Next');await pg.click('#mapC .on');await pg.click('#wSolo');await pg.click('#wzMap .hb[data-s="1"]');await pg.wait_for_timeout(2500)
        J=pg.evaluate
        for i,v in enumerate(VIEWS):
            c=await J(v['e']) if 'e' in v else v['c']
            await J(f"(()=>{{const W=__dbg.W;W.x={c[3]};W.z={c[5]};}})()");await pg.wait_for_timeout(700)
            await J(f"window.__camv={json.dumps(c)}");await pg.wait_for_timeout(1300);await pg.screenshot(path=f'{OUT}_{i}.png')
        print(errs);await b.close()
asyncio.run(main())
