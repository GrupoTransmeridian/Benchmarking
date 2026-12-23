const sl=ms=>new Promise(r=>setTimeout(r,ms));await sl(2500);
const els=[...document.querySelectorAll('*')].filter(e=>/^Ordenar por/.test((e.innerText||'').trim())&&e.innerText.length<40);
if(els.length){els[els.length-1].click();await sl(900);const opt=[...document.querySelectorAll('*')].filter(e=>(e.innerText||'').trim()==='Recientes');if(opt.length)opt[opt.length-1].click();await sl(3500);}
let sc=[...document.querySelectorAll('*')].filter(e=>e.scrollHeight>e.clientHeight+200&&/(auto|scroll)/.test(getComputedStyle(e).overflowY)).sort((a,b)=>b.scrollHeight-a.scrollHeight)[0]||document.scrollingElement;
const START=Date.parse(DESDE+'T05:00Z'),END=Date.parse(HASTA+'T05:00Z')+864e5;
const hsF=()=>[...document.querySelectorAll('h2,h3,span,div')].filter(e=>e.childElementCount===0&&(e.innerText||'').trim()==='Publicación en el feed');
function urns(root){const found=new Set();for(const el of [root,...root.querySelectorAll('*')]){const k=Object.keys(el).find(k=>k.startsWith('__reactProps'));if(!k)continue;for(const v of Object.values(el[k])){let s=null;if(typeof v==='string')s=v;else if(v&&typeof v==='object'&&!v.$$typeof){try{s=JSON.stringify(v)}catch(e){}}if(s){const m=s.match(/urn:li:(?:activity|ugcPost|share):\d{19}/g);if(m)m.forEach(x=>found.add(x))}}}return [...found]}
function cont(h){let p=h;for(let j=0;j<10&&p.parentElement;j++){p=p.parentElement;if(p.innerText.length>300)break;}return p}
const idOf=p=>{const u=urns(p);const a=u.filter(x=>/activity|share/.test(x)).map(x=>x.match(/\d{19}/)[0]).sort().reverse();return a[0]||(u.find(x=>/ugcPost/.test(x))||'').slice(-19)};
for(let i=0;i<14;i++){const hs=hsF();if(hs.length>2){const id=idOf(cont(hs[hs.length-1]));if(id&&Number(BigInt(id)>>22n)<START)break;}sc.scrollTop+=2500;await sl(1600);}
const R=[];for(const h of hsF()){const p=cont(h);const s=p.innerText.replace(/\s+/g,' ');const u=urns(p);
const act=u.filter(x=>/activity|share/.test(x)).map(x=>x.match(/\d{19}/)[0]).sort().reverse();
const own=u.find(x=>/ugcPost|share/.test(x));
const id=act[0]||(own||'').slice(-19);if(!id)continue;const ms=Number(BigInt(id)>>22n);
const rel=(s.match(/(\d+ (?:min|h|d[ií]as?|sem\S*|mes\S*))\s*•/)||[])[1]||'?';
if(ms>=END)continue;if(ms<START)continue;
const i=s.indexOf('•');const rp=/compartido|republicado|ha publicado esto|reposted/i.test(s.slice(0,i));
R.push(new Date(ms-18e6).toISOString().slice(5,16)+'|'+id+'|'+(rp?'RP ':'')+(/\d+ páginas/.test(s)?'DOC ':'')+(p.querySelector('video')?'VID ':'')+(p.querySelectorAll('img').length>3?'IMGS ':'')+'|'+s.slice(i+2,i+60).replace(/\|/g,'')+'|'+((p.innerText.match(/((?:\n[\d.,]+(?: mil)?)+)\n\u200b\s*$/)||[])[1]||'').trim().replace(/\n/g,'/'));}
const fol=(document.body.innerText.match(/·\s*([\d.,]+\s*(?:mil|M)?)\s*seguidores/)||document.body.innerText.match(/([\d.,]+\s*(?:mil|M)?)\s*seguidores/)||[])[1];
window.__R=R;(fol+'\n'+R.join('\n')).slice(0,995)
