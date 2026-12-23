import asyncio,sys,json
from playwright.async_api import async_playwright
src=open('full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
exec(open('pet.py').read().split('async def main')[0].split("ns={};exec(src,ns)")[1])
from PIL import Image
bad=[]
def ck(n,ok,i=''):
    print('PASS' if ok else 'FAIL',n,i,flush=True)
    if not ok: bad.append(n)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']+['--disable-renderer-backgrounding','--disable-background-timer-throttling','--disable-backgrounding-occluded-windows']);errs=[];shots=[]
        ctx=await b.new_context(viewport={'width':900,'height':600});a=await ctx.new_page();await ns['prep'](a);a.on('pageerror',lambda x:errs.append('A '+str(x)[:300]));a.on('console',lambda m:errs.append(m.text[:300]) if m.type=='error' and 'net::' not in m.text and 'ERR_' not in m.text else None)
        await a.goto(ns['BASE']);await a.evaluate("localStorage.clear();localStorage.setItem('coins','100');localStorage.setItem('quality','high')");await start(a,'Leo',0,1);await a.wait_for_function('BOOT.ready',timeout=180000);J=a.evaluate
        async def shot(n,pg=a): await pg.screenshot(path=f'W_{n}.png');shots.append(n)
        T=lambda *q:f"new Date({','.join(map(str,q))}).getTime()"
        r=await J(f"[{T(2026,11,31,16,30)},{T(2026,11,31,17,0,5)},{T(2026,11,31,20,0,59)},{T(2026,11,31,20,1,1)},{T(2026,11,31,22,59,55)},{T(2027,0,1,0,0,3)},{T(2027,0,1,0,2,1)},{T(2027,0,1,1,0,3)},{T(2026,11,30,20,0,3)}].map(q=>{{const P=__dbg.fwPlan(q);return P?(P.to!==undefined?'count':P.mid?'mid'+P.y:'show'):'-'}}).join()")
        ck('schedule',r=='-,show,show,-,count,mid2027,-,-,-',r)
        await J("__dbg.setTod('day',true);__dbg.dcOpenShop()");await a.wait_for_timeout(1500);await shot('shop');await a.click('#fuList button[data-k=fworks]');await a.click('#fuBuy');await a.wait_for_timeout(500);ck('bought fireworks',await J("[__dbg.FW.n,__dbg.COINS].join()")=='5,90')
        await J("__dbg.dcOpenShop('xtree')");await a.click('#fuBuy');await a.wait_for_timeout(300);ck('bought tree',await J("__dbg.DECO.L[0].k+__dbg.COINS")=='xtree60')
        await J("(()=>{const F=__dbg.FSTORE,W=__dbg.W;const c=Math.cos(F.g.rotation.y),s=Math.sin(F.g.rotation.y);W.x=F.x+4.4*c+7*s;W.z=F.z-4.4*s+7*c;window.__camv=[F.x+4.6*c+11*s,F.y+2.6,F.z-4.6*s+11*c,F.x+4.2*c+3.9*s,F.y+1.3,F.z-4.2*s+3.9*c];})()");await a.wait_for_timeout(1500);await shot('window');await J("window.__camv=null")
        await a.set_viewport_size({'width':320,'height':200})
        c=await ctx.new_page();await c.set_viewport_size({'width':700,'height':440});await ns['prep'](c);c.on('pageerror',lambda x:errs.append('B '+str(x)[:300]));await start(c,'Dad',6,0);await c.wait_for_function('BOOT.ready',timeout=180000);await c.set_viewport_size({'width':320,'height':200});await a.set_viewport_size({'width':900,'height':600})
        await J("(()=>{const h=__dbg.homes[1],W=__dbg.W;W.x=h.x+Math.sin(h.ang)*13;W.z=h.z+Math.cos(h.ang)*13;W.h=0;__dbg.setTod('night',true)})()");await a.wait_for_timeout(1500);print('btn',await a.inner_text('#dcBtn3'))
        await a.click('#dcBtn3');await a.wait_for_function("__dbg.FW.L.some(f=>f.t>.35)",timeout=60000);await shot('own');ck('friend sees it',await c.evaluate("__dbg.FW.pts!==undefined||__dbg.FW.L.length>0"));ck('one less',await J("__dbg.FW.n")==4)
        await a.wait_for_timeout(1500);await a.click('#dcBtn3');await a.wait_for_function("__dbg.FW.L.some(f=>f.t>.4)",timeout=60000);await shot('own2')
        await a.wait_for_function("__dbg.FW.L.length===0",timeout=60000);await J("__dbg.setTod('day',true)")
        await J(f"(()=>{{const t0=performance.now(),b={T(2026,11,31,23,59,51)};__dbg.FW.clock=()=>b+performance.now()-t0;}})()");await a.wait_for_timeout(3000);await shot('count');await a.wait_for_function("__dbg.FW.L.some(f=>f.k==='text'&&f.t>.7)",timeout=60000);await shot('mid');ck('night for the show',await J("__dbg.S.night"));await a.wait_for_timeout(6000);await shot('mid2');print('pts',await J("[__dbg.FW.L.length,__dbg.FW.pts.geometry.drawRange.count]"))
        await a.keyboard.down('ArrowUp');await a.wait_for_timeout(2500);await shot('walk');await a.keyboard.up('ArrowUp')
        await J("__dbg.FW.clock=()=>new Date(2027,0,1,0,5).getTime()");await a.wait_for_function("__dbg.FW.L.length===0&&!__dbg.FW.on",timeout=60000);await a.wait_for_timeout(1500);ck('day comes back',not await J("__dbg.S.night"));await J("__dbg.FW.clock=null")
        await J("(()=>{const q=__dbg.DECO.L[0];q.s='home';q.x=-1.2;q.z=1;q.r=0;__dbg.enterInside(__dbg.DOORS.find(d=>d.I.key==='home'&&d.slot===1))})()");await a.wait_for_timeout(2500);x,z=await J("[__dbg.INTS[0].x,__dbg.INTS[0].z]");await J(f"(()=>{{const W=__dbg.W;W.x={x}+.6;W.z={z}+1;}})()");await a.wait_for_timeout(1000);print('btns',await a.inner_text('#dcBtn'),await a.inner_text('#dcBtn2'));await shot('home')
        await J(f"__dbg.S.night=true;window.__camv=[{x}+1.6,2.2,{z}+5.4,{x}-1.2,1.25,{z}+1]");await a.wait_for_timeout(1800);await shot('tree');await a.click('#dcBtn');await a.wait_for_timeout(700);await shot('off');ck('lights off',await J("__dbg.DECO.xoff"))
        print(errs);print('FAILED' if bad or errs else 'ALL OK',bad);await b.close()
        I=Image.new('RGB',(1500,333*((len(shots)+2)//3)))
        for i,f in enumerate(shots):I.paste(Image.open(f'W_{f}.png').resize((500,333)),((i%3)*500,(i//3)*333))
        I.save('W_sheet.png');print(shots)
asyncio.run(main())
