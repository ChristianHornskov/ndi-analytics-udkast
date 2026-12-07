/* The mobile composition uses the same validated figures and chart handlers as desktop. */
(() => {
  const small=matchMedia('(max-width:700px)');
  const slots=new Map();
  function move(node,into){if(!node)return;if(!slots.has(node)){const mark=document.createComment('mobile-layout-slot');node.before(mark);slots.set(node,mark)}into.append(node)}
  function restore(){
    for(const [node,mark] of slots){if(mark.parentNode){mark.after(node);mark.remove()}}
    slots.clear();
    document.querySelectorAll('.mobile-class-switch,.mobile-all-class-info,.mobile-chart-toolbar').forEach(node=>node.remove());
    document.getElementById('growth-controls')?.classList.remove('mobile-all-period','mobile-valid-period');
    document.getElementById('mobile-return-card')?.remove();
  }
  const date=d=>d.split('-').reverse().join('.');
  const sheet=document.createElement('link');sheet.rel='stylesheet';sheet.href=new URL('../assets/css/mobile-return-card.css',document.currentScript.src).href;document.head.append(sheet);
  function compose(){
    if(!data)return;
    if(!small.matches){restore();return;}
    const headline=document.getElementById('headline'),classes=document.getElementById('class-options'),primary=document.querySelector('#overview .primary-chart');
    if(!headline||!classes||!primary)return;
    let card=document.getElementById('mobile-return-card');
    if(!card){card=document.createElement('section');card.id='mobile-return-card';card.setAttribute('aria-label','Klassens afkast');headline.before(card);}
    move(classes,card);move(headline,card);move(primary,card);
    const entries=document.getElementById('preview-entries');if(entries){if(!slots.has(entries)){const mark=document.createComment('entry-slot');entries.before(mark);slots.set(entries,mark)}card.after(entries)}
    let select=classes.querySelector('.mobile-class-switch');
    if(!select){select=document.createElement('div');select.className='mobile-class-switch';select.setAttribute('aria-label','Vælg klasse');classes.prepend(select);select.innerHTML='<button data-mobile-class="0"><strong>PMINDI</strong><span>Udloddende</span></button><button data-mobile-class="1"><strong>PMINDIAKK</strong><span>Akkumulerende</span></button>';select.querySelectorAll('button').forEach(b=>b.onclick=()=>{document.getElementById('fund').value=b.dataset.mobileClass;document.getElementById('fund').dispatchEvent(new Event('change',{bubbles:true}))});}
    select.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',String(Number(b.dataset.mobileClass)===selected)));
    let details=classes.querySelector('.mobile-all-class-info');if(!details){details=document.createElement('details');details.className='mobile-all-class-info';details.innerHTML='<summary>Om klasserne, ISIN og skat</summary>';classes.append(details)}
    for(const id of ['class-choice','tax-note']){const el=document.getElementById(id);if(el&&el.parentElement!==details)move(el,details)}
    const f=data.funds[selected],u=window.REVIEW_FUNDS?.find(x=>x.id.toLowerCase()===f.id)?.u,all=u?.perioder.find(x=>x.id==='all');if(!all)return;
    // These are always since-inception figures; changing the chart period does not relabel them.
    headline.innerHTML='<div class="mobile-return-period">Siden start · '+date(f.inception)+' til '+date(f.performanceAsOf)+'</div><div class="mobile-return-totals"><div><span>Samlet afkast</span><strong>'+pct(all.afkast)+'</strong></div><div><span>Årligt afkast (CAGR)</span><strong>'+(u.aarligtSidenStart==null?'—':pct(u.aarligtSidenStart))+'</strong>'+(u.aarligtSidenStart==null?'<small>Vises efter ét års historik</small>':'')+'</div></div><p class="mobile-return-money">100.000 kr. → <b>'+n(all.vaerdi100000,0)+' kr.</b></p><p class="mobile-return-basis">'+(f.id==='pmindi'?'Med geninvesteret udbytte':'Afkastet bliver i fonden')+' · før skat</p>';
    const controls=document.getElementById('growth-controls');if(!controls)return;
    let toolbar=controls.querySelector('.mobile-chart-toolbar');if(!toolbar){toolbar=document.createElement('div');toolbar.className='mobile-chart-toolbar';controls.prepend(toolbar)}
    const mode=controls.querySelector('[data-growth-view]')?.parentElement;if(mode&&mode.parentElement!==toolbar)move(mode,toolbar);
    let key=toolbar.querySelector('.mobile-chart-key');if(!key){key=document.createElement('div');key.className='mobile-chart-key';toolbar.append(key)}
    const compare=growthView==='total'&&!!document.querySelector('#growth .index-dot');
    key.innerHTML='<span><svg width="18" height="12" viewBox="0 0 18 12" aria-hidden="true"><path d="M0 6H18" stroke="#a4d8df" stroke-width="2"/></svg>Fonden</span>'+(compare?'<span><svg width="18" height="12" viewBox="0 0 18 12" aria-hidden="true"><path d="M0 6H18" stroke="#e3bd83" stroke-width="2" stroke-dasharray="4 3"/></svg>Nasdaq-100</span><small>Til sammenligning</small>':'');
    controls.classList.toggle('mobile-all-period',growthPeriod==='all');
    // Keep unavailable-period feedback visible; only hide a truly duplicated date range.
    controls.classList.toggle('mobile-valid-period',!!document.querySelector('#growth svg'));
    notifyHeight();
  }
  const baseRender=render;render=function(){if(!small.matches)restore();baseRender();compose()};
  const baseGrowth=drawProductionGrowth;drawProductionGrowth=function(){baseGrowth();compose()};
  let frame=0;addEventListener('resize',()=>{cancelAnimationFrame(frame);frame=requestAnimationFrame(()=>{if(!small.matches)restore();render()})});
  if(data)compose();
})();
