const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+path.join(__dirname,'relatorio-crescimento.html'),{waitUntil:'networkidle'});
await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:path.join(__dirname,'Relatorio-Crescimento-Veloce-Out-Dez-2026.pdf'),format:'A4',printBackground:true,preferCSSPageSize:true});
await b.close();})();
