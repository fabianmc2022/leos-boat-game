import asyncio,json
exec(open('lkt.py').read().split("async def main")[0].replace("VIEWS=json.loads(sys.argv[1])","VIEWS=[]"))
bad=[]
def ck(n,ok,i=''):
    print('PASS' if ok else 'FAIL',n,i,flush=True)
    if not ok:bad.append(n)
async def go3(pg,name,col):
    await pg.goto(ns['BASE']+'#debug');await pg.reload();await pg.wait_for_function('window.BOOT&&!BOOT.big',timeout=150000);await pg.fill('#pName',name);await pg.click(f'.sw[data-c="{col}"]');await pg.click('#w1Form button[type=submit]');await pg.click('#gSeg button[data-g=b]');await pg.click('#w2Next');await pg.click('#w2Next');await pg.click('#mapC button[data-m=lake]');await pg.wait_for_timeout(400)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']+['--disable-renderer-backgrounding','--disable-background-timer-throttling','--disable-backgrounding-occluded-windows']);ctx=await b.new_context(viewport={'width':390,'height':760});errs=[]
        a=await ctx.new_page();a.on('pageerror',lambda x:errs.append('A '+str(x)[:300]));await ns['prep'](a);await a.goto(ns['BASE']+'#debug');await a.evaluate("localStorage.clear();localStorage.setItem('quality','low');localStorage.setItem('homeSlot','2')");await a.reload();await a.wait_for_function('window.BOOT&&!BOOT.big',timeout=150000)
        # starts on islands; choosing the lake reloads and carries on
        await a.fill('#pName','Leo');await a.click('.sw[data-c="0"]');await a.click('#w1Form button[type=submit]');await a.click('#gSeg button[data-g=b]');await a.click('#w2Next');await a.click('#w2Next');await a.wait_for_timeout(400);await a.screenshot(path='N_map.png');ck('starts on islands',await a.evaluate("!__dbg.LK"))
        await a.click('#mapC button[data-m=lake]');await a.wait_for_timeout(1500);await a.wait_for_function('window.BOOT&&!BOOT.big&&window.__dbg&&__dbg.LK',timeout=150000);await a.wait_for_timeout(700);ck('lake loads at the play step',await a.evaluate("__dbg.WZ.step")==3);ck('islands worlds hidden',await a.locator('.wr:not(.new)').count()==0)
        await a.evaluate("document.querySelector('#wOther').click()");await a.click('#wNew');await a.fill('#wName','Lake Pals');await a.click('#wCreate');await a.wait_for_timeout(1800);await a.screenshot(path='N_lot.png');n=await a.locator('#wzMap .hb').count();ck('11 lots to pick',n==11,n);await a.click('#wzMap .hb[data-s="1"]');await a.wait_for_function('BOOT.ready&&__dbg.S.started',timeout=150000);await a.wait_for_timeout(1500);await a.screenshot(path='N_home.png');ck('island home not changed',await a.evaluate("localStorage.homeSlot+localStorage.homeSlotL")=='21')
        await a.set_viewport_size({'width':240,'height':200})
        c=await ctx.new_page();c.on('pageerror',lambda x:errs.append('B '+str(x)[:300]));await ns['prep'](c);await go3(c,'Dad',6);await c.evaluate("document.querySelector('#wOther').click()");await c.locator('.wr',has_text='Lake Pals').click();await c.wait_for_timeout(1500);await c.screenshot(path='N_lot2.png');ck('Leo lot is taken',await c.locator('.hb.taken').count()==1);await c.click('#wzMap .hb[data-s="10"]');await c.wait_for_function('BOOT.ready&&__dbg.S.started',timeout=150000);await c.wait_for_timeout(3000)
        q="__dbg.homes.filter(h=>!h.empty&&!h.nb).map(h=>h.slot).join()";r=[await a.evaluate(q),await c.evaluate(q)];ck('both see both houses',r==['1,10','1,10'],r)
        await c.evaluate("(()=>{const h=__dbg.homes[1],W=__dbg.W;W.x=h.x+h.land.ux*14+3;W.z=h.z+h.land.uz*14+3;W.y=3;})()");await c.wait_for_timeout(2500);r=await a.evaluate("[...__dbg.NET.peers.values()].map(p=>[Math.round(p.wx-__dbg.homes[1].x),Math.round(p.wz-__dbg.homes[1].z),p.root.visible])");ck('Dad seen by Leo house',abs(r[0][0])<25 and abs(r[0][1])<25 and r[0][2],r)
        await c.evaluate("document.querySelector('#homeBtn').onclick()");await c.wait_for_timeout(500);await c.click('#hpMap .hb[data-s="4"]');await c.wait_for_timeout(4000);r=[await a.evaluate(q),await c.evaluate(q)];ck('move to a free lot',r==['1,4','1,4'],r)
        # eight fit, the ninth does not (server rules, stand-in)
        print(errs);print('FAILED' if bad or errs else 'ALL OK',bad);await b.close()
        from PIL import Image
        I=Image.new('RGB',(1560,760))
        for i,f in enumerate(['map','lot','home','lot2']):I.paste(Image.open(f'N_{f}.png').convert('RGB').resize((390,760)),(i*390,0))
        I.save('N.png')
asyncio.run(main())
