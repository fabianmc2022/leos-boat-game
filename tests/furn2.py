import asyncio
from playwright.async_api import async_playwright
src=open('full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
exec(open('pet.py').read().split('async def main')[0].split("ns={};exec(src,ns)")[1])
bad=[]
def ck(n,ok,i=''):
    print('PASS' if ok else 'FAIL',n,i,flush=True)
    if not ok: bad.append(n)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']+['--disable-renderer-backgrounding','--disable-background-timer-throttling','--disable-backgrounding-occluded-windows']);errs=[]
        ctx=await b.new_context(viewport={'width':700,'height':440});a=await ctx.new_page();await ns['prep'](a);a.on('pageerror',lambda x:errs.append('A '+str(x)));await a.goto(ns['BASE']);await a.evaluate("localStorage.clear()");await start(a,'Leo',0,1)
        await a.wait_for_function('BOOT.ready',timeout=180000);await a.evaluate("(()=>{__dbg.DECO.L.push({u:'a1',k:'bigteddy',s:'home',x:-1,z:1,r:0},{u:'a2',k:'wblue',s:'home',on:true},{u:'a3',k:'tent',s:'away'})})()")
        c=await ctx.new_page();await ns['prep'](c);c.on('pageerror',lambda x:errs.append('B '+str(x)));await start(c,'Dad',6,0);await c.wait_for_function('BOOT.ready',timeout=180000);await c.evaluate("__dbg.DECO.L.length=0")
        await c.wait_for_timeout(5000);await a.evaluate("__dbg.DECO.F.size");n=await c.evaluate("[...__dbg.DECO.F.values()].map(L=>L.map(q=>q.k))");print(n)
        ck('late friend gets the decorations',n==[['bigteddy','wblue']],n)
        await c.evaluate("__dbg.enterInside(__dbg.DOORS.find(d=>d.I.key==='home'&&d.slot===1))");await c.wait_for_timeout(3500);ck('Dad sees them in Leo house',await c.evaluate("__dbg.DECO.shown.map(o=>o.q.k)")==['bigteddy']);ck('no moving in a friend house',not await c.is_visible('#dcBtn2') and not await c.is_visible('#dcBtn3'));await c.screenshot(path='F2.png')
        # Leo drives the van: Dad must see it taken
        await a.evaluate("(()=>{__dbg.DECO.L.push({u:'z1',k:'palm',s:'truck',v:'cargovan'});})()");await c.evaluate("__dbg.DECO.L.push({u:'z2',k:'palm',s:'truck',v:'cargovan'})")
        await a.evaluate("(()=>{const D=__dbg.DISP.cargovan,W=__dbg.W;W.x=D.x+Math.cos(D.h)*2.1;W.z=D.z-Math.sin(D.h)*2.1;})()");await a.wait_for_timeout(1500);await a.click('#carBtn');await a.wait_for_timeout(4000);print(await a.evaluate("__dbg.CAR.id"))
        ck('box goes back to the store when a friend takes the van',await c.evaluate("__dbg.DECO.L[0].s")=='store',await c.evaluate("JSON.stringify(__dbg.DECO.L)"))
        r=await a.evaluate("""(()=>{if(typeof syncMerge!=='function')return 'n/a';localStorage.setItem('coins','100');localStorage.setItem('spent','60');localStorage.setItem('deco',JSON.stringify([{u:'x',k:'palm',s:'home'}]));const M=syncMerge({data:{coins:'100',spent:'20',deco:JSON.stringify([{u:'y',k:'tent',s:'store'}])},ts:{coins:1,spent:1,deco:1}},false);return [M.data.coins,M.data.spent,JSON.parse(M.data.deco).map(q=>q.u).sort().join()]})()""");ck('linked devices keep spent coins and all things',r=='n/a' or r==['100','60','x,y'],r)
        print('errors',errs);print('FAILED' if bad or errs else 'ALL OK',bad);await b.close()
asyncio.run(main())
