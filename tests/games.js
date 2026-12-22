const src=require('fs').readFileSync(__dirname+'/../index.html','utf8');const i=src.indexOf('const rr=(x,X,Y');const j=src.indexOf('function arcPrizes');
const store={get:()=>'',set:()=>{}};const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));const tone=()=>{},esSay=()=>{},arcHud=()=>{};const ARC={k:{}};const AW=360,AH=640;
eval(src.slice(i,j).replace('const ARC_GAMES=','globalThis.ARC_GAMES='));
for(const id of['blocks','shoot','race']){const g=ARC_GAMES[id]();g.score=0;g.t=0;let n=0;const ctx=new Proxy({},{get:(t,k)=>k==='createLinearGradient'?()=>({addColorStop(){}}):k==='measureText'?()=>({width:1}):()=>{}, set:()=>true});
 while(!g.over&&n<20000){if(id==='blocks'){ARC.k.d=true;if(n%7==0)g.press(['l','r','rot'][n%3]);}g.t+=.016;g.step(.016);if(n%10==0)g.draw(ctx);n++;}
 console.log(id,'over',g.over,'win',!!g.win,'score',g.score,'t',g.t.toFixed(1),id==='blocks'?'lines '+g.lines:'');}
