const fs=require('fs'),vm=require('vm'),path=require('path');
const base=path.resolve(__dirname,'..');
const src=fs.readFileSync(path.join(__dirname,'renderer.html'),'utf8');
const js=src.match(/<script>([\s\S]*?)<\/script>/)[1];
const style=src.match(/<style>([\s\S]*?)<\/style>/)[1];
const out=path.join(base,'static');fs.mkdirSync(out,{recursive:true});
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')}
let manifest=[];
for(let id=1;id<=31;id++){
  const els={};const document={title:'',getElementById(k){return els[k]||(els[k]={innerHTML:'',textContent:''})}};
  const location={search:`?id=${id}`};const ctx={document,location,URLSearchParams,console};
  vm.runInNewContext(js+'\nglobalThis.__screens=S;',ctx);
  if(id===1)manifest=ctx.__screens;
  let html=src.replace(/<script>[\s\S]*?<\/script>/,'');
  html=html.replace('<div class="crumb">CMMS 2.0 <span style="padding:0 9px;color:#b1bbc2">/</span><b id="crumb"></b></div>',`<div class="crumb">CMMS 2.0 <span style="padding:0 9px;color:#b1bbc2">/</span><b>${esc(els.crumb.textContent)}</b></div>`)
    .replace('<div class="eyebrow" id="eyebrow"></div>',`<div class="eyebrow">${els.eyebrow.innerHTML}</div>`)
    .replace('<h1 class="title" id="title"></h1>',`<h1 class="title">${esc(els.title.textContent)}</h1>`)
    .replace('<div class="subtitle" id="subtitle"></div>',`<div class="subtitle">${esc(els.subtitle.textContent)}</div>`)
    .replace('<div class="head-actions" id="actions"></div>',`<div class="head-actions">${els.actions.innerHTML}</div>`)
    .replace('<div class="context" id="context"></div>',`<div class="context">${els.context.innerHTML}</div>`)
    .replace('<div class="stage" id="stage"></div>',`<div class="stage">${els.stage.innerHTML}</div>`)
    .replace('<span id="footleft"></span>',`<span>${esc(els.footleft.textContent)}</span>`)
    .replace('<div class="footer-note" id="footnote"></div>',`<div class="footer-note">${esc(els.footnote.textContent)}</div>`)
    .replace('<div class="nav" id="nav"></div>',`<div class="nav">${els.nav.innerHTML}</div>`)
    .replace(/<title>[^<]*<\/title>/,`<title>APP-${String(id).padStart(2,'0')}</title>`)
    .replace(/<style>[\s\S]*?<\/style>/,`<style>${style}\n@page{size:1600px 900px;margin:0}html,body{width:1600px;height:900px;margin:0}</style>`);
  fs.writeFileSync(path.join(out,`APP-${String(id).padStart(2,'0')}.html`),html);
}
manifest.forEach(s=>{s.filename=`screens/APP-${String(s.n).padStart(2,'0')}.png`;s.sourceBand=s.n<=4?'Core candidate (APP-04 partial)':s.n<=7?'Core blocked/empty candidate':s.n<=11?'Separate synthetic E2E-01 scenario':s.n<=14?'Future standards governance proposal':s.n<=16?'Outside v0.20 scope':s.n<=19?'Future integration discovery':s.n<=26?'Outside v0.20 scope':s.n<=30?'Future corrective discovery · E2E-04': 'Future corrective follow-up proposal · no linked record'});
fs.writeFileSync(path.join(base,'manifest.json'),JSON.stringify({package:'CMMS 2.0 Static Enterprise Screen Renderings',version:'1.0',date:'2026-12-10',screenCount:31,canvas:'1600x900',status:'STATIC_DESIGN_RENDERINGS_NOT_RUNTIME_VALIDATED',screens:manifest},null,2)+'\n');
console.log(`Built ${manifest.length} static pages and manifest`);
