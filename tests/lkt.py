import asyncio,sys,json
from playwright.async_api import async_playwright
src=open('full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
VIEWS=json.loads(sys.argv[1]);SZ=json.loads(sys.argv[2]) if len(sys.argv)>2 else [800,500]
async def solo(pg,slot,mp='lake'):
    await pg.fill('#pName','Leo');await pg.click('#w1Form button[type=submit]');await pg.click('#gSeg button[data-g=b]');await pg.click('#w2Next');await pg.click('#w2Next');await pg.click(f'#mapC button[data-m={mp}]');await pg.wait_for_timeout(200);await pg.click('#wSolo');await pg.click(f'#wzMap .hb[data-s="{slot}"]');await pg.wait_for_timeout(2500)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']);pg=await (await b.new_context(viewport={'width':SZ[0],'height':SZ[1]})).new_page();errs=[]
        pg.on('pageerror',lambda x:errs.append(str(x)[:400]));pg.on('console',lambda m:errs.append(m.text[:400]) if m.type=='error' and 'ERR_' not in m.text else None)
        await ns['prep'](pg);await pg.goto(ns['BASE']+'#debug');await pg.evaluate("localStorage.clear();localStorage.setItem('map','lake');localStorage.setItem('quality','high')");await pg.reload()
        try: await pg.wait_for_function('window.BOOT&&BOOT.ready',timeout=150000)
        except Exception as e: print(errs);raise
        await solo(pg,0);J=pg.evaluate;await J("__dbg.setSeason('summer');__dbg.setTod('day',true)");await pg.wait_for_timeout(1200)
        for i,v in enumerate(VIEWS):
            if 'e' in v: await J(v['e'])
            if v.get('fog'): await J("window.__fg=setInterval(()=>{const f=__dbg.scene.fog;if(f){f.near=3000;f.far=6000}},5)")
            if 'c' in v:
                c=v['c']
                if not v.get('stay'): await J(f"(()=>{{const W=__dbg.W;W.x={c[3]};W.z={c[5]};W.vy=0;W.y=8;}})()")
                await pg.wait_for_timeout(700);await J(f"window.__camv={json.dumps(c)}")
            else: await J("window.__camv=null")
            await pg.wait_for_timeout(v.get('w',1600));await pg.screenshot(path=f'K_{i}.png');print(i,await J("[__dbg.renderer.info.render.calls,__dbg.renderer.info.render.triangles]"),flush=True)
        print('ERR',errs[:6]);await b.close()
        from PIL import Image
        n=len(VIEWS);w=750;h=int(w*SZ[1]/SZ[0]);I=Image.new('RGB',(w*2,h*((n+1)//2)))
        for i in range(n):I.paste(Image.open(f'K_{i}.png').convert('RGB').resize((w,h)),((i%2)*w,(i//2)*h))
        I.save('K.png')
if __name__=='__main__':asyncio.run(main())
