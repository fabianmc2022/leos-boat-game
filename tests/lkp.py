import asyncio,json
exec(open('lkt.py').read().split("async def main")[0].replace("VIEWS=json.loads(sys.argv[1])","VIEWS=[]"))
bad=[]
def ck(n,ok,i=''):
    print('PASS' if ok else 'FAIL',n,i,flush=True)
    if not ok:bad.append(n)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS']);pg=await (await b.new_context(viewport={'width':500,'height':320})).new_page();errs=[];pg.on('pageerror',lambda x:errs.append(str(x)[:300]))
        await ns['prep'](pg);await pg.goto(ns['BASE']+'#debug');await pg.evaluate("localStorage.clear();localStorage.setItem('map','lake');localStorage.setItem('quality','low')");await pg.reload();await pg.wait_for_function('window.BOOT&&BOOT.ready',timeout=150000);await solo(pg,0);J=pg.evaluate
        r=await J("""()=>{const D=__dbg,out=[];D.LK.roads.forEach((Q,qi)=>{const pts=[];Q.parts.forEach(P=>pts.push(...P));let py=null,pp=null;for(let i=0;i<pts.length-1;i++){const a=pts[i],b=pts[i+1],n=Math.max(1,Math.ceil(Math.hypot(b[0]-a[0],b[1]-a[1]))),l=Math.hypot(b[0]-a[0],b[1]-a[1])||1;for(let k=0;k<n;k++)for(const o of[-2.6,0,2.6]){const x=a[0]+(b[0]-a[0])*k/n-(b[1]-a[1])/l*o,z=a[1]+(b[1]-a[1])*k/n+(b[0]-a[0])/l*o;if(Math.abs(x)>505&&qi===1)continue;if(D.LX.veh.some(v=>Math.hypot(v.sol.x-x,v.sol.z-z)<9))continue;const g=D.groundAt(x,z),bl=D.blockedAt(x,z,1);if(!g||bl)out.push([qi,Math.round(x),Math.round(z),g?'blocked':'water']);if(o===0){if(g&&py!==null&&Math.abs(g.y-py)>.45)out.push([qi,Math.round(x),Math.round(z),'step '+(g.y-py).toFixed(2)]);py=g?g.y:null;}}}});return out;}""")
        ck('roads clear',len(r)==0,r[:14])
        r=await J("""()=>{const D=__dbg,o=[];D.homes.forEach(h=>{const L=h.land;for(let s=0;s<L.L+6;s++)for(const q of[-1.8,0,1.8]){const x=L.ax+L.vx*s-L.vz*q,z=L.az+L.vz*s+L.vx*q,g=D.groundAt(x,z);if(!g||D.blockedAt(x,z,.9))o.push([h.slot,s,q,g?'blocked':'water']);}if(!h.pad)o.push([h.slot,'no pad']);const sp=h.spot,w=D.LK.land(sp.x,sp.z);if(w>-5)o.push([h.slot,'dock shallow',w.toFixed(1)]);for(let s=5;s<42;s+=.5){const x=h.x+L.kx*s,z=h.z+L.kz*s;if(!D.groundAt(x,z,2)&&s<40)o.push([h.slot,'path gap',s]);}});return o;}""")
        ck('driveways, pads, docks',len(r)==0,r[:14])
        r=await J("""()=>{const D=__dbg,o=[],K=D.LK.river;for(const p of K.slice(2,-3)){const w=D.LK.land(p[0],p[1]);if(w>-6)o.push(['narrow',Math.round(p[0]),Math.round(p[1]),w.toFixed(1)]);}return o;}""");ck('river wide enough',len(r)==0,r[:8])
        # walk: from the door to the dock, off the end, swim, back to the beach
        await J("window.__sm=(K,ms)=>{}")
        r=await J("""async()=>{const D=__dbg,W=D.W,h=D.homes[0],L=h.land,log=[];const go=async(x,z,t)=>{const t0=performance.now();while(performance.now()-t0<t*1000){const dx=x-W.x,dz=z-W.z;if(Math.hypot(dx,dz)<1)return true;const a=Math.atan2(-dx,-dz)-W.camYaw;D.J.x=-Math.sin(a);D.J.y=-Math.cos(a);await new Promise(r=>setTimeout(r,30));}return false;};
          log.push(['to path',await go(h.x+L.ux*11,h.z+L.uz*11,12)]);log.push(['to dock',await go(h.x+L.kx*36,h.z+L.kz*36,25)]);const y1=W.y;log.push(['off dock',await go(h.x+L.kx*50,h.z+L.kz*50,25),W.swim,y1.toFixed(1)]);log.push(['back',await go(h.x+L.ux*18-L.uz*20,h.z+L.uz*18+L.ux*20,45),W.swim,W.y.toFixed(1)]);D.J.x=D.J.y=0;return log;}""")
        ck('walk, swim, come back',all(q[1] for q in r) and r[2][2]==True and r[3][2]==False,r)
        # drive the ring road, a bridge and the beach with autopilot
        for car,path,nm in [('police',"[...D.LK.roads[2].p.slice().reverse().length?[]:[]]",'')][:0]: pass
        r=await J("""async()=>{const D=__dbg,C=D.CAR,out=[];const run=async(id,P,t)=>{D.W.x=P[0][0];D.W.z=P[0][1];D.carIn(id);await new Promise(r=>setTimeout(r,200));C.x=P[0][0];C.z=P[0][1];C.y=2;C.h=Math.atan2(-(P[1][0]-P[0][0]),-(P[1][1]-P[0][1]));C.fuel=100;let i=1,t0=performance.now(),bumps=0,pv=0,mx=0;while(i<P.length&&performance.now()-t0<t*1000){const dx=P[i][0]-C.x,dz=P[i][1]-C.z;if(Math.hypot(dx,dz)<7){i++;continue;}let a=Math.atan2(-dx,-dz)-C.h;a=Math.atan2(Math.sin(a),Math.cos(a));D.Sx.wheelA=Math.max(-150,Math.min(150,-a*260));D.Sx.gasP=Math.abs(a)<.5||C.v<4;if(pv>2&&C.v<0)bumps++;pv=C.v;mx=Math.max(mx,C.v);C.fuel=100;await new Promise(r=>setTimeout(r,16));}D.Sx.gasP=false;C.v=0;D.carOut();await new Promise(r=>setTimeout(r,300));return{i,n:P.length,bumps,at:[Math.round(C.x),Math.round(C.z)],mx:+mx.toFixed(1)};};
          const every=(P,k)=>P.filter((q,i)=>i%k===0||i===P.length-1);const R=D.LK.ring.map(q=>[q[0],q[1]]);
          out.push(['island to beach',await run('police',[[0,60],[0,100],[0,140],[0,200],[0,280],[0,360],[60,370],[200,370],[300,370]],70)]);
          out.push(['ring',await run('ambulance',[...R.slice(36),...R.slice(1,36)].filter((q,i)=>i%4===0),240)]);
          out.push(['beach over river',await run('firetruck',[[-60,370],[-200,370],[-300,370],[-420,370],[-500,370]],70)]);return out;}""")
        ck('driving',all(q[1]['i']==q[1]['n'] for q in r),r)
        r=await J("""async()=>{const D=__dbg,S=D.Sx,K=D.LK.river,P=[[-190,60],...K.filter((q,i)=>i%4===0),[-300,520]];const g0=D.W;document.querySelectorAll('.card')[0];S.hasBoat=true;S.b=S.b;D.W.on=false;D.me.visible=false;S.x=P[0][0];S.z=P[0][1];S.h=0;S.v=0;let i=1,t0=performance.now(),mxs=0;while(i<P.length&&performance.now()-t0<110000){const dx=P[i][0]-S.x,dz=P[i][1]-S.z;if(Math.hypot(dx,dz)<9){i++;continue;}let a=Math.atan2(-dx,-dz)-S.h;a=Math.atan2(Math.sin(a),Math.cos(a));S.wheelA=Math.max(-150,Math.min(150,-a*220));S.gasP=(Math.abs(a)<.7&&S.v<9)||S.v<3;S.b.fuel=100;await new Promise(r=>setTimeout(r,16));}S.gasP=false;const res=[i,P.length,Math.round(S.x),Math.round(S.z)];
          S.x=-200;S.z=505;S.h=Math.PI/2+1.6;S.v=0;return res;}""")
        ck('boat to the sea',r[0]==r[1],r)
        r=await J("""async()=>{const D=__dbg,S=D.Sx;S.x=-60;S.z=D.LK.coast(-60)+30;S.h=0;S.v=8;S.gasP=true;await new Promise(r=>setTimeout(r,6000));S.gasP=false;S.v=0;await new Promise(r=>setTimeout(r,900));const w=D.LK.land(S.x,S.z),n=D.nearShore();if(n)D.getOut();await new Promise(r=>setTimeout(r,1500));return[w,!!n,D.W.on,D.W.swim,D.W.y];}""");ck('land on the beach',r[1] and r[2] and not r[3],r)
        r=await J("""()=>{const D=__dbg,o={};for(const k of ['r','h','f','fp'])for(let i=0;i<30;i++){D.MS&&0;}return D.fireIsles.map(I=>[Math.round(I.x),Math.round(I.z),I.R|0]);}""");print('fire isles',r)
        print(errs);print('FAILED' if bad or errs else 'ALL OK',bad);await b.close()
asyncio.run(main())
