(function (root) {
  'use strict';
  const names = {products:'Products & coverages', concepts:'Terms & concepts', texas:'Texas law & workers comp'};
  function resolveDomain(q) {
    if (names[q.domain]) return q.domain;
    const c = String(q.category || '').toLowerCase();
    if (/texas|statut|workers|licens/.test(c)) return 'texas';
    if (/concept|term/.test(c)) return 'concepts';
    if (/product|cover|homeowner|auto|marine|commercial|liability/.test(c)) return 'products';
    throw Error('Use domain: products, concepts, or texas.');
  }
  function validateQuestions(data) {
    const rows = Array.isArray(data) ? data : data?.questions;
    if (!Array.isArray(rows) || !rows.length) throw Error('Expected a nonempty array of question objects.');
    const seen = new Set();
    return rows.map((q, i) => {
      const err = m => { throw Error(`Question ${i + 1}: ${m}`); };
      if (!q || typeof q !== 'object') err('expected an object.');
      if (typeof q.id !== 'string' || !q.id.trim()) err('a nonempty id is required.');
      if (seen.has(q.id.trim())) err('duplicate id in this file.');
      seen.add(q.id.trim());
      if (typeof q.question !== 'string' || !q.question.trim()) err('question text is required.');
      if (!Array.isArray(q.options) || q.options.length !== 4 || q.options.some(x => typeof x !== 'string' || !x.trim())) err('provide exactly four nonempty options.');
      if (new Set(q.options.map(x=>x.trim().toLowerCase())).size !== 4) err('options must be distinct.');
      if (!Number.isInteger(q.correctIndex) || q.correctIndex < 0 || q.correctIndex > 3) err('correctIndex must be an integer from 0 to 3.');
      if (typeof q.ruleRef !== 'string' || !q.ruleRef.trim()) err('a ruleRef is required.');
      const domain = resolveDomain(q);
      if (q.sourceUrl && !/^https?:\/\//i.test(q.sourceUrl)) err('sourceUrl must use http or https.');
      return {...q, id:q.id.trim(), question:q.question.trim(), options:q.options.map(x=>x.trim()), domain, category:names[domain], subtopic:String(q.subtopic || 'Imported questions'), explanation:String(q.explanation || q.options[q.correctIndex]), ruleRef:q.ruleRef.trim()};
    });
  }
  function weightedSample(questions, random = Math.random) {
    const counts = {products:20, concepts:20, texas:10};
    let picked = [];
    for (const [domain, n] of Object.entries(counts)) {
      const pool = questions.filter(q => q.domain === domain);
      if (pool.length < n) throw Error(`The 50-question session needs ${n} ${names[domain]} questions; only ${pool.length} are available.`);
      for (let i=pool.length-1;i>0;i--) {const j=Math.floor(random()*(i+1));[pool[i],pool[j]]=[pool[j],pool[i]];}
      picked.push(...pool.slice(0,n));
    }
    for(let i=picked.length-1;i>0;i--){const j=Math.floor(random()*(i+1));[picked[i],picked[j]]=[picked[j],picked[i]];}
    return picked;
  }
  function validateBackup(data) {
    const b=data?.txBackup;
    if(!b || !Array.isArray(b.decks) || !Array.isArray(b.tests)) throw Error('This backup is missing its library.');
    for (const [kind,items,field] of [['deck',b.decks,'cards'],['test',b.tests,'questions']]) {
      const ids=new Set();
      for(const item of items) {
        if(!item || typeof item.id!=='string' || !item.id || ids.has(item.id) || typeof item.name!=='string' || !Array.isArray(item[field])) throw Error(`Invalid or duplicate ${kind} in backup.`);
        ids.add(item.id);
        const childIds=new Set();
        for(const q of item[field]) {
          if(!q || typeof q.id!=='string' || !q.id || childIds.has(q.id)) throw Error(`Invalid or duplicate item in ${kind}.`);
          childIds.add(q.id);
          if(kind==='deck' && (typeof q.front!=='string'||typeof q.back!=='string')) throw Error('Invalid flashcard in backup.');
          if(kind==='test' && (typeof q.prompt!=='string'||!Array.isArray(q.choices)||q.choices.length<2||q.choices.some(v=>typeof v!=='string')||!Number.isInteger(q.correct)||q.correct<0||q.correct>=q.choices.length)) throw Error('Invalid question in backup.');
        }
      }
    }
    if(b.readSections && (!Array.isArray(b.readSections)||b.readSections.some(v=>typeof v!=='string')))throw Error('Invalid reading progress.');
    return b;
  }
  const api = {validateQuestions, weightedSample, resolveDomain, validateBackup};
  if (typeof module !== 'undefined') module.exports = api;
  root.TXCore = api;
})(typeof window !== 'undefined' ? window : globalThis);
