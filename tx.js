'use strict';
const tx = window.TX_CONTENT;
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const sourceLink = key => {const s=tx.sources[key];return !s ? '' : s.url ? `<a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a>` : esc(s.title);};
const cardLookup = new Map(tx.cards.map(c=>[c.id,c]));
let readSections;
try {readSections = new Set(JSON.parse(localStorage.getItem('tx.readSections.v1') || '[]'));} catch {readSections = new Set();}

function seedTxContent() {
  // A one-time seed never overwrites edited decks or resurrects deleted ones.
  if (localStorage.getItem('tx.seed.v1')) return;
  for (const d of tx.domains) {
    decks.push({id:`tx-${d.id}`,name:d.name,color:d.color,cards:tx.cards.filter(c=>c.domain===d.id).map(c=>({id:c.id,front:c.front,back:`${c.back}\n\n${c.ruleRef}`,category:c.subtopic,domain:c.domain,ruleRef:c.ruleRef,source:c.source}))});
    tests.push({id:`tx-test-${d.id}`,name:`${d.name} · practice`,color:d.color,shuffleQuestions:true,questions:tx.questions.filter(q=>q.domain===d.id).map(toNativeQuestion)});
  }
  tests.unshift({id:'tx-baseline',name:'50-question outline mix',txWeighted:true,color:'#28776b',shuffleQuestions:true,timerEnabled:false,timerMinutes:50,questions:tx.questions.map(toNativeQuestion)});
  saveAll();
  localStorage.setItem('tx.seed.v1','1');
}
function toNativeQuestion(q) {
  return {id:q.id,prompt:q.question,choices:[...q.options],correct:q.correctIndex,domain:q.domain,category:q.category,explanation:q.explanation,ruleRef:q.ruleRef,source:q.source,subtopic:q.subtopic,sourceUrl:q.sourceUrl || ''};
}
function setPanel(panel) {
  document.querySelectorAll('[data-panel]').forEach(el=>el.classList.toggle('hidden',el.dataset.panel!==panel));
  document.querySelectorAll('[data-nav]').forEach(el=>{el.classList.toggle('active',el.dataset.nav===panel);el.setAttribute('aria-current',el.dataset.nav===panel?'page':'false');});
  $('back-btn').classList.toggle('tx-inactive',panel!=='practice');
  if(panel==='overview') refreshOverview();
  window.scrollTo({top:0,behavior:'instant'});
}
document.querySelectorAll('[data-nav]').forEach(b=>b.addEventListener('click',()=>setPanel(b.dataset.nav)));
document.querySelectorAll('[data-goto]').forEach(b=>b.addEventListener('click',()=>setPanel(b.dataset.goto)));

function refreshOverview() {
  if (!decks.length) return;
  const cards=decks.flatMap(d=>d.cards);
  $('tx-count').textContent=cards.length;
  $('tx-reviewed').textContent=cards.filter(c=>(c.srsReviewCount||0)>0).length;
  $('tx-due').textContent=decks.reduce((n,d)=>n+dueCards(d,Date.now()).length,0);
  $('tx-read').textContent=`${readSections.size} / ${tx.sections.length}`;
  const baseline=tests.find(t=>t.id==='tx-baseline');
  $('tx-score').textContent=baseline?.stats?.attempts ? `${Math.round(baseline.stats.lastScore)}%` : '—';
  $('domain-overview').innerHTML=tx.domains.map((d,i)=>{
    const deck=decks.find(x=>x.id===`tx-${d.id}`);
    const n=deck?.cards.filter(c=>(c.srsReviewCount||0)>0).length||0;
    const total=deck?.cards.length||0;
    return `<article class="domain-tile"><span class="chapter-no">0${i+1}</span><span class="weight">${d.weight}% · ${d.items} items*</span><h3>${esc(d.name)}</h3><p>${esc(d.official)}</p><div class="track"><span style="width:${total?n/total*100:0}%;background:${d.color}"></span></div><div class="domain-foot"><span>${n} / ${total} cards reviewed</span><button class="text-button" data-deck="${d.id}">Study →</button></div></article>`;
  }).join('');
  $('domain-overview').querySelectorAll('[data-deck]').forEach(b=>b.addEventListener('click',()=>{setPanel('practice');if(decks.some(d=>d.id===`tx-${b.dataset.deck}`)){openDeck(`tx-${b.dataset.deck}`);$('study-btn').click();}else{showView('decks');renderDecks();}}));
}
function renderGuide() {
  const term=$('guide-search').value.toLowerCase().trim();
  const domain=$('guide-domain').value;
  const sections=tx.sections.filter(s=>(!domain||s.domain===domain)&&(!term||JSON.stringify(s).toLowerCase().includes(term)||s.cardIds.some(id=>JSON.stringify(cardLookup.get(id)).toLowerCase().includes(term))));
  $('guide-results').textContent=`${sections.length} sections · ${readSections.size} read`;
  $('guide-body').innerHTML=sections.map(s=>{
    const cards=s.cardIds.map(id=>cardLookup.get(id)).filter(c=>!term||`${c.front} ${c.back} ${s.title} ${s.intro} ${s.ruleRef}`.toLowerCase().includes(term));
    return `<details class="guide-section" ${term?'open':''}><summary><span class="outline-label">${esc(s.id)}</span><span>${esc(s.title)}</span><span class="read-tag">${readSections.has(s.id)?'Read ✓':''}</span></summary><div class="guide-inner"><p class="guide-intro">${esc(s.intro)}</p><dl>${cards.map(c=>`<dt>${esc(c.front)}</dt><dd>${esc(c.back)}</dd>`).join('')}</dl><p class="reference">${esc(s.ruleRef)}<br>${sourceLink(s.source)}</p><label class="read-check"><input type="checkbox" data-read="${s.id}" ${readSections.has(s.id)?'checked':''}> Mark section read</label></div></details>`;
  }).join('') || '<p class="empty-msg">No matching sections. Try another term or domain.</p>';
  $('guide-body').querySelectorAll('[data-read]').forEach(el=>el.addEventListener('change',()=>{el.checked?readSections.add(el.dataset.read):readSections.delete(el.dataset.read);localStorage.setItem('tx.readSections.v1',JSON.stringify([...readSections]));el.closest('details').querySelector('.read-tag').textContent=el.checked?'Read ✓':'';$('guide-results').textContent=`${sections.length} sections · ${readSections.size} read`;}));
}
$('guide-search').addEventListener('input',renderGuide);
$('guide-domain').addEventListener('change',renderGuide);
$('expand-guide').addEventListener('click',()=>document.querySelectorAll('.guide-section').forEach(d=>d.open=true));
$('collapse-guide').addEventListener('click',()=>document.querySelectorAll('.guide-section').forEach(d=>d.open=false));
$('cheat-body').innerHTML=tx.cheat.map((s,i)=>`<article class="cheat-tile"><span class="outline-label">0${i+1}</span><h3>${esc(s.title)}</h3><ul>${s.items.map(t=>`<li>${esc(t)}</li>`).join('')}</ul></article>`).join('');
$('source-list').innerHTML=Object.keys(tx.sources).map(k=>`<li>${sourceLink(k)}</li>`).join('');
$('reference-body').innerHTML=tx.references.map(r=>`<tr>${r.map(v=>`<td>${esc(v)}</td>`).join('')}</tr>`).join('');
$('content-notes').innerHTML=tx.notes.map(n=>`<li>${esc(n)}</li>`).join('');

function launchMix(exam=false) {
  const t=tests.find(t=>t.id==='tx-baseline');
  if(!t){$('mix-status').textContent='The outline mix was removed. Import data/question-bank.json from Add content to restore it.';return;}
  t.examMode=exam;t.timerEnabled=exam;t.timerMinutes=50;
  currentTestId=t.id;setPanel('practice');startQuiz(t);
}
$('start-mix').addEventListener('click',()=>launchMix(false));
$('start-timed').addEventListener('click',()=>launchMix(true));
$('open-flashcards').addEventListener('click',()=>{setPanel('practice');showView('decks');renderDecks();renderTests();});

let pendingTxImport=null;
$('bank-file').addEventListener('change',async e=>{const f=e.target.files[0];if(f){$('bank-text').value=await f.text();previewBank();}});
function previewBank() {
  pendingTxImport=null;$('apply-bank').disabled=true;
  try {
    const qs=TXCore.validateQuestions(JSON.parse($('bank-text').value));
    const existing=new Set(tests.flatMap(t=>t.questions.map(q=>q.id)));
    const fresh=qs.filter(q=>!existing.has(q.id));
    pendingTxImport=fresh;
    $('bank-status').textContent=`Valid: ${qs.length} questions. ${fresh.length} new; ${qs.length-fresh.length} existing IDs skipped. Adds matching flashcards and questions to their domains.`;
    $('apply-bank').disabled=!fresh.length;
  }catch(e){$('bank-status').textContent=e.message;}
}
$('preview-bank').addEventListener('click',previewBank);
$('bank-text').addEventListener('input',()=>{pendingTxImport=null;$('apply-bank').disabled=true;$('bank-status').textContent='Preview the updated content before importing.';});
$('apply-bank').addEventListener('click',()=>{
  if(!pendingTxImport?.length)return;
  const n=pendingTxImport.length;
  for(const q of pendingTxImport){
    let deck=decks.find(d=>d.id===`tx-${q.domain}`);
    if(!deck){deck={id:`tx-${q.domain}`,name:q.category,cards:[]};decks.push(deck);}
    if(!deck.cards.some(c=>c.id===q.id))deck.cards.push({id:q.id,front:q.question,back:`${q.options[q.correctIndex]}\n\n${q.explanation}\n${q.ruleRef}`,category:q.subtopic,domain:q.domain,ruleRef:q.ruleRef});
    let test=tests.find(t=>t.id===`tx-test-${q.domain}`);
    if(!test){test={id:`tx-test-${q.domain}`,name:`${q.category} · practice`,shuffleQuestions:true,questions:[]};tests.push(test);}
    test.questions.push(toNativeQuestion(q));
    let mix=tests.find(t=>t.id==='tx-baseline');
    if(!mix){mix={id:'tx-baseline',name:'50-question outline mix',txWeighted:true,shuffleQuestions:true,questions:[]};tests.unshift(mix);}
    mix.questions.push(toNativeQuestion(q));
  }
  saveAll();renderDecks();renderTests();pendingTxImport=null;$('apply-bank').disabled=true;$('bank-status').textContent=`Imported ${n} questions and matching flashcards. Saved in this browser.`;
});
$('download-backup').addEventListener('click',()=>$('export-all-btn').click());
renderGuide();
setPanel('overview');
window.addEventListener('tx-ready',refreshOverview);
