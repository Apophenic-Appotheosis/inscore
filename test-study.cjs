const assert = require('node:assert/strict');
const fs = require('node:fs');
const {validateQuestions,weightedSample,validateBackup} = require('./tx-core.js');
const content=JSON.parse(fs.readFileSync('data/study-content.json','utf8'));
const questions=validateQuestions(content.questions);
assert.equal(questions.length,72);
assert.equal(new Set(content.cards.map(c=>c.id)).size,124);
assert.equal(content.domains.reduce((n,d)=>n+d.items,0),150);
for(let i=0;i<100;i++) {
 const sample=weightedSample(questions);
 assert.equal(sample.length,50);
 assert.equal(new Set(sample.map(q=>q.id)).size,50);
 for(const [domain,n] of [['products',20],['concepts',20],['texas',10]])assert.equal(sample.filter(q=>q.domain===domain).length,n);
}
assert.throws(()=>weightedSample(questions.filter(q=>q.domain!=='texas')),/only 0/);
for(const bad of [
 {...questions[0],correctIndex:4},
 {...questions[0],options:['A','A','B','C']},
 {...questions[0],ruleRef:''},
 {...questions[0],domain:'wrong',category:''},
 {...questions[0],sourceUrl:'javascript:alert(1)'}
])assert.throws(()=>validateQuestions([bad]));
assert.throws(()=>validateQuestions([questions[0],questions[0]]),/duplicate/);
assert.throws(()=>validateQuestions(null),/nonempty/);
const backup={txBackup:{decks:[{id:'d1',name:'D',cards:[{id:'c1',front:'F',back:'B',srsReviewCount:3}]}],tests:[{id:'t1',name:'T',txWeighted:true,questions:[{id:'q1',prompt:'Q',choices:['A','B'],correct:1,domain:'texas',ruleRef:'TIC 542.056'}]}],progress:{currentStreak:2},readSections:['III.B']}};
assert.deepEqual(validateBackup(JSON.parse(JSON.stringify(backup))),backup.txBackup);
assert.throws(()=>validateBackup({txBackup:{...backup.txBackup,tests:[{...backup.txBackup.tests[0],questions:[{id:'q1',prompt:'Q',choices:['A'],correct:1}]}]}}));
const html=fs.readFileSync('index.html','utf8');
const ids=[...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);
assert.equal(new Set(ids).size,ids.length,'No duplicate DOM ids');
for(const file of ['app.js','tx.js'])for(const m of fs.readFileSync(file,'utf8').matchAll(/\$\("([^"]+)"\)/g))assert(ids.includes(m[1]),`${file}: missing ${m[1]}`);
for(const link of html.matchAll(/(?:href|src)="([^"#]+)"/g))if(!/^(https?:|data:)/.test(link[1]))assert(fs.existsSync(link[1]),`Missing local asset ${link[1]}`);
console.log('PASS: 100 unique weighted draws, bank/schema validation, invalid imports, backup preservation, DOM references, local assets.');
