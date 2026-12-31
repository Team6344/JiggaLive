'use strict';
const el=id=>document.getElementById(id);
const txt=(id,val)=>{el(id).textContent=val??'—';};
let state=null, auto=null, playing=null, cfg=null, timer=null,reqVersion=0;
let display={scrollEnabled:true,scrollSeconds:20,endPauseSeconds:2,teamPauseSeconds:45};
let standingsSig='',contextSig='',configSig='',phase='hold',phaseStart=0,from=0,to=0,span=0,reset=true;
const scrollBox=()=>el('standings-scroll');
function centered(){
 const box=scrollBox(),row=box.querySelector('tr.highlight');if(!row)return 0;
 const head=box.querySelector('thead').offsetHeight;
 const rows=[...box.querySelectorAll('tbody tr')];
 const visible=Math.max(1,Math.floor((box.clientHeight-head)/Math.max(1,row.offsetHeight)));
 const start=rows[Math.max(0,rows.indexOf(row)-Math.floor(visible/2))];
 const top=start.getBoundingClientRect().top-box.getBoundingClientRect().top+box.scrollTop;
 return Math.max(0,Math.min(box.scrollHeight-box.clientHeight,top-head));
}
function maxScroll(){const b=scrollBox();return Math.max(0,b.scrollHeight-b.clientHeight);}
function move(now,next,target){const b=scrollBox();phase=next;phaseStart=now;from=b.scrollTop;to=target;span=1000*display.scrollSeconds*Math.abs(to-from)/Math.max(1,maxScroll());}
function startHold(now){const b=scrollBox();b.scrollTop=centered();phase='hold';phaseStart=now;}
function rotation(now){
 const b=scrollBox();
 if(reset){reset=false;startHold(now);}
 if(!display.scrollEnabled||maxScroll()<2){requestAnimationFrame(rotation);return;}
 if(el('settings-panel').open||document.hidden){reset=true;requestAnimationFrame(rotation);return;}
 if(phase==='hold'&&now-phaseStart>=1000*display.teamPauseSeconds)move(now,'up',0);
 else if(phase==='top'&&now-phaseStart>=1000*display.endPauseSeconds)move(now,'down',maxScroll());
 else if(phase==='bottom'&&now-phaseStart>=1000*display.endPauseSeconds)move(now,'return',centered());
 else if(['up','down','return'].includes(phase)){
  const p=span===0?1:Math.min(1,(now-phaseStart)/span);
  b.scrollTop=from+(to-from)*p;
  if(p>=1){phase=phase==='up'?'top':phase==='down'?'bottom':'hold';phaseStart=now;if(phase==='hold')b.scrollTop=centered();}
 }
 requestAnimationFrame(rotation);
}
window.addEventListener('resize',()=>{reset=true;});requestAnimationFrame(rotation);

const fetchJson=async(path,body)=>{
 const r=await fetch(path,body===undefined?{cache:'no-store'}:{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
 const data=await r.json();if(!r.ok)throw Error(data.error||'Request failed');return data;
};
const record=r=>r?.record?.every(v=>Number.isInteger(v))?r.record.join('–'):'—';
const rp=r=>typeof r?.rp==='number'?r.rp.toFixed(2):'—';
const timeFmt=n=>n?new Date(n*1000).toLocaleTimeString([], {hour:'numeric',minute:'2-digit'}):'';
const name=n=>String(n)+(n===6344?' · Yale Jiggawattz':'');
function table(id,rows,team){
 const body=el(id);body.replaceChildren();
 if(!rows.length){const tr=document.createElement('tr'),td=document.createElement('td');td.colSpan=4;td.textContent='Awaiting rankings';tr.append(td);body.append(tr);return;}
 for(const r of rows){const tr=document.createElement('tr');if(r.team===team)tr.className='highlight';
 for(const v of [r.rank??'—',name(r.team),record(r),rp(r)]){const td=document.createElement('td');td.textContent=v;tr.append(td);}body.append(tr);}
}
function teamList(id,teams,team){const box=el(id);box.replaceChildren();
 if(!teams?.length){box.textContent='—';return;}teams.forEach((n,i)=>{if(i)box.append(' · ');const s=document.createElement('span');s.textContent=n;if(n===team)s.className='our';box.append(s);});}
function stopVideo(){el('player').hidden=true;el('player').removeAttribute('src');el('feed-center').hidden=false;el('close-video').hidden=true;playing=null;}
function render(s){
 state=s;const rep=s.mode==='replay', off=s.status==='offline', live=s.status==='connected', next=s.next, row=s.rankings.find(r=>r.team===s.team);
 document.body.classList.toggle('offline',off);document.body.classList.toggle('replay',rep);document.body.classList.toggle('loading',s.status==='loading');
 txt('event',s.event);txt('mode',rep?'HISTORICAL REPLAY · 2027.1.0':'EVENT DATA · 2027.1.0');
 txt('conn',off?'Offline':rep?'Replay':live?'Connected':'Loading');
 txt('updated',rep?(off?'Simulated disconnect':'Historical replay · not live'):s.updated?('Last fetch '+new Date(s.updated*1000).toLocaleTimeString()):s.error||'Waiting for event data');
 txt('team-label','Team '+s.team+' · Next match');txt('match-tag',rep?'REPLAY':off?'CACHED':'TBA');txt('next',next?.name||(s.total?'NO MATCH':'—'));txt('station',next?.station||'');
 txt('timing',next?(next.timeKind+' '+timeFmt(next.time)+(s.ahead!=null?' · '+s.ahead+' before ours':'')+(off&&!rep?' (cached)':'')):(s.total?'No remaining scheduled match for this team':'Awaiting schedule'));
 txt('queue',s.queue?.text);txt('qsource',s.queue?.source);el('queue').parentElement.classList.toggle('conflict',!off&&s.queue?.state==='conflict');el('queue').parentElement.classList.toggle('ours',!off&&s.queue?.state==='ours');teamList('red',next?.red,s.team);teamList('blue',next?.blue,s.team);
 txt('rank-label',s.rankLabel);txt('rank',row?.rank?'#'+row.rank:'—');txt('record',record(row));txt('rp',rp(row));document.querySelectorAll('.rp-head').forEach(e=>e.textContent=rep?'RP (not replayed)':s.rpLabel);
 txt('last',s.last?.name||'—');txt('last-score',s.last?.score?'Red '+s.last.score[0]+' · Blue '+s.last.score[1]:'No result');txt('ahead',s.ahead);txt('progress',s.total?s.completed+'/'+s.total:'—');txt('clock',rep?'First 20 qualification matches':new Date().toLocaleTimeString([], {hour:'numeric',minute:'2-digit'}));
 txt('rank-tag',rep?'UNOFFICIAL W–L–T':off?'CACHED':'TBA');
 if(s.display){display={...display,...s.display};const d=JSON.stringify(display);if(d!==configSig){configSig=d;reset=true;}}
 const ctx=s.eventKey+'/'+s.team+'/'+s.mode;
 const sig=JSON.stringify([s.team,s.rankings]);if(ctx!==contextSig){contextSig=ctx;reset=true;}
 if(sig!==standingsSig){standingsSig=sig;const old=scrollBox().scrollTop;table('near-rows',s.rankings,s.team);scrollBox().scrollTop=old;if(phase==='hold'||!display.scrollEnabled)reset=true;}

 txt('source','JL 2027.1.0 · '+s.source+(s.error?' · '+s.error:''));el('event-link').href='https://www.thebluealliance.com/event/'+encodeURIComponent(s.eventKey||'2026mibel');
 el('replay-controls').hidden=!rep;el('prev').disabled=off||s.cursor<=0;el('next-replay').disabled=off||s.cursor>=20;el('auto').disabled=off||s.cursor>=20;txt('offline',off?'Reconnect replay':'Simulate offline');el('simulate-conflict').disabled=off;txt('simulate-conflict',s.simulatedConflict?'Clear conflict':'Simulate conflict');
 if(!rep||off||s.cursor>=20){if(auto){clearInterval(auto);auto=null;txt('auto','▶ Advance automatically');}}
 const stream=s.webcasts?.[0];
 if(off||playing&&(playing!==stream?.embed))stopVideo();
 txt('video-tag',off?'OFFLINE':rep?'ARCHIVED MATCH':stream?'AVAILABLE':'NO FEED');
 txt('vidtitle',off?'Webcast unavailable':rep?'Historical match recording':'Official event webcast');
 txt('viddetail',off?'Last confirmed data retained. Reconnecting…':rep?'Optional Q8 recording · not synchronized with replay clock.':stream?stream.label:'No supported webcast listed for this event.');
 el('watch').hidden=off||!stream?.embed;el('external').hidden=off||!stream?.url;el('external').href=stream?.url||'#';txt('webcasts',stream&&!off?(rep?'Archived Q8 video':'Official webcast listed'):'');
}
async function refresh(){const v=++reqVersion;try{const s=await fetchJson('/api/state');if(v===reqVersion)render(s);}catch(e){if(v!==reqVersion)return;if(state)render({...state,status:'offline',queue:{text:'Queue not live',source:'Check official queuer'},error:'Local service unavailable'});else txt('conn','Service unavailable');}}
async function replayStep(body){try{++reqVersion;render(await fetchJson('/api/replay',body));}catch(e){txt('source','Replay update failed');}}

el('prev').onclick=()=>replayStep({delta:-1});el('next-replay').onclick=()=>replayStep({delta:1});
el('offline').onclick=()=>replayStep({offline:state?.status!=='offline'});el('simulate-conflict').onclick=()=>replayStep({conflict:!state?.simulatedConflict});
el('auto').onclick=()=>{if(auto){clearInterval(auto);auto=null;txt('auto','▶ Advance automatically');}else{auto=setInterval(()=>replayStep({delta:1}),5000);txt('auto','Ⅱ Pause replay');}};
el('watch').onclick=()=>{const stream=state?.webcasts?.[0];if(!stream?.embed||!['connected','replay'].includes(state.status))return;playing=stream.embed;el('player').src=playing;el('player').hidden=false;el('feed-center').hidden=true;el('close-video').hidden=false;};
el('close-video').onclick=stopVideo;
el('settings').onclick=async()=>{try{cfg=await fetchJson('/api/config');el('config-mode').value=cfg.mode;el('config-team').value=cfg.team;el('config-event').value=cfg.event;el('tba-file').value='';el('nexus-file').value='';el('clear-tba').checked=false;el('clear-nexus').checked=false;txt('tba-status',cfg.hasTba?'Key saved locally. Choose a file only to replace it.':'No key saved.');txt('nexus-status',cfg.hasNexus?'Key saved locally.':'Optional; no key saved.');el('scroll-enabled').checked=cfg.scrollEnabled;el('scroll-seconds').value=cfg.scrollSeconds;el('end-pause').value=cfg.endPauseSeconds;el('team-pause').value=cfg.teamPauseSeconds;txt('config-error','');el('settings-panel').showModal();}catch(e){txt('source','Unable to open settings');}};
el('dismiss').onclick=()=>el('settings-panel').close();
el('config-form').onsubmit=async e=>{e.preventDefault();try{const d={mode:el('config-mode').value,team:Number(el('config-team').value),event:el('config-event').value,clearTbaKey:el('clear-tba').checked,clearNexusKey:el('clear-nexus').checked,scrollEnabled:el('scroll-enabled').checked,scrollSeconds:Number(el('scroll-seconds').value),endPauseSeconds:Number(el('end-pause').value),teamPauseSeconds:Number(el('team-pause').value)};for(const [id,key] of [['tba-file','tbaKey'],['nexus-file','nexusKey']]){const f=el(id).files[0];if(f){if(f.size>2048)throw Error('Choose a small text file containing only the key.');d[key]=await f.text();}}await fetchJson('/api/config',d);el('settings-panel').close();stopVideo();await refresh();}catch(e){txt('config-error',e.message);}};
refresh();timer=setInterval(refresh,2500);
