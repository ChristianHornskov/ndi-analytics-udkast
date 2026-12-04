from pathlib import Path
R=Path(r'C:/Users/chris/Documents/Codex/graf-ux-20261204/docs/energi-konkurrence/v19-review')
def edit(path,old,new):
 p=R/path;s=p.read_text(encoding='utf-8');assert old in s,(path,old[:80]);p.write_text(s.replace(old,new),encoding='utf-8')
p=R/'assets/js/live-session.js'
s=p.read_text(encoding='utf-8')
context='''/* A necessary display preference, shared by the graph pages in this tab. */
(() => {
  const key='ndi-selected-fund';
  const valid=id=>id==='pmindi'||id==='pmindiakk';
  let current='pmindi';
  try { const saved=sessionStorage.getItem(key);if(valid(saved))current=saved; } catch (_) {}
  window.NDI_FUND={get:()=>current,set:id=>{if(!valid(id))return;current=id;try{sessionStorage.setItem(key,id)}catch(_){}},index:()=>current==='pmindiakk'?1:0};
  addEventListener('pageshow',event=>{if(!event.persisted)return;try{const saved=sessionStorage.getItem(key);if(valid(saved)&&saved!==current)location.reload()}catch(_){}});
})();
'''
p.write_text(context+s,encoding='utf-8')
edit('assets/js/live-session.js',"f=>f.id==='pmindi'","f=>f.id===window.NDI_FUND.get()")
edit('assets/js/live-session.js',"throw Error('PMINDI mangler')","throw Error('Den valgte klasse mangler')")
edit('assets/js/live-session.js',"s.holdingsHistory?.funds.pmindi","s.holdingsHistory?.funds[fund.id]")
edit('assets/js/live-session.js',"'Andel af PMINDI: '","'Andel af '+fund.short+': '")
edit('assets/js/live-session.js',"note.textContent=d.rest.udenTemaAntal+' positioner er endnu ikke fordelt på temaer. De indgår fortsat i positionslisten. ';","note.textContent=(d.rest.udenTemaAntal===1?'Én position er endnu ikke fordelt på et tema. Den indgår':'Der er '+d.rest.udenTemaAntal+' positioner, som endnu ikke er fordelt på temaer. De indgår')+' fortsat i positionslisten. ';")
# Update only fund labels, never product-specific documents/ISIN links.
edit('assets/js/live-session.js',"const positions=fund.positions.filter", "document.querySelectorAll('.sm-data-s').forEach(e=>{e.textContent=e.textContent.replace('Tallene er fra PMINDI.', 'Tallene er fra '+fund.short+'.')});\n    const positions=fund.positions.filter")
edit('assets/js/live-theme-values.js',"f=>f.id==='pmindi'","f=>f.id===window.NDI_FUND.get()")
for folder in ['widget','portfolio']:
 edit(folder+'/app.js',"selected=0,", "selected=window.NDI_FUND.index(),")
 edit(folder+'/app.js',"selected=Number(e.target.value);", "selected=Number(e.target.value);window.NDI_FUND.set(data.funds[selected].id);")
 edit(folder+'/app.js',"data=d;world=w;render()", "data=d;world=w;$('fund').value=String(selected);render()")
 p=R/folder/'highs.js';s=p.read_text(encoding='utf-8');a=s.index('${metric(',s.index('box.innerHTML='));b=s.index('</div>',a)
 s=s[:a]+"${metric('Gennemsnitlig afstand til toppen',average===null?'—':pct(average)+'<span class=\"high-under\"> under toppen</span>','Vægtet efter positionernes størrelse')}${metric('Beregningen dækker',pct(weight),'af formuen · '+known.length+' af '+rows.length+' positioner')}${metric('Inden for 10 % af toppen',pack.buckets[0].count+' aktier',pct(pack.buckets[0].weight)+' af formuen')}"+s[b:];p.write_text(s,encoding='utf-8')
 p=R/folder/'highs.css';p.write_text(p.read_text(encoding='utf-8')+'\n#highs-content .highmetrics .metric:nth-child(2) .value{color:#f6ef9f}.high-under{font-size:16px;font-weight:400;color:#c5d8df}\n',encoding='utf-8')
p=R/'portfolio/portfolio.js';s=p.read_text(encoding='utf-8').replace('selected=0;','').replace('data.funds[0]','data.funds[selected]')
s=s.replace("'PMINDI · Afkast til '","f.short+' · Afkast til '")
s=s.replace('aria-label="PMINDI totalafkast','aria-label="\'+esc(f.short)+\' totalafkast')
s=s.replace("const val=(v,percent=true)","intro.querySelector('.eyebrow').textContent=f.short+' · '+(f.id==='pmindi'?'udloddende':'akkumulerende');\n    const longHistory=Date.parse(f.performanceAsOf)-Date.parse(f.inception)>=365.25*86400000;\n    const val=(v,percent=true)")
s=s.replace("m?.totalReturn,'Med geninvesteret udbytte'","m?.totalReturn,f.id==='pmindi'?'Med geninvesteret udbytte':'Afkastet bliver i fonden'")
s=s.replace("m?.cagr,'Årligt sammensat afkast siden start'","longHistory?m?.cagr:null,longHistory?'Årligt sammensat afkast siden start':'Vises efter ét års historik'")
s=s.replace("const html='<span class=\"eyebrow\">KLASSE OG UDLODNINGER", "const html=f.id!=='pmindi'?'<span class=\"eyebrow\">KLASSE OG UDLODNINGER</span><h2>Akkumulerende klasse</h2><p>PMINDIAKK udbetaler ikke udbytte. Afkastet bliver i fonden.</p>':'<span class=\"eyebrow\">KLASSE OG UDLODNINGER")
p.write_text(s,encoding='utf-8')
p=R/'portfolio/mobile-portfolio-v2.css';p.write_text(p.read_text(encoding='utf-8')+'\n.analysis-hero-copy .eyebrow{display:block!important;color:#f6ef9f!important;letter-spacing:0!important}\n#highs-content .highmetrics{grid-template-columns:repeat(3,minmax(0,1fr))!important}\n@media(max-width:700px){#highs-content .highmetrics{grid-template-columns:1fr!important}}\n',encoding='utf-8')
edit('widget/homepage-patch.js','L=mobile?4:68,R=mobile?4:92','L=mobile?40:68,R=mobile?0:92')
edit('widget/homepage-patch.js','${mobile?W-R-2:L-10}','${mobile?L-5:L-10}')
edit('portfolio/mobile-figures.js','H=280,L=4,R=4','H=280,L=40,R=0')
edit('portfolio/mobile-figures.js','x1="4" x2="${W-4}"','x1="${L}" x2="${W-R}"')
edit('portfolio/mobile-figures.js','x="${W-6}"','x="${L-5}"')
edit('portfolio/mobile-figures.js','${4+(W-8)*i/2}','${L+(W-L-R)*i/2}')
edit('assets/js/review-widget.js','var selected=0;','var selected=window.NDI_FUND.index();')
edit('assets/js/review-widget.js','selected=Number(b.dataset.fund);renderFund();','selected=Number(b.dataset.fund);window.NDI_FUND.set(window.REVIEW_FUNDS[selected].id.toLowerCase());renderFund();')
edit('tech.html','Hvor i vejen fra råstof til materiale arbejder selskabet?','Hvilket led arbejder selskabet i – fra udvinding til færdigt materiale?')
edit('temaer/chips.html','Lys skinner gennem en maske og tegner mønstret på laget. Det kaldes litografi.','Maskinen bruger lys til at overføre maskens mønster til et lysfølsomt lag på skiven. Det kaldes litografi.')
edit('temaer/chips.html','Lag <b data-lg-n>1</b> af 5','<span data-lg-n>Udgangspunkt · skiven</span>')
edit('assets/claude/35-lag.js','taeller.textContent=Math.min(LAG,n+(faerdig?0:1));',"taeller.textContent=t===0&&!holder?'Udgangspunkt · skiven':faerdig?'Fem lag færdige':'Trin '+(s+1)+' af 4 · lag '+(n+1)+' af '+LAG;")
# Resolve display names using the release's ISIN identity, retain instrument name as title.
edit('assets/claude/42-navne.js',"if (!N) return;", "if (!N) return;\n  const session=window.NDI_LIVE;\n  for(const fund of session?.files?.['data.json']?.funds||[])for(const p of fund.positions){const identity=session.identities[p.isin];if(identity?.slug==='anthropic')N[p.name]=['Anthropic','anthropic'];}")
edit('assets/claude/42-navne.js',"'preview-risk-summary'];","'preview-risk-summary', 'preview-entries'];")
edit('assets/claude/42-navne.js',"if (n.textContent.trim() !== x[0]) n.textContent", "if(t!==x[0])el.setAttribute('title',t);\n      if (n.textContent.trim() !== x[0]) n.textContent")
print('Core changes written')
