import asyncio,json
from playwright.async_api import async_playwright
src=open('full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']);pg=await (await b.new_context(viewport={'width':1024,'height':768},has_touch=True)).new_page();errs=[]
        pg.on('pageerror',lambda x:errs.append(str(x)))
        await ns['prep'](pg);await pg.goto(ns['BASE']+'#debug');await pg.evaluate("localStorage.clear()");await pg.reload();await pg.wait_for_function('BOOT.ready',timeout=180000)
        await pg.fill('#pName','Leo');await pg.click('#w1Form button[type=submit]');await pg.click('#gSeg button[data-g=b]');await pg.click('#w2Next');await pg.click('#w2Next');await pg.click('#mapC .on');await pg.click('#wSolo');await pg.click('#wzMap .hb[data-s="1"]');await pg.wait_for_timeout(2500)
        J=pg.evaluate;await J("__dbg.setTod(\"day\",true)")
        sp=await J("(()=>{const d=__dbg,A=d.ARCADE,R=d.ROCKET;return {home:[d.W.x,d.W.z],centre:[0,24],arcade:[A.x+6,A.z+10],rocket:[R.board.x,R.board.z],site:[60,-150]}})()")
        for k,(x,z) in sp.items():
            await J(f"(()=>{{const W=__dbg.W;W.x={x};W.z={z};W.y=6;}})()");await pg.wait_for_timeout(3500)
            r=await J("""(()=>{const R=__dbg.renderer,i=R.info.render,sc=__dbg.scene;const m=new Map();let vis=0;
             const fr=new THREE.Frustum().setFromProjectionMatrix(new THREE.Matrix4().multiplyMatrices(__dbg.camera.projectionMatrix,__dbg.camera.matrixWorldInverse));
             sc&&sc.children.forEach((c,ix)=>{let n=0,t=0;c.traverseVisible(o=>{if((o.isMesh||o.isPoints||o.isSprite)&&(!o.frustumCulled||o.isSprite||fr.intersectsObject(o))){n+=Array.isArray(o.material)?o.material.length:1;const g=o.geometry;if(g&&o.isMesh)t+=(g.index?g.index.count:g.attributes.position.count)/3;}});if(n)m.set(ix+':'+c.type+':'+((c.userData.es||[])[1]||c.name||'')+'@'+Math.round(c.position.x)+','+Math.round(c.position.z),[n,Math.round(t)]);});
             return {calls:i.calls,tris:i.triangles,top:[...m.entries()].sort((a,b)=>b[1][0]-a[1][0]).slice(0,14),topT:[...m.entries()].sort((a,b)=>b[1][1]-a[1][1]).slice(0,6)}})()""")
            print(k,r['calls'],r['tris']);print('  ',r['top']);print('  T',r['topT'])
        print(errs);await b.close()
asyncio.run(main())
