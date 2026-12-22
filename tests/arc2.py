import asyncio
from playwright.async_api import async_playwright
src=open('full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
exec(open('pet.py').read().split('async def main')[0].split("ns={};exec(src,ns)")[1])
bad=[]
def ck(n,ok,info=''):
    print('PASS' if ok else 'FAIL',n,info)
    if not ok: bad.append(n)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']+['--disable-renderer-backgrounding','--disable-background-timer-throttling','--disable-backgrounding-occluded-windows']);ctx=await b.new_context(viewport={'width':700,'height':440});errs=[]
        a=await ctx.new_page();await ns['prep'](a);a.on('pageerror',lambda x:errs.append('A '+str(x)));await a.goto(ns['BASE']);await a.evaluate('localStorage.clear()');await start(a,'Leo',0,1)
        c=await ctx.new_page();await ns['prep'](c);c.on('pageerror',lambda x:errs.append('B '+str(x)));await start(c,'Dad',6,0)
        for q in(a,c): await q.wait_for_function('BOOT.ready',timeout=180000)
        # both pages share one storage here, so start both from zero in memory
        for q in(a,c): await q.evaluate("(()=>{const A=__dbg.ARC;A.best={};A.tk=0;A.toys={};})()")
        C=await a.evaluate("__dbg.ARCADE.cabs.map(c=>[c.x,c.z])")
        await a.evaluate(f"(()=>{{const W=__dbg.W;W.x={C[0][0]};W.z={C[0][1]};}})()");await c.evaluate(f"(()=>{{const W=__dbg.W;W.x={C[1][0]};W.z={C[1][1]};}})()");await a.wait_for_timeout(3000)
        ck('see each other',await a.evaluate("[...__dbg.NET.peers.values()].length")==1)
        await a.click('#arcBtn');await a.wait_for_timeout(1500)
        now=await c.evaluate("[...__dbg.ARC.now.values()]");ck('Dad sees Leo playing',now==['shoot'],now)
        await a.evaluate("(()=>{const g=__dbg.ARC.g;g.score=640;g.step=()=>{g.over=true;};})()");await a.wait_for_timeout(2500)
        hs=await c.evaluate("__dbg.ARC.hs.shoot");ck('Dad gets Leo score',hs==[{'n':'Leo','s':640}],hs)
        await c.click('#arcBtn');await c.wait_for_timeout(1500);nb=await a.evaluate("[...__dbg.ARC.now.values()]");ck('Leo sees Dad playing',nb==['race'],nb)
        await a.click('#arcQuit');await a.wait_for_timeout(1500);n2=await c.evaluate("[...__dbg.ARC.now.values()]");ck('Leo cleared after exit',n2==[],n2)
        await c.evaluate("(()=>{const g=__dbg.ARC.g;g.score=900;g.step=()=>{g.over=true;};})()");await c.wait_for_timeout(2500);h2=await a.evaluate("__dbg.ARC.hs.race");ck('Leo gets Dad score',h2==[{'n':'Dad','s':900}],h2)
        # a friend who closes the game mid-play must not stay on the board
        await c.click('#arcAgain');await c.wait_for_timeout(1200);await c.evaluate('__dbg.NET.ch._leave()');await c.goto('about:blank');await a.wait_for_timeout(6000);await c.close()
        n3=await a.evaluate("[[...__dbg.ARC.now.keys()].length,__dbg.NET.peers.size]");ck('left friend removed',n3[0]==0,n3)
        # a friend who joins later should see scores already on the board
        d=await ctx.new_page();await ns['prep'](d);d.on('pageerror',lambda x:errs.append('D '+str(x)));await start(d,'Mom',3,2);await d.wait_for_function('BOOT.ready',timeout=180000);await d.evaluate("__dbg.ARC.best={}");await d.wait_for_timeout(5000)
        h3=await d.evaluate("[__dbg.ARC.hs.shoot,__dbg.ARC.hs.race]");ck('late friend sees board',{'n':'Leo','s':640} in h3[0] and {'n':'Dad','s':900} in h3[1],h3)
        print('errors',errs);print('FAILED' if bad or errs else 'ALL OK',bad);await b.close()
asyncio.run(main())
