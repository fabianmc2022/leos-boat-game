import asyncio,sys,json,math
from playwright.async_api import async_playwright
src=open('full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
from PIL import Image
VW=json.loads(sys.argv[1]) if len(sys.argv)>1 else [1024,700]
bad=[]
def ck(n,ok,i=''):
    print('PASS' if ok else 'FAIL',n,i,flush=True)
    if not ok: bad.append(n)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']);pg=await (await b.new_context(viewport={'width':VW[0],'height':VW[1]},has_touch=True)).new_page();errs=[]
        pg.on('pageerror',lambda x:errs.append(str(x)[:300]));pg.on('console',lambda m:errs.append(m.text[:400]) if (m.type=='error' and 'net::' not in m.text) or 'no room' in m.text else None)
        await ns['prep'](pg);await pg.goto(ns['BASE']+'#debug');await pg.evaluate("localStorage.clear();localStorage.setItem('quality','high');localStorage.setItem('coins','400')");await pg.reload();await pg.wait_for_function('BOOT.ready',timeout=180000)
        await pg.fill('#pName','Leo');await pg.click('#w1Form button[type=submit]');await pg.click('#gSeg button[data-g=b]');await pg.click('#w2Next');await pg.click('#w2Next');await pg.click('#mapC .on');await pg.click('#wSolo');await pg.click('#wzMap .hb[data-s="1"]');await pg.wait_for_timeout(2500)
        J=pg.evaluate;await J("__dbg.setSeason('summer',true);__dbg.setTod('day',true)");shots=[]
        async def shot(n): await pg.screenshot(path=f'F_{n}.png');shots.append(n)
        F=await J("(()=>{const F=__dbg.FSTORE;return F&&{x:F.x,y:F.y,z:F.z,a:F.g.rotation.y,sd:F.sd,desk:F.desk,load:F.load}})()");print(F,errs[:3]);assert F
        def W2(lx,lz): c,s=math.cos(F['a']),math.sin(F['a']);return F['x']+lx*c+lz*s,F['z']-lx*s+lz*c
        async def cam(e,t): await J(f"window.__camv=[{e[0]},{e[1]},{e[2]},{t[0]},{t[1]},{t[2]}]");await pg.wait_for_timeout(1300)
        async def go(x,z,h=None): await J(f"(()=>{{const W=__dbg.W;W.x={x};W.z={z};{'' if h is None else f'W.h={h};'}}})()");await pg.wait_for_timeout(900)
        sd=F['sd'];await go(*W2(0,12))
        a=W2(sd*9,18);await cam((a[0],F['y']+8,a[1]),(*[W2(sd*2.5,0)[0]],F['y']+1.5,W2(sd*2.5,0)[1]));await shot('out')
        await J("window.__camv=null");await go(*W2(0,4.2),F['a']);await J(f"__dbg.W.camYaw={F['a']}");await pg.wait_for_timeout(1500);await shot('in');ck('inside',await J("__dbg.FSTORE.inn"));print('calls',await J("__dbg.renderer.info.render.calls"))
        await go(F['desk']['x'],F['desk']['z']);await pg.click('#dcBtn');await pg.wait_for_timeout(2500);await shot('shop')
        async def buy(k):
            await J(f"__dbg.dcOpenShop('{k}')");await pg.wait_for_timeout(400);await pg.click('#fuBuy');await pg.wait_for_timeout(500)
        for c in ['home','party','walls']:
            await pg.click(f'#fuTabs button[data-c={c}]');await pg.wait_for_timeout(600);await shot('shop_'+c)
        for k in ['beanbag','psea']: await buy(k)
        ck('coins',await J("__dbg.COINS")==370,await J("[__dbg.COINS,localStorage.getItem('coins'),localStorage.getItem('spent')]"))
        L=W2(sd*(7.5+1.6),-4.4);await go(L[0]+.0,L[1]);await pg.wait_for_timeout(700);await shot('boxes');print('btn',await pg.inner_text('#dcBtn'))
        for i in range(2):
            await go(*L);await pg.click('#dcBtn');await pg.wait_for_timeout(500);ck('carry',await J("!!__dbg.W.carry"))
            if i==0: await shot('carry')
            v=await J("(()=>{const D=__dbg.DISP.cargovan;return [D.x+Math.sin(D.h)*3.5,D.z+Math.cos(D.h)*3.5]})()");await go(*v);ck('load btn','Load' in await pg.inner_text('#dcBtn'),await pg.inner_text('#dcBtn'));await pg.click('#dcBtn');await pg.wait_for_timeout(500)
        ck('loaded',await J("__dbg.DECO.L.every(q=>q.s==='truck'&&q.v==='cargovan')"));e=W2(sd*11.4,-7);await cam((e[0],F['y']+3.4,e[1]),(*[W2(sd*12,2)[0]],F['y']+1,W2(sd*12,2)[1]));await shot('van');await J("window.__camv=null")
        await pg.click('#carBtn');await pg.wait_for_timeout(1500);ck('driving',await J("__dbg.CAR.id")=='cargovan',await J("JSON.stringify(__dbg.S.focus)"));await shot('drive')
        await J("(()=>{const h=__dbg.homes[1],C=__dbg.CAR;C.x=h.park.x;C.z=h.park.z;C.h=h.park.h;C.v=0;})()");await pg.wait_for_timeout(1500);await pg.click('#outBtn');await pg.wait_for_timeout(1000);ck('out',await J("__dbg.W.on"))
        async def unload():
            r=await J("(()=>{const C=__dbg.CAR;return [C.x+Math.sin(C.h)*3.3,C.z+Math.cos(C.h)*3.3]})()");await go(*r);print('ST',r,await J("JSON.stringify([__dbg.W.x,__dbg.W.z,__dbg.W.y,__dbg.W.on,__dbg.W.swim,__dbg.CAR.id,__dbg.CAR.x,__dbg.CAR.z,__dbg.CAR.y,!!__dbg.W.inside,__dbg.W.fading,__dbg.DECO.L,__dbg.HF.on])"));await pg.screenshot(path='F_dbg.png');await pg.click('#dcBtn');await pg.wait_for_timeout(500);ck('box out',await J("!!__dbg.W.carry"))
            await J("__dbg.enterInside(__dbg.DOORS.find(d=>d.I.key==='home'&&d.slot===1))");await pg.wait_for_timeout(1800)
        await unload();await shot('home_box');x,z=await J("[__dbg.INTS[0].x,__dbg.INTS[0].z]")
        async def h(px,pz,hh=0): await go(x+px,z+pz,hh)
        print('btn',await pg.inner_text('#dcBtn'));await pg.click('#dcBtn');await pg.wait_for_timeout(500);await h(-1.5,1.0,0);await pg.wait_for_timeout(600);await shot('ghost');ok=await J("__dbg.DECO.pl.ok");k0=await J("__dbg.DECO.pl.k");await h(-6.2,-1.9,0);await pg.wait_for_timeout(400);print('bed spot ok?',k0,await J("__dbg.DECO.pl.ok"))
        await h(-1.5,1.0);await pg.click('#dcBtn2') if await pg.is_visible('#dcBtn2') else None;await pg.click('#dcBtn');await pg.wait_for_timeout(600);ck('placed',await J("__dbg.DECO.L.filter(q=>q.s==='home').length")==1)
        await pg.click('#exitBtn');await pg.wait_for_timeout(1500);await unload();await pg.click('#dcBtn');await pg.wait_for_timeout(400);await h(-1.5,1.4);await pg.click('#dcBtn');await pg.wait_for_timeout(600);ck('both placed',await J("__dbg.DECO.L.filter(q=>q.s==='home').length")==2,await J("JSON.stringify(__dbg.DECO.L)"))
        # give the rest directly and place it through the game's own functions
        await J("""(()=>{const A=[['tent',-3,3.6,.4],['trackrug',0.2,1.6,0],['starrug',-1.2,-2.2,0],['carbed',1.6,-2.6,0],['bigteddy',-3.2,-1.6,.6],['bigtank',-.4,-3.6,0],['jukebox',1.5,4.6,0],['balloons',-1.5,-3.9,0],['starlamp',2.3,.8,0],['palm',2.4,-4.2,0],['disco',0,1.4,0]];A.forEach(([k,x,z,r],i)=>__dbg.DECO.L.push({u:'t'+i,k,s:'home',x,z,r}));__dbg.DECO.L.push({u:'w1',k:'pspace',s:'home',w:1},{u:'w2',k:'pdino',s:'home',w:4},{u:'g',k:'lights',s:'home'},{u:'p1',k:'wstars',s:'away'},{u:'p2',k:'wblue',s:'away'},{u:'f1',k:'fcheck',s:'away'});__dbg.dcShow();})()""");await h(-3.8,.6);await pg.wait_for_timeout(1500);await shot('full');print('calls',await J("[__dbg.renderer.info.render.calls,__dbg.renderer.info.render.triangles]"))
        await J("__dbg.dcStart('p2');__dbg.dcStart('f1')");await J("__dbg.DECO.party=true");await pg.wait_for_timeout(1500);await shot('party')
        await J("__dbg.DECO.party=false;__dbg.dcStart('p1')");await J(f"window.__camv=[{x}-1,3.4,{z}+5.4,{x}-.6,1,{z}-3]");await pg.wait_for_timeout(1200);await shot('close');await J("window.__camv=null")
        bb=await J("__dbg.DECO.L.find(q=>q.k==='beanbag')");await h(bb['x']+1.1,bb['z']);print('near',await pg.inner_text('#dcBtn'),'|',await pg.inner_text('#dcBtn2'));await pg.click('#dcBtn');await pg.wait_for_timeout(1500);await shot('sit');await pg.click('#hfBtn');await pg.wait_for_timeout(500);ck('stood up',await J("!__dbg.W.hfs"))
        await h(-3.8,.6);await pg.wait_for_timeout(400);print('decorate visible',await pg.is_visible('#dcBtn3'));await J("document.querySelector('#dcBtn3').click()");await pg.wait_for_timeout(1500);await shot('panel');await pg.click('#dcoX')
        await pg.click('#exitBtn');await pg.wait_for_timeout(2000)
        sol=await J("__dbg.DECO.sol.length");ck('solids cleared',sol==0,sol)
        for k in ['pk','tx','pp']:
            c0=await J("__dbg.COINS");await J(f"__dbg.misStart('{k}')");await pg.wait_for_timeout(500);m=await J("(()=>{const M=__dbg.MS;return M&&[M.x,M.z,M.B.x,M.B.z,M.B.n]})()");print(k,m)
            if k=='tx':
                await J("(()=>{const D=__dbg.DISP.storetruck;const W=__dbg.W;W.x=D.x+Math.cos(D.h)*2;W.z=D.z-Math.sin(D.h)*2;})()");await pg.wait_for_timeout(900);await pg.click('#carBtn');await pg.wait_for_timeout(900);await J(f"(()=>{{const C=__dbg.CAR;C.x={m[0]}+3;C.z={m[1]};C.v=0}})()")
            else:
                if await J('__dbg.CAR.on'): await pg.click('#outBtn');await pg.wait_for_timeout(900)
                await go(m[0]+1.2,m[1])
            await pg.wait_for_timeout(1200);await shot('m_'+k);t1=await pg.inner_text('#erBtn');await pg.click('#erBtn');await pg.wait_for_timeout(900)
            if k=='tx': await J(f"(()=>{{const C=__dbg.CAR;C.x={m[2]};C.z={m[3]};C.v=0}})()")
            else: await go(m[2]+1.5,m[3])
            await pg.wait_for_timeout(1500);await shot('m2_'+k);t2=await pg.inner_text('#erBtn');await pg.click('#erBtn');await pg.wait_for_timeout(1500);c1=await J("__dbg.COINS");ck('mission '+k,c1-c0>=15 and await J("!__dbg.MS"),(t1,t2,c1-c0))
        await pg.reload();await pg.wait_for_function('BOOT.ready',timeout=180000);ck('saved',await J("__dbg.DECO.L.length")==19,await J("[__dbg.DECO.L.length,__dbg.COINS]"))
        ck('no errors',not errs,errs[:5]);print('FAILED' if bad else 'ALL OK',bad);await b.close()
        for s,(a,e) in {'A':(0,12),'B':(12,30)}.items():
            q=shots[a:e];w,hh=(512,350) if VW[0]>VW[1] else (260,506);n=3 if VW[0]>VW[1] else 6
            I=Image.new('RGB',(w*n,hh*math.ceil(len(q)/n)))
            for i,f in enumerate(q): I.paste(Image.open(f'F_{f}.png').resize((w,hh)),((i%n)*w,(i//n)*hh))
            I.save(f'F_sheet{s}_{VW[0]}.png');print(s,q)
asyncio.run(main())
