(function () {
  'use strict';

  const root = document.getElementById('ebook-root');
  const book = window.EBOOK_CONTENT;
  if (!root) return;
  if (!book || !Array.isArray(book.sections) || !book.sections.length) {
    root.textContent = 'The ebook content is unavailable. Please check the study kit files.';
    return;
  }

  // Keep readable sections only. The supplied content is data, never markup.
  const sections = book.sections.filter(s => s && typeof s.id === 'string' && Array.isArray(s.pages) && s.pages.length);
  if (!sections.length) {
    root.textContent = 'No readable sections were found in the ebook.';
    return;
  }
  const byId = new Map(sections.map((section, index) => [section.id, index]));
  const totalPages = sections.reduce((n, section) => n + section.pages.length, 0);
  const KEY = 'tx.ebook.progress.v1';
  const e = value => String(value == null ? '' : value).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  let canPersist = true;
  let state;

  function normalize(raw) {
    const src = raw && typeof raw === 'object' && !Array.isArray(raw) ? raw : {};
    const sectionId = byId.has(src.sectionId) ? src.sectionId : sections[0].id;
    const section = sections[byId.get(sectionId)];
    const pageIndex = Number.isInteger(src.pageIndex) ? Math.max(0, Math.min(section.pages.length - 1, src.pageIndex)) : 0;
    const readPages = Object.create(null);
    if (src.readPages && typeof src.readPages === 'object' && !Array.isArray(src.readPages)) {
      for (const s of sections) {
        const pages = src.readPages[s.id];
        if (Array.isArray(pages)) {
          const valid = [...new Set(pages.filter(n => Number.isInteger(n) && n >= 0 && n < s.pages.length))].sort((a,b)=>a-b);
          if (valid.length) readPages[s.id] = valid;
        }
      }
    }
    return {version:1, sectionId, pageIndex, readPages};
  }

  try { state = normalize(JSON.parse(localStorage.getItem(KEY) || 'null')); }
  catch (_) { state = normalize(null); }

  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(state)); canPersist = true; }
    catch (_) { canPersist = false; }
  }
  function currentSection() { return sections[byId.get(state.sectionId)]; }
  function isRead(id, index) { return (state.readPages[id] || []).includes(index); }
  function sectionReadCount(section) { return (state.readPages[section.id] || []).length; }
  function pagePosition() {
    let result = 1 + state.pageIndex;
    for (let n = 0; n < byId.get(state.sectionId); n++) result += sections[n].pages.length;
    return result;
  }
  function readCount() { return sections.reduce((n, section) => n + sectionReadCount(section), 0); }
  function completedCount() { return sections.filter(section => sectionReadCount(section) === section.pages.length).length; }

  function setCurrent(sectionId, pageIndex) {
    if (!byId.has(sectionId)) return;
    const section = sections[byId.get(sectionId)];
    state.sectionId = sectionId;
    state.pageIndex = Math.max(0, Math.min(section.pages.length - 1, pageIndex));
    save();
    render();
    const heading = document.getElementById('ebook-page-title');
    if (heading) { heading.focus({preventScroll:true}); heading.scrollIntoView({block:'start', behavior:'auto'}); }
  }
  function movePage(delta) {
    const i = byId.get(state.sectionId);
    const next = state.pageIndex + delta;
    if (next >= 0 && next < currentSection().pages.length) setCurrent(state.sectionId, next);
    else if (delta < 0 && i > 0) setCurrent(sections[i - 1].id, sections[i - 1].pages.length - 1);
    else if (delta > 0 && i < sections.length - 1) setCurrent(sections[i + 1].id, 0);
  }
  function moveSection(delta) {
    const i = byId.get(state.sectionId) + delta;
    if (i >= 0 && i < sections.length) setCurrent(sections[i].id, 0);
  }
  function markPage(value) {
    const read = new Set(state.readPages[state.sectionId] || []);
    value ? read.add(state.pageIndex) : read.delete(state.pageIndex);
    if (read.size) state.readPages[state.sectionId] = [...read].sort((a,b)=>a-b);
    else delete state.readPages[state.sectionId];
    save(); render();
    document.getElementById('ebook-mark-page')?.focus({preventScroll:true});
  }
  function markSection(value) {
    const s = currentSection();
    if (value) state.readPages[s.id] = s.pages.map((_,i) => i);
    else delete state.readPages[s.id];
    save(); render();
    document.getElementById('ebook-mark-section')?.focus({preventScroll:true});
  }
  function safeLink(url) {
    if (typeof url !== 'string' || !url.trim()) return '';
    try {
      const parsed = new URL(url, document.baseURI);
      return ['http:', 'https:', 'file:'].includes(parsed.protocol) ? url : '';
    } catch (_) { return ''; }
  }
  function blockHTML(block) {
    if (typeof block === 'string') return `<p>${e(block)}</p>`;
    if (!block || typeof block !== 'object') return '';
    if (block.type === 'h3' || block.type === 'heading') return `<h3>${e(block.text)}</h3>`;
    if (block.type === 'h4') return `<h4>${e(block.text)}</h4>`;
    if (block.type === 'list' || block.type === 'ul' || block.type === 'ol') {
      const tag = block.type === 'ol' ? 'ol' : 'ul';
      return `<${tag}>${(Array.isArray(block.items) ? block.items : []).map(item => `<li>${e(typeof item === 'string' ? item : item?.text)}</li>`).join('')}</${tag}>`;
    }
    if (block.type === 'note') return `<aside class="ebook-note">${e(block.text)}</aside>`;
    if (block.type === 'quote') return `<blockquote>${e(block.text)}</blockquote>`;
    return `<p>${e(block.text)}</p>`;
  }
  function sourcesHTML(sources) {
    if (!Array.isArray(sources) || !sources.length) return '';
    const entries = sources.map(source => {
      if (typeof source === 'string') return `<li>${e(source)}</li>`;
      if (!source || typeof source !== 'object') return '';
      const text = source.title || source.label || source.url || 'Source';
      const url = safeLink(source.url);
      return url ? `<li><a href="${e(url)}" target="_blank" rel="noopener noreferrer">${e(text)}</a></li>` : `<li>${e(text)}</li>`;
    }).filter(Boolean);
    return entries.length ? `<aside class="ebook-sources"><h3>Sources &amp; references</h3><ul>${entries.join('')}</ul></aside>` : '';
  }

  function render() {
    const section = currentSection();
    const index = byId.get(section.id);
    const page = section.pages[state.pageIndex] || {};
    const marked = isRead(section.id, state.pageIndex);
    const sectionMarked = sectionReadCount(section) === section.pages.length;
    const nRead = readCount();
    const nDone = completedCount();
    const previousDisabled = index === 0 && state.pageIndex === 0;
    const nextDisabled = index === sections.length - 1 && state.pageIndex === section.pages.length - 1;
    const indexItems = sections.map((s, i) => {
      const complete = sectionReadCount(s) === s.pages.length;
      const active = s.id === section.id;
      return `<li><button type="button" class="ebook-index-item${active?' is-current':''}" data-ebook-section="${e(s.id)}" ${active?'aria-current="page"':''}><span class="ebook-index-number">${e(s.id)}</span><span class="ebook-index-title">${e(s.title)}</span><span class="ebook-index-count">${complete?'✓':`${sectionReadCount(s)}/${s.pages.length}`}</span></button></li>`;
    }).join('');
    const blocks = Array.isArray(page.blocks) ? page.blocks : (Array.isArray(page.paragraphs) ? page.paragraphs : []);
    const title = page.title || section.title;
    root.innerHTML = `
      <div class="ebook-header"><div><div class="eyebrow">A focused reading desk</div><h2 class="page-title">${e(book.title || 'The study ebook.')}</h2><p class="lede">${e(book.subtitle || 'Work through the outline one section at a time. Your place is saved on this device.')}</p></div></div>
      <div class="ebook-progress" aria-label="Reading progress">
        <div class="ebook-progress-heading"><div><span class="ebook-kicker">Your reading progress</span><strong>${nRead} of ${totalPages} pages read</strong></div><div class="ebook-progress-value">${Math.round(nRead / totalPages * 100)}%</div></div>
        <progress max="${totalPages}" value="${nRead}" aria-label="Pages marked read">${nRead} of ${totalPages}</progress>
        <p>${nDone} of ${sections.length} sections complete · Your place is saved automatically. Mark pages as read to track completion.</p>${canPersist?'':'<p class="ebook-save-warning" role="status">Your browser could not save progress. It will last only during this session.</p>'}
      </div>
      <div class="ebook-layout">
        <aside class="ebook-sidebar" aria-label="Table of contents"><div class="ebook-sidebar-heading"><span class="ebook-kicker">Contents</span><span>${sections.length} sections</span></div><ol class="ebook-index">${indexItems}</ol></aside>
        <div class="ebook-main">
          <div class="ebook-jump"><label for="ebook-section-select">Jump to section</label><select id="ebook-section-select">${sections.map(s=>`<option value="${e(s.id)}"${s.id===section.id?' selected':''}>${e(s.id)} · ${e(s.title)}</option>`).join('')}</select></div>
          <div class="ebook-section-stepper" aria-label="Section navigation"><button type="button" class="ebook-inline-button" data-ebook-action="prev-section" ${index===0?'disabled':''}>← Previous section</button><span>Section ${index+1} of ${sections.length}</span><button type="button" class="ebook-inline-button" data-ebook-action="next-section" ${index===sections.length-1?'disabled':''}>Next section →</button></div>
          <article class="ebook-page" aria-labelledby="ebook-page-title"><div class="ebook-page-meta"><span>${e(section.id)} · ${e(section.title)}</span><span>Page ${pagePosition()} of ${totalPages}</span></div><h2 tabindex="-1" id="ebook-page-title">${e(title)}</h2><p class="ebook-page-count">Section page ${state.pageIndex+1} of ${section.pages.length}</p><div class="ebook-page-content">${blocks.map(blockHTML).join('') || '<p>This page is awaiting study material.</p>'}</div>${sourcesHTML(page.sources || section.sources)}<div class="ebook-reading-status"><button type="button" id="ebook-mark-page" class="ebook-mark${marked?' is-read':''}" aria-pressed="${marked}">${marked?'✓ Page marked read':'Mark page read'}</button><span>${marked?'Included in your progress':'Mark this page when you finish reading.'}</span></div></article>
          <div class="ebook-page-stepper" aria-label="Page navigation"><button type="button" class="btn btn-ghost" data-ebook-action="prev-page" ${previousDisabled?'disabled':''}>← Previous page</button><span>Page ${pagePosition()} / ${totalPages}</span><button type="button" class="btn btn-primary" data-ebook-action="next-page" ${nextDisabled?'disabled':''}>Next page →</button></div>
          <div class="ebook-section-completion"><span>${sectionReadCount(section)} of ${section.pages.length} pages read in this section</span><button type="button" id="ebook-mark-section" class="ebook-inline-button" aria-pressed="${sectionMarked}">${sectionMarked?'Clear section marks':'Mark section complete'}</button></div>
        </div>
      </div>`;

    root.querySelectorAll('[data-ebook-section]').forEach(btn => btn.addEventListener('click', () => setCurrent(btn.dataset.ebookSection, 0)));
    root.querySelector('#ebook-section-select').addEventListener('change', event => setCurrent(event.target.value, 0));
    const actions = {'prev-page':()=>movePage(-1), 'next-page':()=>movePage(1), 'prev-section':()=>moveSection(-1), 'next-section':()=>moveSection(1)};
    root.querySelectorAll('[data-ebook-action]').forEach(btn => btn.addEventListener('click', () => actions[btn.dataset.ebookAction]()));
    root.querySelector('#ebook-mark-page').addEventListener('click', () => markPage(!marked));
    root.querySelector('#ebook-mark-section').addEventListener('click', () => markSection(!sectionMarked));
  }

  // Export/restore hooks allow the main app's backup to preserve the reading position.
  window.EbookReader = {
    getProgress: () => JSON.parse(JSON.stringify(state)),
    restoreProgress: raw => { state = normalize(raw); save(); render(); },
    getSummary: () => ({readPages:readCount(), totalPages, completedSections:completedCount(), totalSections:sections.length})
  };
  render();
})();
