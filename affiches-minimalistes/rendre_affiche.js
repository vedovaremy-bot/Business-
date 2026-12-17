// Exporte une affiche HTML/SVG en PNG. Usage : node rendre_affiche.js /chemin/absolu/affiche.html sortie.png 4.8
const {chromium}=require('playwright');
(async()=>{const [src,out,scale]=process.argv.slice(2);const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1000,height:1500},deviceScaleFactor:Number(scale||1)});
await p.goto('file://'+src);await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:out,clip:{x:0,y:0,width:1000,height:1500}});await b.close();})();
