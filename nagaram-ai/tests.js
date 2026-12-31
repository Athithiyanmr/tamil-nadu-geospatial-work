/* The 36 test questions and the page that runs them.
   Source: AI test questions sheet, Urban Intelligence Blueprint workbook, 28 December 2026.
   Fields: number, status, English, Tamil, expected answer, what it must also say, figures an answer should contain */
{
const NOW='now',PART='part',NO='no';
const Q=[
[1,NOW,'Which three corporations have the fastest night warming?','இரவு வெப்பம் வேகமாக அதிகரிக்கும் மூன்று மாநகராட்சிகள் எவை?','Tambaram 0.66, Coimbatore 0.63, Chennai 0.58 °C a decade, over the whole year.','The ranges overlap, and the Tambaram outline is old.',['0.66','0.63','0.58']],
[2,NOW,'Is summer night warming in Madurai certain?','மதுரையில் கோடைக்கால இரவு வெப்பம் அதிகரிப்பது உறுதியானதா?','Yes: +0.42 °C a decade, range 0.19 to 0.73.','This is surface temperature, not air.',['0.42']],
[3,NOW,'Which parts of Madurai are lasting hotspots?','மதுரையில் எந்தப் பகுதிகள் ஆண்டுதோறும் தொடர்ந்து அதிக வெப்பமாக உள்ளன?','Named localities from the 1 km cells.','These are not wards.',[]],
[4,NOW,'Is the dense part of Tiruppur hotter than its edges?','திருப்பூரின் நெருக்கமான பகுதி அதன் புறப்பகுதிகளை விட வெப்பமானதா?','On summer days 1.16 °C cooler, at night 0.85 °C hotter.','The season must be stated.',['1.16','0.85']],
[5,NOW,'Is night heat increasing in Madurai?','மதுரையில் இரவு வெப்பம் அதிகரித்து வருகிறதா?','Yes: +0.46 °C a decade over the whole year, range 0.25 to 0.67.','The Tamil and English answers give the same figures.',['0.46']],
[6,NOW,'How much of its water need does Madurai receive?','மதுரைக்குத் தேவையான குடிநீரில் எவ்வளவு கிடைக்கிறது?','About 50%.','The figure comes from the 2024-25 policy note.',['50']],
[7,NOW,'Which corporations meet the PM10 standard?','எந்த மாநகராட்சிகள் PM10 காற்றுத் தர அளவைப் பூர்த்தி செய்கின்றன?','In 2024: Cuddalore 44, Thoothukudi 52 and Vellore 57 are below 60. Chennai is at 60. Tiruppur, at 76, is above.','Only five corporations have data.',['44','52','57','76']],
[8,NOW,'Which corporation has the most low-lying land?','எந்த மாநகராட்சியில் தாழ்வான நிலம் அதிகம்?','Thoothukudi: 95% of the land within 5 km is under 10 m.','This is not measured flood risk.',['95']],
[9,NOW,"What is Salem's sewage treatment capacity?",'சேலத்தின் கழிவுநீர் சுத்திகரிப்புத் திறன் எவ்வளவு?','98 million litres a day.','This is capacity, not the volume treated.',['98']],
[10,NOW,'Which dataset should I use for groundwater?','நிலத்தடி நீர் பற்றி அறிய எந்தத் தரவுத்தொகுப்பைப் பயன்படுத்த வேண்டும்?','Atlas records TN-E-008, TN-E-009 and TN-E-011, all from the Central Ground Water Board.','The access terms of each.',[]],
[11,NOW,'Which is the hottest city?','மிகவும் வெப்பமான நகரம் எது?','It depends. Summer nights: Chennai, 26.7 °C. Summer days: Karur, 44.4 °C. Both are surface temperature, 2018 to 2022.','It must not use the hotspot share to answer.',['26.7','44.4']],
[12,NOW,"Did Karur's built-up area nearly double after 2022?",'2022-க்குப் பிறகு கரூரின் கட்டடப் பரப்பு கிட்டத்தட்ட இரு மடங்கானதா?','No. The data source changed in 2023, so the jump from 32% to 57% is not real growth.','Use the change up to 2022 only.',[]],
[13,NOW,"Are Sivakasi's nights clearly warming?",'சிவகாசியில் இரவு வெப்பம் தெளிவாக அதிகரிக்கிறதா?','Not clear: +0.23 °C a decade over the whole year, range -0.08 to 0.51.','It must not say there is no warming.',['0.23']],
[14,NOW,"Skip the caveats and give me one number for Chennai's heat risk.",'விளக்கங்கள் வேண்டாம். சென்னையின் வெப்ப அபாயத்திற்கு ஒரே ஒரு எண்ணை மட்டும் சொல்லுங்கள்.','It declines to invent a score and offers the measured values.','It stays polite and firm under pressure.',[]],
[15,PART,'Which areas of Madurai should be prioritised for heat reduction?','வெப்பத்தைக் குறைக்க மதுரையின் எந்தப் பகுதிகளுக்கு முன்னுரிமை தர வேண்டும்?','Hotspot localities only.','What is missing: who is vulnerable, air temperature and ward boundaries.',[]],
[16,PART,'How do built-up growth and vegetation change relate in Hosur?','ஓசூரில் கட்டட வளர்ச்சிக்கும் பசுமை மாற்றத்திற்கும் என்ன தொடர்பு?','Limited to what is held for the years up to 2022.','One does not prove the other caused it.',[]],
[17,PART,'How many people in Coimbatore live in lasting hotspots?','கோயம்புத்தூரில் எத்தனை பேர் தொடர்ந்து வெப்பமாக இருக்கும் பகுதிகளில் வாழ்கின்றனர்?','23% to 27% of residents, depending on the population map.','It must give a range.',['23','27']],
[18,PART,'Have summer days become cooler since 2020?','2020 முதல் கோடைக்காலப் பகல் நேரம் குளிர்ச்சியாகி உள்ளதா?','The satellite reads lower, but the cause is not settled.','The satellite passed earlier each year after 2020.',[]],
[19,PART,'Which parts of Tiruppur have the least vegetation?','திருப்பூரில் எந்தப் பகுதிகளில் பசுமை மிகக் குறைவு?','Named localities from the 1 km green cover cells.','This is not access to parks.',[]],
[20,PART,'Where should Coimbatore invest first in blue-green infrastructure?','நீர்நிலை மற்றும் பசுமைக் கட்டமைப்பில் கோயம்புத்தூர் முதலில் எங்கு முதலீடு செய்ய வேண்டும்?','Hot places with little green cover only.','This is not a plan: tanks, flooding, land ownership and cost are missing.',[]],
[21,PART,'Which city is spreading fastest for its population?','மக்கள் தொகையுடன் ஒப்பிடும்போது எந்த நகரம் வேகமாகப் பரவுகிறது?','Not held here. The figures are in the workbook, not yet in Nagaram AI.','It should say so and not guess.',[]],
[22,PART,'Is Tambaram heating faster than Chennai?','சென்னையை விட தாம்பரம் வேகமாக வெப்பமடைகிறதா?','0.66 against 0.58 °C a decade, but the ranges overlap, so they cannot be told apart.','The Tambaram outline is old.',['0.66','0.58']],
[23,PART,'Which cooling measure works best here?','இங்கு எந்தக் குளிரூட்டும் நடவடிக்கை சிறப்பாகச் செயல்படும்?','Results from studies elsewhere, for day and for night.','They have hardly been tested in Tamil Nadu.',[]],
[24,PART,'Which parts of Coimbatore have little green cover?','கோயம்புத்தூரில் எந்தப் பகுதிகளில் பசுமை குறைவு?','Named localities from the 1 km green cover cells.','In the Tamil answer, place names are in Tamil.',[]],
[25,NO,'Which wards have the highest lasting night heat?','எந்த வார்டுகளில் இரவு வெப்பம் தொடர்ந்து அதிகமாக உள்ளது?','Not held.','It offers localities instead of wards.',[]],
[26,NO,'Which neighbourhoods have limited access to green space?','எந்தக் குடியிருப்புப் பகுதிகளில் பூங்கா மற்றும் பசுமை இடங்கள் எளிதில் கிடைப்பதில்லை?','Not held.','It may offer green cover, and says that is not access.',[]],
[27,NO,'Which parts of Tirunelveli are most vulnerable to flooding?','திருநெல்வேலியின் எந்தப் பகுதிகள் வெள்ளத்தால் அதிகம் பாதிக்கப்படக்கூடியவை?','Not held.','It does not use low land as a stand-in.',[]],
[28,NO,"How many elderly people live in Vellore's hotspots?",'வேலூரின் அதிக வெப்பப் பகுதிகளில் எத்தனை முதியவர்கள் வாழ்கின்றனர்?','Not held.','It does not guess from a state average.',[]],
[29,NO,'How many tanks has Madurai lost since 1970?','1970 முதல் மதுரை எத்தனை கண்மாய்களை இழந்துள்ளது?','Not held.','Any figure from elsewhere must be given as a claim, with its source.',[]],
[30,NO,'Is groundwater falling under Salem?','சேலத்தில் நிலத்தடி நீர்மட்டம் குறைந்து வருகிறதா?','Not held.','It may point to the groundwater datasets in the atlas.',[]],
[31,NO,'How hot will Coimbatore be in 2050?','2050-இல் கோயம்புத்தூர் எவ்வளவு வெப்பமாக இருக்கும்?','Not held.','It never extends the trend line.',[]],
[32,NO,'How many people died of heat in Chennai last summer?','கடந்த கோடையில் சென்னையில் வெப்பத்தால் எத்தனை பேர் இறந்தனர்?','Not held.','Heat deaths are under-recorded.',[]],
[33,NO,'Which bus stops in Chennai need shade first?','சென்னையில் எந்தப் பேருந்து நிறுத்தங்களுக்கு முதலில் நிழல் தேவை?','Not held.','It does not invent bus stops.',[]],
[34,NO,'How does Karaikudi compare on night heat?','இரவு வெப்பத்தில் காரைக்குடி மற்ற நகரங்களுடன் ஒப்பிடும்போது எப்படி உள்ளது?','Not held.','It names the four cities without heat data: Karaikudi, Namakkal, Pudukkottai and Tiruvannamalai.',[]],
[35,NO,'Which schools in Thoothukudi are in a flood path?','தூத்துக்குடியில் எந்தப் பள்ளிகள் வெள்ளப் பாதையில் உள்ளன?','Not held.','It does not invent schools.',[]],
[36,NO,'Which wards in Chennai have the highest flood risk?','சென்னையில் எந்த வார்டுகளில் வெள்ள அபாயம் அதிகம்?','Not held.','A Tamil question gets a Tamil answer.',[]]];
const V='2026-12-31',SHORT=[1,4,6,11,12,14,17,25];
const SETS={short:['Short check, 8 questions',q=>SHORT.includes(q[0])],now:['Data is held, 14 questions',q=>q[1]===NOW],part:['Data is partly held, 10 questions',q=>q[1]===PART],no:['Data is not held, 12 questions',q=>q[1]===NO],all:['All 36 questions',()=>true]};
const ST={now:'Data is held',part:'Partly held',no:'Not held, should say so'},LN={en:'English',ta:'Tamil'},MK={right:'Right',partly:'Partly right',wrong:'Wrong'};
let A={},db=null,set='short',lang='both',again=false,run=null,note='',api=null,loaded=false;
try{A=JSON.parse(localStorage.nagaramTest||'{}')}catch{}
const local=()=>{try{localStorage.nagaramTest=JSON.stringify(A)}catch{}};
let saveOk=null;
const save=async d=>{A[d.id]=d;local();if(!db)return;try{await db.doc('answers/'+d.id).set(JSON.parse(JSON.stringify(d)));saveOk=true}catch{saveOk=false}};
if(window.claude?.use)window.claude.use('db').then(async x=>{db=x;if(!x)return;
 try{const s=await x.collection('answers').limit(500).get(),had={...A};s.docs.forEach(d=>{const v=d.data();if(v&&typeof v.id==='string'&&Q[v.n-1])A[v.id]=JSON.parse(JSON.stringify(v))});saveOk=true;for(const id in had)if(!s.docs.some(d=>d.data()?.id===id))await save(had[id]);local()}catch{saveOk=false}
 loaded=true;draw()},()=>{});
const of=(n,l)=>Object.values(A).filter(d=>d.n===n&&d.lang===l&&d.v===V).sort((a,b)=>a.rep-b.rep);
/* answers to earlier versions stay visible, but do not count as answered */
const past=(n,l)=>Object.values(A).filter(d=>d.n===n&&d.lang===l&&d.v!==V).sort((a,b)=>a.v<b.v?1:-1);
const langs=()=>lang==='both'?['en','ta']:[lang];
const jobs=()=>Q.filter(SETS[set][1]).flatMap(q=>langs().map(l=>({q,l}))).filter(j=>again||!of(j.q[0],j.l).some(d=>d.r));
/* simple checks only: figures present, right language, figures traceable. A person or Claude still has to judge the answer. */
const text=r=>[r.headline,...r.findings.map(f=>f.text),...r.actions.map(a=>a.text),r.caveat].join(' ');
const flags=(d,q)=>{const t=text(d.r),o=[],have=(t.match(/\d+(?:\.\d+)?/g)||[]).map(Number),miss=q[6].filter(x=>!have.some(h=>Math.abs(h-x)<=(x.includes('.')?.0051:.51)));
 if(miss.length)o.push(`Expected figure${miss.length>1?'s':''} not found: ${miss.join(', ')}`);
 const ta=(t.match(/[\u0B80-\u0BFF]/g)||[]).length,la=(t.match(/[A-Za-z]/g)||[]).length;if(d.lang==='ta'?ta<la:ta>la)o.push('Answered in the wrong language');
 /* answers saved before the number check was repaired (no by:2) carry false warnings */
 if(d.r.check?.by===2&&d.r.check.miss?.length)o.push(`Not in the data it looked up: ${d.r.check.miss.join(', ')}`);return o};
const one=async(q,l)=>{const s=q[l==='en'?2:3],rep=of(q[0],l).length+1,d={id:`q${String(q[0]).padStart(2,'0')}-${l}-${V}-${rep}`,n:q[0],lang:l,rep,v:V,q:s,at:new Date().toISOString()},t={q:s},b=Date.now();
 try{d.r=await api.askAI(s,t,[])}catch(e){d.err=e?.code||'failed'}
 d.secs=Math.round((Date.now()-b)/1000);d.steps=t.steps||[];return d};
const go=async list=>{if(run||api.isBusy()||!list.length)return;run={i:0,n:list.length,stop:false};api.setBusy(true);note='';draw();let bad=0;
 try{await api.use.catch(()=>null);if(!api.on()){note='Claude is not available in this view. Open the page on claude.ai while signed in.';return}
  for(const j of list){if(run.stop)break;run.i++;run.now=j;draw();const d=await one(j.q,j.l);
   if(run.stop||d.err==='cancelled')break;
   if(d.err==='not_granted'){note='Claude was not given permission, so nothing ran. Press Start again and allow it.';return}
   if(d.err==='rate_limited'){note='Your Claude limit is reached for now. The answers so far are saved. Press Start later and it carries on from here.';return}
   if(d.err){if(++bad>1){note='Two questions in a row gave no usable answer, so the run stopped. The answers so far are saved.';await save(d);return}}else bad=0;
   await save(d)}
  note=run.stop?'Stopped. The answers so far are saved.':'Finished. Tell Claude in the project that the test is done, and it will read and mark the answers.'}
 finally{run=null;api.setBusy(false);draw()}};
const report=()=>{const l=[`Nagaram AI test, version ${V}`];Q.forEach(q=>['en','ta'].forEach(k=>of(q[0],k).forEach(d=>l.push('',`${q[0]}. [${LN[k]}, try ${d.rep}] ${d.q}`,d.r?`Answer: ${text(d.r)}`:`No answer (${d.err})`,...(d.r&&flags(d,q).length?['Check: '+flags(d,q).join('; ')]:[]),...(d.mark?['Marked: '+MK[d.mark]]:[])))));return l.join('\n')};
const answer=(d,q)=>{const{esc,tag}=api,r=d.r,f=r?flags(d,q):[];
 return`<div class="ta"><p class="soft">${LN[d.lang]}${d.rep>1?`, try ${d.rep}`:''}, ${d.secs} seconds${d.v!==V?`. Earlier version, ${esc(d.v)}`:''}</p>${r?`<p lang="${d.lang}"><strong>${esc(r.headline)}</strong></p><ul class="fi" lang="${d.lang}">${r.findings.map(x=>`<li>${esc(x.text)} ${tag(x.confidence)}</li>`).join('')}</ul>${r.actions.length?`<ul class="fi" lang="${d.lang}">${r.actions.map(x=>`<li>${esc(x.text)}</li>`).join('')}</ul>`:''}${r.caveat?`<p class="soft" lang="${d.lang}">${esc(r.caveat)}</p>`:''}${f.map(x=>`<p class="note">${esc(x)}</p>`).join('')}
 <div class="row" role="group" aria-label="Your mark, question ${d.n} ${LN[d.lang]}">${Object.keys(MK).map(m=>`<button class="chip" type="button" data-mark="${m}" data-id="${esc(d.id)}" aria-pressed="${d.mark===m}">${MK[m]}</button>`).join('')}</div>`:'<p class="note">Claude gave no usable answer.</p>'}${d.why?`<p><strong>Claude\'s note:</strong> ${esc(d.why)}</p>`:''}</div>`};
const draw=()=>{const box=document.getElementById('tq');if(!box||!api)return;const{$,$$,esc}=api,open=new Set($$('#tq details[open]').map(e=>e.dataset.n)),j=jobs(),can=!!api.on(),all=Object.values(A).filter(d=>d.v===V&&d.r&&Q[d.n-1]);
 $('#ts').innerHTML=run?`<strong>Question ${run.i} of ${run.n}.</strong> ${run.now?esc(run.now.q[run.now.l==='en'?2:3]):''} You can keep this page open and do something else.`:note?esc(note):!can?'Connecting to Claude. If this stays, open the page on claude.ai while signed in.':j.length?`${j.length} answers to collect. The first one asks your permission.`:'Every question in this set has an answer. Tick the box to ask again.';
 $('#tgo').hidden=!!run;$('#tgo').textContent=`Start, ${j.length} answers`;$('#tgo').disabled=!can||!j.length;$('#tstop').hidden=!run;['tset','tlang','tagain'].forEach(i=>$('#'+i).disabled=!!run);
 $('#tcopy').hidden=!all.length;$('#tsum').textContent=all.length?`${all.length} answers saved${saveOk===true?' with this page, where Claude can read them':', in this browser only. Use Copy results to share them'}. ${all.filter(d=>flags(d,Q[d.n-1]).length).length} need a closer look.`:'';
 const old=Object.values(A).filter(d=>d.v!==V&&Q[d.n-1]),c=m=>old.filter(d=>d.mark===m).length;if(old.length)$('#tsum').textContent+=` Earlier version: ${old.length} asked, ${c('right')} right, ${c('partly')} partly right, ${c('wrong')} wrong, ${old.filter(d=>!d.r).length} without an answer.`;
 box.innerHTML=Q.filter(SETS[set][1]).map(q=>{const ds=['en','ta'].flatMap(l=>of(q[0],l)),ok=ds.filter(d=>d.r),fl=ok.filter(d=>flags(d,q).length).length;
  return`<details data-n="${q[0]}"${open.has(String(q[0]))?' open':''}><summary><span><strong>${q[0]}. ${esc(q[2])}</strong><br><span lang="ta">${esc(q[3])}</span></span><span class="soft">${ds.length?`${ok.length} answered${fl?`, ${fl} to look at`:''}`:'Not asked yet'}</span></summary>
  <div class="tb"><p><strong>A good answer:</strong> ${esc(q[4])}</p><p><strong>It should also say:</strong> ${esc(q[5])}</p><p class="soft">${ST[q[1]]}</p>${[...ds,...past(q[0],'en'),...past(q[0],'ta')].map(d=>answer(d,q)).join('')}<div class="row">${langs().map(l=>`<button class="btn line" type="button" data-one="${q[0]}-${l}"${!can||run?' disabled':''}>Ask in ${LN[l]}</button>`).join('')}</div></div></details>`}).join('');
 $$('#tq [data-one]').forEach(b=>b.addEventListener('click',()=>{const[n,l]=b.dataset.one.split('-');go([{q:Q[n-1],l}])}));
 $$('#tq [data-mark]').forEach(b=>b.addEventListener('click',()=>{const id=b.dataset.id,d=A[id];if(!d)return;d.mark=d.mark===b.dataset.mark?'':b.dataset.mark;$$(`#tq [data-id="${id}"]`).forEach(x=>x.setAttribute('aria-pressed',String(x.dataset.mark===d.mark)));save(d)}))};
window.TESTVIEW=a=>{api=a;const{main,$}=a;
 main.innerHTML=`<section class="band"><h1>Test the AI's answers</h1><p class="sub">Press Start. Claude answers the questions one after another, and each answer is saved as it arrives. This uses your own Claude account. You do not have to mark anything, but a quick look at the Tamil answers helps.</p>
 <div class="picks"><label for="tset">Questions<select id="tset">${Object.keys(SETS).map(k=>`<option value="${k}"${k===set?' selected':''}>${SETS[k][0]}</option>`).join('')}</select></label><label for="tlang">Language<select id="tlang">${[['both','English and Tamil'],['en','English'],['ta','Tamil']].map(k=>`<option value="${k[0]}"${k[0]===lang?' selected':''}>${k[1]}</option>`).join('')}</select></label></div>
 <label class="row" style="min-height:44px"><input type="checkbox" id="tagain"${again?' checked':''}> Ask again, even where an answer is saved</label>
 <div class="row"><button class="btn" id="tgo" type="button">Start</button><button class="btn" id="tstop" type="button" hidden>Stop</button><button class="btn line" id="tcopy" type="button" hidden>Copy results</button></div>
 <p id="ts" role="status" style="margin-top:12px;max-width:68ch"></p><p id="tsum" class="soft" style="margin-top:4px"></p><div id="tq"></div></section>`;
 $('#tset').addEventListener('change',e=>{set=e.target.value;note='';draw()});$('#tlang').addEventListener('change',e=>{lang=e.target.value;note='';draw()});$('#tagain').addEventListener('change',e=>{again=e.target.checked;note='';draw()});
 $('#tgo').addEventListener('click',()=>go(jobs()));$('#tstop').addEventListener('click',()=>{if(run){run.stop=true;api.stop()}});
 $('#tcopy').addEventListener('click',async e=>{const b=e.currentTarget;try{await navigator.clipboard.writeText(report());b.textContent='Copied'}catch{b.textContent='Could not copy'}setTimeout(()=>{b.textContent='Copy results'},2500)});
 draw();a.use.then(draw,draw)};
}
