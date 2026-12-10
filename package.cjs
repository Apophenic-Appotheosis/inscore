const fs=require('node:fs');
let html=fs.readFileSync('index.html','utf8');
html=html.replace(/<link rel="stylesheet" href="([^"]+)">/g,(_,file)=>`<style>\n${fs.readFileSync(file,'utf8')}\n</style>`);
html=html.replace(/<script src="([^"]+)"><\/script>/g,(_,file)=>`<script>\n${fs.readFileSync(file,'utf8').replace(/<\/script/gi,'<\\/script')}\n</script>`);
fs.writeFileSync('Fieldnotes.html',html);
console.log('Created portable Fieldnotes.html');
