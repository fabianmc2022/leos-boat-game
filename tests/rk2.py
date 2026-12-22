import asyncio
from playwright.async_api import async_playwright
src=open('full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
exec(open('pet.py').read().split('async def main')[0].split("ns={};exec(src,ns)")[1])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']+['--disable-renderer-backgrounding','--disable-background-timer-throttling','--disable-backgrounding-occluded-windows']);ctx=await b.new_context(viewport={'width':700,'height':440})
        errs=[]
        a=await ctx.new_page();await ns['prep'](a);a.on('pageerror',lambda x:errs.append('A '+str(x)));await a.goto(ns['BASE']);await a.evaluate('localStorage.clear()')
        await start(a,'Leo',0,1)
        c=await ctx.new_page();await ns['prep'](c);c.on('pageerror',lambda x:errs.append('B '+str(x)));await start(c,'Dad',6,0)
        R=await a.evaluate("(()=>{const R=__dbg.ROCKET;return [R.suit.x,R.suit.z,R.board.x,R.board.z]})()")
        await a.evaluate(f"(()=>{{const W=__dbg.W;W.x={R[0]};W.z={R[1]};}})()");await c.evaluate(f"(()=>{{const W=__dbg.W;W.x={R[2]+3};W.z={R[3]+3};}})()")
        await a.wait_for_timeout(1500);await a.click('#rkBtn');await a.evaluate(f"(()=>{{const W=__dbg.W;W.x={R[2]};W.z={R[3]};}})()");await a.wait_for_timeout(5000)
        print('A btn',await a.text_content('#rkBtn'));await a.click('#rkBtn');await a.wait_for_timeout(600);await a.click('#rkList button[data-m=apollo]');await a.wait_for_timeout(1500)
        print('B ask',await c.is_visible('#askCard'),await c.text_content('#askTx'));await c.screenshot(path='rk2_ask.png')
        await c.click('#askYes');await a.wait_for_timeout(3000);print('B model',await c.evaluate('__dbg.ROCKET.mid'));await c.screenshot(path='rk2_countB.png')
        print('A ph',await a.evaluate("[__dbg.ROCKET.ph,__dbg.ROCKET.crew]"),'B ph',await c.evaluate("[__dbg.ROCKET.ph,__dbg.ROCKET.seat,document.body.className]"))
        print('A sees B hidden',await a.evaluate("(()=>{const p=[...__dbg.NET.peers.values()][0];return [p.rk,p.wk&&p.wk.visible]})()"))
        await a.wait_for_function("!__dbg.ROCKET.ph&&__dbg.MOON.on",timeout=300000);await c.wait_for_function("!__dbg.ROCKET.ph&&__dbg.MOON.on",timeout=300000);await a.wait_for_timeout(3000)
        print('A',await a.evaluate("[__dbg.W.x.toFixed(1),__dbg.W.z.toFixed(1)]"),'B',await c.evaluate("[__dbg.W.x.toFixed(1),__dbg.W.z.toFixed(1)]"))
        print('A sees B',await a.evaluate("(()=>{const p=[...__dbg.NET.peers.values()][0];return [p.rk,p.wk&&p.wk.visible,p.wx&&p.wx.toFixed(1)]})()"))
        await a.screenshot(path='rk2_moonA.png');await c.screenshot(path='rk2_moonB.png')
        # fly home together, B declines this time
        await a.evaluate("(()=>{const W=__dbg.W,P=__dbg.MOONW.pad;W.x=P.x+5;W.z=P.z;})()");await a.wait_for_timeout(1500);await a.click('#rkBtn');await a.wait_for_timeout(1500)
        print('B ask2',await c.text_content('#askTx'));await c.click('#askNo');await a.wait_for_timeout(3000)
        print('A ph',await a.evaluate("__dbg.ROCKET.ph"),'B ph',await c.evaluate("[__dbg.ROCKET.ph,__dbg.MOON.on]"))
        print('errors',errs);await b.close()
asyncio.run(main())
