import asyncio,sys,json
from playwright.async_api import async_playwright
src=open('full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
VW=json.loads(sys.argv[1]) if len(sys.argv)>1 else [900,560]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']);pg=await (await b.new_context(viewport={'width':VW[0],'height':VW[1]},has_touch=True)).new_page();errs=[]
        pg.on('pageerror',lambda x:errs.append(str(x)))
        await ns['prep'](pg);await pg.goto(ns['BASE']+'#debug');await pg.evaluate("localStorage.clear()");await pg.reload();await pg.wait_for_function('BOOT.ready',timeout=180000)
        await pg.fill('#pName','Leo');await pg.click('#w1Form button[type=submit]');await pg.click('#gSeg button[data-g=b]');await pg.click('#w2Next');await pg.click('#w2Next');await pg.click('#mapC .on');await pg.click('#wSolo');await pg.click('#wzMap .hb[data-s="1"]');await pg.wait_for_timeout(2500)
        J=pg.evaluate;await J("__dbg.setTod('day',true)")
        A=await J("(()=>{const A=__dbg.ARCADE;return A&&{x:A.x,z:A.z,h:A.g.rotation.y,c:A.cabs.map(c=>[c.x,c.z]),p:[A.prize.x,A.prize.z]}})()");print('arcade',A)
        h=A['h'];import math
        fx,fz=math.sin(h),math.cos(h)
        await J(f"window.__camv=[{A['x']}+{fx}*30+{fz}*12,14,{A['z']}+{fz}*30-{fx}*12,{A['x']},3,{A['z']}]");await pg.wait_for_timeout(1500);await pg.screenshot(path='arc_out.png')
        await J("window.__camv=null")
        # walk to the race cabinet
        c=A['c'][1];await J(f"(()=>{{const W=__dbg.W;W.x={c[0]};W.z={c[1]};}})()");await pg.wait_for_timeout(1500);await pg.screenshot(path='arc_in.png')
        print('btn',await pg.is_visible('#arcBtn'),await pg.text_content('#arcBtn'))
        for i,cc in list(enumerate(A["c"]))[2:]:
            await J(f"(()=>{{const W=__dbg.W;W.x={cc[0]};W.z={cc[1]};}})()");await pg.wait_for_timeout(700);await pg.click('#arcBtn');await pg.wait_for_timeout(1200)
            # hold right a bit then left
            await J("__dbg.ARC.k.r=true");await pg.wait_for_timeout(700);await J("__dbg.ARC.k.r=false;__dbg.ARC.k.l=true");await pg.wait_for_timeout(500);await J("__dbg.ARC.k.l=false")
            await pg.wait_for_timeout(3500);await pg.screenshot(path=f'arc_g{i}.png')
            await J("(()=>{const g=__dbg.ARC.g;g.score=1200;g.step=()=>{g.over=true};})()");await pg.wait_for_timeout(100)
            await J("(()=>{})()")
            await pg.wait_for_timeout(1200);await pg.screenshot(path=f'arc_e{i}.png');print('vis end',await pg.is_visible('#arcEnd'))
            await pg.click('#arcQuit');await pg.wait_for_timeout(800)
        print('tk',await J("__dbg.ARC.tk"),await J("JSON.stringify(__dbg.ARC.best)"))
        await J(f"(()=>{{const W=__dbg.W;W.x={A['p'][0]};W.z={A['p'][1]};}})()");await pg.wait_for_timeout(900);print('prize',await pg.is_visible('#prizeBtn'))
        await pg.click('#prizeBtn');await pg.wait_for_timeout(500);await pg.screenshot(path='arc_prize.png');await pg.click('#przList button[data-id=teddy]');await pg.wait_for_timeout(800);print('toys',await J("JSON.stringify(__dbg.ARC.toys)"),await J("__dbg.ARC.tk"))
        print(errs);await b.close()
asyncio.run(main())
