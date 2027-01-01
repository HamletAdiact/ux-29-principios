
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {pathToFileURL}=require('node:url');
const html=path.resolve(process.argv[2]||path.join(__dirname,'..','ejemplos','29-principios','index.html'));
const output=process.argv[3]&&path.resolve(process.argv[3]);
if(output)fs.mkdirSync(output,{recursive:true});
const root=pathToFileURL(html).href;
let checks=0; const check=(condition,message)=>{checks++;assert(condition,message)};
(async()=>{
 const browser=await chromium.launch(process.env.CHROMIUM_PATH?{executablePath:process.env.CHROMIUM_PATH,headless:true}:{headless:true});
 const page=await browser.newPage({viewport:{width:1440,height:1000},reducedMotion:"reduce"});
 page.setDefaultTimeout(7000);
 const errors=[], network=[];
 page.on("pageerror",e=>errors.push(e.message));
 page.on("request",r=>{if(/^https?:/.test(r.url()))network.push(r.url())});
 await page.route(/^https?:/,r=>r.abort());
 try{
 await page.goto(root);
 check(await page.locator("[data-case]").count()===29,"29 cases");
 check(await page.locator("[data-link]").count()===29,"29 nav links");
 const ids=await page.locator("[data-case]").evaluateAll(es=>es.map(e=>e.id));check(new Set(ids).size===29,"IDs unique");
 check(await page.locator("[id]").evaluateAll(es=>new Set(es.map(e=>e.id)).size===es.length),"No duplicate HTML IDs");
 check(await page.locator("[data-case]:visible").count()===1,"Only active case visible");
 check(await page.locator('[data-link="p01"]').getAttribute("aria-current")==="page","Active navigation");
 if(output)await page.screenshot({path:path.join(output,"galeria.jpg"),type:"jpeg",quality:83});
 await page.locator("#search").fill("tesler");check(await page.locator("[data-link]:visible").count()===1,"Search Tesler");
 await page.locator("#search").fill("xxx");check(await page.locator("#matches").innerText().then(x=>x.includes("Sin coincidencias")),"Empty search");
 await page.locator("#clear").click();check(await page.locator("[data-link]:visible").count()===29,"Clear restores all");
 await page.locator("#category").selectOption("2");check(await page.locator("[data-link]:visible").count()===5,"Category has 5 rules");
 await page.locator("#clear").click();await page.locator('[data-link="p13"]').click();
 check(await page.locator("article:visible").getAttribute("id")==="p13","Select principle by navigation");
 check(await page.locator("#p13 h2").evaluate(x=>document.activeElement===x),"Focus on active heading");
 await page.goBack();check(await page.locator("article:visible").getAttribute("id")==="p01","Back returns previous case");
 const go=async n=>{const id="p"+String(n).padStart(2,"0");await page.goto(root+"#"+id);await page.locator("#"+id).waitFor({state:"visible"});return page.locator("#"+id+" .after")};
 const status=async (panel,expected)=>check((await panel.locator("[data-out]").innerText()).includes(expected),expected);
 const act=async(panel,name)=>panel.locator('[data-act="'+name+'"]').click();
 const fill=async(panel,q,value)=>panel.locator(q).fill(value);
 const choose=async(panel,q,value)=>panel.locator(q).selectOption(value);
 let p=await go(1);await fill(p,"[data-qty]","3");await status(p,"54");await fill(p,"[data-adjust]","-4");await status(p,"50");await page.locator('[data-reset="p01"]').click();await status(p,"36");
 p=await go(2);await p.locator('input[value="8"]').check();await status(p,"38");await p.locator('input[value="2"]').check();await status(p,"32");
 p=await go(3);await fill(p,"#p03-email","ana@example.invalid");check(await p.locator("#p03-email-error").isHidden(),"3 email fixed");await fill(p,"#p03-ext","123");await status(p,"Campos válidos");
 p=await go(4);await act(p,"start");await status(p,"En espera");await act(p,"fail");await status(p,"Fallo");await act(p,"retry");await status(p,"1 reserva");check(await p.locator('[data-act="retry"]').isDisabled(),"4 retry disabled after success");
 p=await go(5);await act(p,"new");await status(p,"frecuente");await act(p,"escalate");await status(p,"excepcional");
 p=await go(6);await p.locator('[data-act="draft"]').first().click();await status(p,"Borrador guardado");check(await p.locator("button[disabled]").count()===2,"6 send disabled");
 p=await go(7);await p.locator("summary").click();await p.locator("[data-filter]").check();await p.locator("summary").click();await status(p,"3 productos");check(await p.locator("[data-product]:visible").count()===3,"7 filters visible products");await act(p,"clear");await status(p,"6 productos");check(await p.locator("[data-product]:visible").count()===6,"7 restores product grid");await p.locator("summary").click();await choose(p,"[data-color]","frio");await status(p,"3 productos · Frío");await p.locator("summary").click();await act(p,"clear");await status(p,"6 productos");check(await p.locator("summary").evaluate(x=>document.activeElement===x),"7 focus returns");
 p=await go(8);check((await p.locator("[data-title]").innerText()).includes("documentación"),"8 matching long title");await p.locator("[data-long]").check();check((await p.locator("[data-title]").innerText())==="Almacenamiento anual","8 short title");await p.locator("[data-long]").uncheck();check((await p.locator("[data-title]").innerText()).includes("documentación"),"8 restored long title");await act(p,"choose");await status(p,"No hay contratación");
 p=await go(9);await p.locator("[data-act=next]").focus();await page.keyboard.press("Enter");await status(p,"Revisión local");
 p=await go(10);await fill(p,"[data-search]","carpeta");await status(p,"1 resultado");await fill(p,"[data-search]","xyz");await status(p,"Sin resultados");
 p=await go(11);await p.locator("[data-step]").nth(0).check();await p.locator("[data-step]").nth(1).check();await fill(p,"[data-deadline]","2027-01-20");await act(p,"save");await status(p,"2 de 3");
 p=await go(12);await fill(p,"[data-a]","8");check((await p.locator("[data-total-a]").innerText()).includes("80"),"12 group A recalculated");check((await p.locator("[data-total-b]").innerText()).includes("40"),"12 group B unchanged");
 p=await go(13);await p.locator("[data-opt]").check();await act(p,"save");await status(p,"aceptadas");await p.locator("[data-opt]").uncheck();await act(p,"reopen");check(await p.locator("[data-opt]").isChecked(),"13 saved selection");await act(p,"reset");check(!(await p.locator("[data-opt]").isChecked()),"13 safe reset");
 p=await go(14);await fill(p,"[data-note]","Nota ficticia");await act(p,"add");await status(p,"1 nota");await fill(p,"[data-note]","Otra nota");await act(p,"add");await status(p,"2 notas");
 p=await go(15);await choose(p,"[data-col]","3");await status(p,"Miércoles: 13 horas");check(await p.locator(".connected").count()===3,"15 connected header and two rows");
 p=await go(16);await choose(p,"[data-format]","CSV");await act(p,"prepare");await status(p,"CSV");await choose(p,"[data-format]","PDF");await act(p,"prepare");await status(p,"PDF");
 p=await go(17);await p.locator("[data-long]").check();check((await p.locator("[data-title]").innerText()).includes("documentación"),"17 long title");await act(p,"b");await status(p,"Proyecto B");
 p=await go(18);await act(p,"resolve");await status(p,"0 excepciones");check(await p.locator(".exception").count()===0,"18 exception cleared");
 p=await go(19);await p.locator("[data-step]").nth(0).check();await status(p,"1 de 3");await act(p,"add");await status(p,"1 de 4");await p.locator("[data-step]").nth(0).uncheck();await status(p,"0 de 4");
 p=await go(20);await act(p,"resume");await status(p,"Retomado");await act(p,"finish");check(await p.locator("[data-draft]").isHidden(),"20 finalized hides alert");await act(p,"pause");await act(p,"discard");await status(p,"descartado");
 p=await go(21);await act(p,"reverse");await status(p,"2 cambios");await act(p,"duplicate");await status(p,"bloqueada");check(await p.locator("[data-duplicate]").count()===1,"21 duplicate rendered");await act(p,"duplicate");await status(p,"2 cambios");check(await p.locator("[data-duplicate]").count()===0,"21 duplicate removed");
 p=await go(22);await p.locator("[data-filter]").check();await status(p,"2 comprobantes");await act(p,"legit");await status(p,"1 comprobantes");await p.locator("[data-filter]").uncheck();await status(p,"5 comprobantes");
 p=await go(23);await fill(p,"[data-number]","1520");await status(p,"+270");await fill(p,"[data-number]","125");await status(p,"-1125");check(await p.locator("[data-bar]").evaluate(e=>e.style.width)==="5%","23 scale");
 p=await go(24);await act(p,"pause");await act(p,"resume");await status(p,"Reanudado en I-02");await act(p,"remove");await act(p,"resume");await status(p,"Bloqueado");
 p=await go(25);await act(p,"prepare");await status(p,"revisión pendiente");check(await p.locator('[data-act="confirm"]').isDisabled(),"25 cannot skip review");await act(p,"review");await act(p,"confirm");await status(p,"Completado");
 p=await go(26);await act(p,"apply");await status(p,"0 registros");await choose(p,"[data-mode]","Simular");await act(p,"apply");await status(p,"0 registros");await choose(p,"[data-mode]","Registrar (local)");await act(p,"apply");await status(p,"1 registros");
 p=await go(27);const coords=await p.locator(".stable-toolbar button").evaluateAll(es=>es.map(x=>x.getBoundingClientRect().left));await fill(p,"[data-search]","factura");await status(p,"1 registros");check(JSON.stringify(coords)===JSON.stringify(await p.locator(".stable-toolbar button").evaluateAll(es=>es.map(x=>x.getBoundingClientRect().left))),"27 positions stable");
 p=await go(28);check(await p.locator('[data-act=accept]').isDisabled(),"28 evidence gate");await choose(p,"[data-suggestion]","wrong");await act(p,"evidence");check((await p.locator("[data-evidence]").innerText()).includes("papel"),"28 independent reference");await act(p,"correct");await status(p,"corregida");
 p=await go(29);await choose(p,"[data-scenario]","tie");await status(p,"diferencia 0");await choose(p,"[data-scenario]","zero");check(await p.locator("[data-bar-a]").evaluate(e=>e.style.width)==="0%","29 zero");await choose(p,"[data-scenario]","sign");check(await p.locator("[data-bar-a]").evaluate(e=>e.style.left)==="25%","29 negative left");check(await p.locator("[data-bar-b]").evaluate(e=>e.style.left)==="50%","29 positive right");
 for(const width of [320,375,768,1280,1440]){
  await page.setViewportSize({width,height:1000});
  for(let n=1;n<=29;n++){
   const panel=await go(n);
   const art=panel.locator("xpath=ancestor::article");
   await page.locator('[data-reset="p'+String(n).padStart(2,"0")+'"]').click();
   check(await art.locator(".variant:visible").count()===2,"Visible both variants "+n+" @"+width);
   check(await art.evaluate(el=>el.scrollWidth<=el.clientWidth+2),"No article horizontal overflow "+n+" @"+width);
   check(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2),"No page overflow "+n+" @"+width);
   check(await panel.evaluate(el=>[...el.querySelectorAll("button,input:not([type=checkbox]):not([type=radio]),select,summary,textarea")].filter(x=>x.getClientRects().length&&getComputedStyle(x).visibility!=="hidden").every(x=>x.getBoundingClientRect().height>=42)),"Visible controls >=42px "+n+" @"+width);
   if(output&&width===1440)await art.screenshot({path:path.join(output,'p'+String(n).padStart(2,"0")+'.jpg'),type:"jpeg",quality:80});
   if(output&&width===375&&[1,8,21,29].includes(n))await art.screenshot({path:path.join(output,'p'+String(n).padStart(2,"0")+'-movil.jpg'),type:"jpeg",quality:80});
  }
 }
 check(errors.length===0,"No script errors: "+errors.join(", "));
 check(network.length===0,"No network requests: "+network.join(", "));
 console.log(JSON.stringify({browser:browser.version(),principles:29,checks,viewports:[320,375,768,1280,1440],errors,network},null,2));
 } finally {await browser.close()}
})().catch(e=>{console.error(e.stack);process.exitCode=1});

