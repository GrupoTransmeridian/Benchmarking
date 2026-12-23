const sl=ms=>new Promise(r=>setTimeout(r,ms));await sl(2500);window.scrollTo(0,0);await sl(800);
const M={enero:1,febrero:2,marzo:3,abril:4,mayo:5,junio:6,julio:7,agosto:8,septiembre:9,setiembre:9,octubre:10,noviembre:11,diciembre:12};
const seen=new Map();let stop=false;
const cl=h=>{if(/photo/.test(h)){const f=(h.match(/fbid=(\d+)/)||[])[1];return f?'photo/?fbid='+f:''}return h.split('?')[0]};
for(let i=0;i<45&&!stop;i++){
 for(const a of document.querySelectorAll('[aria-posinset]')){
  const k=a.getAttribute('aria-posinset');if(seen.has(k))continue;
  const t=a.innerText.replace(/\s+/g,' ');const m=t.match(/(\d{1,2}) de (\w+) de (\d{4}) a las (\d{1,2}:\d{2})\s*([ap])/);if(!m)continue;
  const as=[...a.querySelectorAll('a')];for(const x of as){for(const ev of ['pointerover','mouseover','mouseenter','focus']){x.dispatchEvent(new (ev.startsWith('pointer')?PointerEvent:(ev=='focus'?FocusEvent:MouseEvent))(ev,{bubbles:true}))}}
  await sl(700);
  const h=[...new Set(as.map(x=>x.getAttribute('href')||'').filter(h=>/pfbid|\/reel\/|\/videos\/|photo|\/posts\//.test(h)).map(cl).filter(Boolean))][0]||'';
  const d=m[3]+'-'+String(M[m[2]]).padStart(2,'0')+'-'+m[1].padStart(2,'0');
  const body=t.slice(t.indexOf(m[0])+m[0].length).replace(/(\S\u034f ?)+/g,'').replace(/^\S*m\b/,'').replace(/^[\s·͏]*/,'').slice(0,55);
  const pin=/Destacad|Fijad/.test(t.slice(0,80));
  seen.set(k,d+' '+m[4]+m[5]+'|'+(pin?'PIN ':'')+(a.querySelector('video')?'VID ':'')+'|'+h.replace('https://www.facebook.com/','')+'|'+body);
 }
 {const ks=[...seen.entries()].map(([k,v])=>[+k,v]);const olds=ks.filter(([k,v])=>v<DESDE&&!/PIN/.test(v)).map(x=>x[0]).sort((a,b)=>a-b);if(olds.length>=1){const lim=olds[0];let ok=true;for(let j=1;j<lim;j++)if(!seen.has(String(j)))ok=false;if(ok)stop=true;}}window.scrollBy(0,800);await sl(1400);
}
const fol=(document.body.innerText.match(/(\d[\d.,]*\s*(?:mill\.|mil|M|K)?)\s*(?:seguidores|followers)/)||[])[1];
window.__fb=[...seen.values()];
(fol+'\n'+window.__fb.filter(x=>x>=DESDE&&x.slice(0,10)<=HASTA).join('\n')+'\nALL:'+window.__fb.map(x=>x.slice(5,10)).join(',')).slice(0,995)
