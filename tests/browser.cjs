const {chromium}=require('playwright');
const {spawn}=require('child_process');
const fs=require('fs'),os=require('os'),path=require('path'),assert=require('assert');
(async()=>{
 fs.mkdirSync('docs/screenshots',{recursive:true});
 const dir=fs.mkdtempSync(path.join(os.tmpdir(),'jl-production-'));
 const server=spawn('python3',['server.py','--port','18765','--data-dir',dir],{cwd:path.resolve(__dirname,'..')});
 let browser;
 try{
  await new Promise((resolve,reject)=>{server.stdout.once('data',resolve);server.on('error',reject);server.on('exit',()=>reject(Error('server exited')));});
  browser=await chromium.launch({headless:true,executablePath:process.env.CHROME_PATH||undefined,args:['--no-sandbox']});
  const page=await browser.newPage({viewport:{width:1600,height:900}});
  const errors=[];page.on('pageerror',e=>errors.push(e.message));page.on('console',m=>{if(m.type()==='error')errors.push(m.text())});
  await page.goto('http://127.0.0.1:18765');await page.locator('#next').filter({hasText:'QUAL 8'}).waitFor();assert.equal(await page.locator('#ahead').innerText(),'1');
  assert.equal(await page.locator('#near-rows tr').count(),39);assert.equal(await page.getByRole('button',{name:'Standings',exact:true}).count(),0);
  await page.waitForTimeout(200);assert.equal(await page.title(),'JiggaLive 2027.1.0');assert.equal(await page.locator('.lab').count(),0);await page.screenshot({path:'docs/screenshots/01-dashboard.png'});
  await page.locator('#settings').click();await page.locator('#settings-panel').waitFor({state:'visible'});await page.screenshot({path:'docs/screenshots/02-settings.png'});await page.locator('#scroll-seconds').scrollIntoViewIfNeeded();await page.screenshot({path:'docs/screenshots/02b-rotation-settings.png'});
  await page.locator('#scroll-seconds').fill('2');await page.locator('#end-pause').fill('1');await page.locator('#team-pause').fill('2');
  await page.locator('#tba-file').setInputFiles({name:'key.txt',mimeType:'text/plain',buffer:Buffer.from('dummy-read-key-123\n')});
  await page.locator('#config-form button[type=submit]').click();await page.locator('#settings-panel').waitFor({state:'hidden'});
  const measure=()=>page.locator('#standings-scroll').evaluate(e=>({top:e.scrollTop,max:e.scrollHeight-e.clientHeight,high:e.querySelector('.highlight').getBoundingClientRect().top-e.getBoundingClientRect().top,height:e.clientHeight}));
  await page.waitForTimeout(200);let m=await measure();assert(m.top>0&&m.top<m.max&&m.high>=0&&m.high<m.height,JSON.stringify(m));
  // Observe a whole rotation across 2.5 s data refreshes, including both endpoints and own-team return.
  const seen={top:false,bottom:false,returned:false};for(let i=0;i<100;i++){await page.waitForTimeout(100);m=await measure();if(m.top<2)seen.top=true;if(seen.top&&m.max-m.top<2)seen.bottom=true;if(seen.bottom&&m.high>=20&&m.high<m.height-20&&Math.abs(m.top-m.max)>10){seen.returned=true;break;}}
  assert.deepStrictEqual(seen,{top:true,bottom:true,returned:true});await page.waitForTimeout(700);await page.screenshot({path:'docs/screenshots/03-standings-rotation.png'});
  await page.locator('#next-replay').click();await page.waitForFunction(()=>document.querySelector('#progress').textContent==='7/20');await page.locator('#next-replay').click();await page.locator('#next').filter({hasText:'QUAL 16'}).waitFor();assert.equal(await page.locator('#record').innerText(),'2–0–0');
  await page.locator('#simulate-conflict').click();await page.locator('.queue.conflict').waitFor();assert.equal(await page.locator('#next').innerText(),'QUAL 16');await page.screenshot({path:'docs/screenshots/04-conflict.png'});await page.locator('#simulate-conflict').click();await page.locator('.queue.conflict').waitFor({state:'hidden'});await page.locator('#offline').click();await page.locator('#conn').filter({hasText:'Offline'}).waitFor();assert(await page.locator('#next-replay').isDisabled());assert.equal(await page.locator('#next').innerText(),'QUAL 16');await page.screenshot({path:'docs/screenshots/05-offline.png'});await page.locator('#offline').click();await page.locator('#conn').filter({hasText:'Replay'}).waitFor();
  await page.locator('#settings').click();await page.locator('#settings-panel').waitFor({state:'visible'});assert((await page.locator('#tba-status').innerText()).includes('Key saved locally'));assert.equal(await page.locator('#scroll-seconds').inputValue(),'2');await page.locator('#clear-tba').check();await page.locator('#scroll-enabled').uncheck();await page.locator('#config-form button[type=submit]').click();await page.locator('#settings-panel').waitFor({state:'hidden'});await page.waitForTimeout(500);m=await measure();const start=m.top;await page.waitForTimeout(2500);assert(Math.abs((await measure()).top-start)<2);
  for(const [width,height] of [[1280,720],[1366,768],[600,960]]){await page.setViewportSize({width,height});await page.waitForTimeout(250);const dims=await page.evaluate(()=>({w:document.documentElement.scrollWidth,h:document.documentElement.scrollHeight}));assert(dims.w<=width,'horizontal overflow '+JSON.stringify(dims));if(width>=1100)assert(dims.h<=height,'vertical overflow '+JSON.stringify(dims));if(width===1280)await page.screenshot({path:'docs/screenshots/06-laptop-1280.png'});}
  assert.deepStrictEqual(errors,[]);console.log('Browser checks passed: rotation top/bottom/center, setting persistence and disable, key file import and clear, replay, offline, landscape/portrait, no console errors.');
 }finally{if(browser)await browser.close();server.kill();fs.rmSync(dir,{recursive:true,force:true});}
})().catch(e=>{console.error(e);process.exitCode=1});
