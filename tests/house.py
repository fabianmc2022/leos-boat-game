import asyncio,sys
from playwright.async_api import async_playwright
src=open('full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
from PIL import Image
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']);pg=await (await b.new_context(viewport={'width':1024,'height':700})).new_page();errs=[]
        pg.on('pageerror',lambda x:errs.append(str(x)));pg.on('console',lambda m:errs.append(m.text[:200]) if m.type=='error' and 'net::' not in m.text else None)
        await ns['prep'](pg);await pg.goto(ns['BASE']+'#debug');await pg.evaluate("localStorage.clear();localStorage.setItem('quality','high');localStorage.setItem('toys',JSON.stringify({yoyo:1,ball:1,teddy:1,robot:1,rocket:1,dino:1,crown:1,trophy:1}))");await pg.reload();await pg.wait_for_function('BOOT.ready',timeout=180000)
        await pg.fill('#pName','Leo');await pg.click('#w1Form button[type=submit]');await pg.click('#gSeg button[data-g=b]');await pg.click('#w2Next');await pg.click('#w2Next');await pg.click('#mapC .on');await pg.click('#wSolo');await pg.click('#wzMap .hb[data-s="1"]');await pg.wait_for_timeout(2500);print('ERR',[e[:300] for e in errs[:2]],await pg.evaluate("localStorage.getItem('diaglog')"))
        J=pg.evaluate;await J("__dbg.setSeason('summer',true);__dbg.setTod('day',true);Object.assign(__dbg.PETS,{hamster:'Bo',fish:'Nemo',cat:'Mia'})")
        shots=[]
        async def shot(n): await pg.screenshot(path=f'H_{n}.png');shots.append(f'H_{n}.png')
        h=await J("(()=>{const h=__dbg.homes[1];return [h.x,h.z,h.ang,h.floorY]})()")
        import math
        def ex(lx,lz): return h[0]+lx*math.cos(h[2])+lz*math.sin(h[2]),h[1]-lx*math.sin(h[2])+lz*math.cos(h[2])
        for n,(a,y) in {'out1':((5,13),6),'out2':((-9,10),5)}.items():
            c=ex(*a);await J(f"window.__camv=[{c[0]},{h[3]+y},{c[1]},{h[0]},{h[3]+2.4},{h[1]}]");await pg.wait_for_timeout(1500);await shot(n)
        await J("window.__camv=null");await J("(()=>{const h=__dbg.homes[1],W=__dbg.W;W.h=h.ang+Math.PI;})()");c=ex(0,7.5);await J(f"window.__camv=[{c[0]},{h[3]+2.2},{c[1]},{h[0]},{h[3]+1.2},{h[1]}]");d=ex(0,5.2);await J(f"(()=>{{const W=__dbg.W;W.x={d[0]};W.z={d[1]};W.h={h[2]}+Math.PI;}})()");await pg.wait_for_timeout(900);await shot('before')
        await J("window.__camv=null;__dbg.enterInside(__dbg.DOORS.find(d=>d.I.key==='home'&&d.slot===1))");await pg.wait_for_timeout(3500);await shot('now')
        print('calls',await J("[__dbg.renderer.info.render.calls,__dbg.renderer.info.render.triangles]"))
        x,z=await J("[__dbg.INTS[0].x,__dbg.INTS[0].z]")
        for n,c in {'bed':[-2,3.4,1.5,-5.6,.9,-3.6],'kit':[2,3.2,1.2,5,1,-4],'liv':[1.6,3,6.6,6.4,.8,2.4],'bath':[-3.2,3.6,7.8,-6.6,.7,3.2],'toys':[-.5,3,0,-.5,2.2,-6]}.items():
            await J(f"window.__camv=[{x}+{c[0]},{c[1]},{z}+{c[2]},{x}+{c[3]},{c[4]},{z}+{c[5]}]");await pg.wait_for_timeout(1000);await shot(n)
        await J("window.__camv=null")
        async def go(px,pz): await J(f"(()=>{{const W=__dbg.W;W.x={x}+{px};W.z={z}+{pz};}})()");await pg.wait_for_timeout(900)
        await go(4.25,3.3);print('btn',await pg.inner_text('#hfBtn'),'|',await pg.inner_text('#hfTvBtn'))
        await pg.click('#hfTvBtn');await pg.click('#hfBtn');await pg.wait_for_timeout(1800);await shot('sofa');print('tv',await J("__dbg.HF.tv"),await pg.inner_text('#hfTvBtn'),await pg.inner_text('#hfBtn'))
        await pg.keyboard.down('ArrowUp');await pg.wait_for_timeout(1500);await pg.keyboard.up('ArrowUp');print('up',await J("!__dbg.W.hfs"))
        await go(-6.2,4.45);print('bath',await pg.inner_text('#hfBtn'));await pg.click('#hfBtn');await pg.wait_for_timeout(2000);await shot('tub');await pg.click('#hfBtn');await pg.wait_for_timeout(700)
        for a,b2 in [(-6.75,2.7),(-5.1,2.75),(2.4,4.9)]: await go(a,b2);print(await pg.inner_text('#hfBtn'))
        await J("__dbg.setTod('night',true)");await J("(()=>{__dbg.S.night||0})()")
        for q in ['#sleepBtn','#closetBtn','#fridgeBtn']:
            await go(*{'#sleepBtn':(-3.7,-2.6),'#closetBtn':(-6.0,-1.0),'#fridgeBtn':(6.0,-4.6)}[q]);print(q,await pg.is_visible(q))
        await go(1.0,1.5);await J("__dbg.S.night=true");await pg.wait_for_timeout(3000);await shot('nightL');await J("__dbg.HF.lamps=false");await pg.wait_for_timeout(1200);await shot('nightD');await J("__dbg.HF.lamps=true")
        await go(-3.7,-2.6);await pg.click('#sleepBtn');await pg.wait_for_timeout(1500);await shot('sleep')
        await pg.wait_for_function("!__dbg.W.sleep",timeout=90000);await pg.wait_for_timeout(1500);print('night',await J("__dbg.S.night"));await go(0,2);await pg.wait_for_timeout(800);await shot('night')
        await pg.click('#exitBtn');await pg.wait_for_timeout(2500);print('out',await J("[!!__dbg.W.inside,__dbg.HF.on]"));await shot('exit')
        print(errs[:4]);await b.close()
        W=Image.new('RGB',(1536,350*((len(shots)+2)//3)))
        shots=[q for q in shots if q[2:-4] in('before','exit','now','bath','sofa','nightL','nightD','tub','out1')];W=Image.new('RGB',(1536,1050))
        for i,f in enumerate(shots):W.paste(Image.open(f).resize((512,350)),((i%3)*512,(i//3)*350))
        W.save('H_sheet.png');print(shots)
asyncio.run(main())
