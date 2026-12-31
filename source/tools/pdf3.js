let w1,h1;const {chromium}=require('playwright');(async()=>{const dir=process.argv[2];const b=await chromium.launch();
for(const [f,w,h] of [['land',1875,1275],['45',1080,1350],['916',1080,1920]]){const p=await b.newPage({viewport:{width:w,height:h}});await p.goto(`file://${dir}/card_${f}.html`);await p.evaluate(()=>document.fonts.ready);
if(f==='land'){await p.addStyleTag({content:'body{width:1800px!important;height:1200px!important;overflow:hidden}.card{margin:-37.5px 0 0 -37.5px}'});w1=1800;h1=1200}else{w1=w;h1=h}
await p.pdf({path:`${dir}/cv_${f}.pdf`,width:w1+'px',height:h1+'px',printBackground:true,pageRanges:'1',margin:{top:0,right:0,bottom:0,left:0}})}
await b.close()})();
