const {chromium}=require('playwright');(async()=>{const [,,dir,out]=process.argv;const b=await chromium.launch();
const one=async(f,w,h,name,clip)=>{const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});await p.goto(`file://${dir}/card_${f}.html`);await p.evaluate(()=>document.fonts.ready);
 const r=await p.evaluate(()=>['16px Borel','16px Delius'].map(x=>document.fonts.check(x)));await p.screenshot({path:`${out}/${name}`,clip});
 if(f==='land')await p.pdf({path:`${dir}/print_raw.pdf`,width:'6.25in',height:'4.25in',scale:0.32,printBackground:true,margin:{top:0,right:0,bottom:0,left:0},preferCSSPageSize:false});console.log(name,r)};
await Promise.all([one('land',1875,1275,'1-Postcard-Landscape-6x4.png',{x:37.5,y:37.5,width:1800,height:1200}),one('45',1080,1350,'2-Instagram-Post-4x5.png'),one('916',1080,1920,'3-Story-9x16.png')]);await b.close()})()
