window.supabase={createClient(){const bc=new BroadcastChannel('mock');const chans=[];
 const W=JSON.parse(localStorage.getItem('mockW')||'null')||[{id:'w1',name:'Leo Ocean'},{id:'w2',name:'Full Bay'}];
 const seats=JSON.parse(localStorage.getItem('mockS')||'null')||{w2:[['x1',0,0],['x2',1,1],['x3',2,2],['x4',3,3]]};
 const save=()=>{localStorage.setItem('mockW',JSON.stringify(W));localStorage.setItem('mockS',JSON.stringify(seats));};
 bc.onmessage=e=>{for(const c of chans)c._in(e.data);};
 const rd=()=>{const w2=JSON.parse(localStorage.getItem('mockW')||'null');if(w2){W.length=0;W.push(...w2);}const s2=JSON.parse(localStorage.getItem('mockS')||'null');if(s2){for(const k in seats)delete seats[k];Object.assign(seats,s2);}};
 return{rpc:async(fn,a)=>{rd();
  if(fn==='list_worlds'){fn='list_worlds_map';a={p_map:'islands'};}if(fn==='create_world'){fn='create_world_map';a.p_map='islands';}
  if(fn==='list_worlds_map')return{data:W.filter(w=>(w.map||'islands')===a.p_map).map(w=>({id:w.id,name:w.name,players:(seats[w.id]||[]).length,colors:(seats[w.id]||[]).map(x=>x[1])})),error:null};
  if(fn==='create_world_map'){if(W.some(w=>w.name.toLowerCase()===a.p_name.toLowerCase()))return{data:null,error:{message:'taken'}};const w={id:'w'+Date.now(),name:a.p_name,map:a.p_map};W.unshift(w);save();return{data:[w],error:null};}
  if(fn==='join_world'){for(const k in seats)seats[k]=seats[k].filter(x=>x[0]!==a.p_token);const L=seats[a.p_world]=seats[a.p_world]||[];const taken=L.map(x=>x[1]),lk=(W.find(w=>w.id===a.p_world)||{}).map==='lake',MX=lk?8:4,NS=lk?11:4;
   if(L.length>=MX)return{data:[{ok:false,reason:'full',colors:taken}],error:null};if(taken.includes(a.p_color))return{data:[{ok:false,reason:'color',colors:taken}],error:null};const used=L.map(x=>x[2]);let sl=(a.p_slot>=0&&a.p_slot<NS&&!used.includes(a.p_slot))?a.p_slot:[...Array(NS).keys()].find(q=>!used.includes(q));L.push([a.p_token,a.p_color,sl]);save();return{data:[{ok:true,reason:'',colors:taken,slot:sl}],error:null};}
  if(fn==='move_home'){for(const k in seats){const L=seats[k],me=L.find(x=>x[0]===a.p_token);if(me){if(L.some(x=>x[0]!==a.p_token&&x[2]===a.p_slot))return{data:false,error:null};me[2]=a.p_slot;save();return{data:true,error:null};}}return{data:false,error:null};}
  if(fn==='new_progress'||fn==='get_progress'||fn==='save_progress'){if(!window.__prog)return{data:null,error:{message:'offline'}};const r=JSON.parse(await window.__prog(fn,JSON.stringify(a||{})));return{data:r,error:null};}
  if(fn==='heartbeat_world')return{data:true,error:null};
  if(fn==='leave_world'){for(const k in seats)seats[k]=seats[k].filter(x=>x[0]!==a.p_token);save();return{data:null,error:null};}
  return{data:null,error:{message:'unknown'}};},
 channel(name,opts){const key=opts.config.presence.key;const h={};const pres={};const c={_in(d){if(d.ch!==name)return;if(d.t==='b')(h['b:'+d.e]||[]).forEach(f=>f({payload:d.p}));if(d.t==='pj'){pres[d.k]=[d.pl||{}];if(!d.r)bc.postMessage({ch:name,t:'pj',k:key,r:1,pl:c._pl});(h.sync||[]).forEach(f=>f());}if(d.t==='pl'){delete pres[d.k];(h.sync||[]).forEach(f=>f());}},
  on(type,f,cb){const k=type==='broadcast'?'b:'+f.event:f.event;h[k]=(h[k]||[]).concat(cb);return c;},
  subscribe(cb){chans.push(c);pres[key]=[{}];setTimeout(()=>{cb('SUBSCRIBED');(h.sync||[]).forEach(f=>f());},50);return c;},
  _pl:{},track:async(pl)=>{c._pl=pl;pres[key]=[pl];bc.postMessage({ch:name,t:'pj',k:key,pl});(h.sync||[]).forEach(f=>f());},send(m){bc.postMessage({ch:name,t:'b',e:m.event,p:m.payload});},presenceState:()=>pres,_leave(){bc.postMessage({ch:name,t:'pl',k:key});}};return c;},
 removeChannel(c){c._leave();}};}};
