const App=(function(){
const $=s=>document.querySelector(s);
const INLINE=window.__INLINE__||null;
let M=null, curId=null, curBook=1, curFm={}, curSecs={}, curStatus={};

async function loadManifest(){ if(INLINE) return INLINE.manifest; return (await fetch('data/manifest.json')).json(); }
async function loadMd(id){ if(INLINE) return INLINE.files[id]||''; const r=await fetch('content/'+pathFor(id)); return r.ok?await r.text():''; }
async function loadSvg(file){ if(INLINE) return INLINE.figures[file]||''; const r=await fetch('figures/'+file); return r.ok?await r.text():''; }
function bk(roman){ return M.books.find(b=>b.roman===roman); }
function pathFor(id){ if(id==='foundations') return 'foundations.md'; const b=bk(id.split('-')[0]); return 'book-'+String(b.n).padStart(2,'0')+'/'+id+'.md'; }
function statusOf(id){ return curStatus[id] || (M.props[id]&&M.props[id].status) || 'todo'; }

/* markdown + KaTeX */
function protectMath(md){ const store=[]; let s=md
  .replace(/\$\$([\s\S]+?)\$\$/g,m=>{store.push(m);return '\uE000'+(store.length-1)+'\uE001';})
  .replace(/\$([^\$\n]+?)\$/g,m=>{store.push(m);return '\uE000'+(store.length-1)+'\uE001';});
  return {s,store}; }
function render(md,el){
  if(!md||/^_?\(?\s*(empty|to be worked|todo)/i.test(md.trim())){ el.innerHTML='<span class="blank">— not yet written —</span>'; return; }
  const {s,store}=protectMath(md);
  let html=(window.marked?marked.parse(s):s);
  html=html.replace(/\uE000(\d+)\uE001/g,(_,i)=>store[+i]);
  el.innerHTML=html;
  if(window.renderMathInElement) renderMathInElement(el,{delimiters:[{left:'$$',right:'$$',display:true},{left:'$',right:'$',display:false}],throwOnError:false});
}
function parseMd(txt){
  const fm={}; let body=txt;
  const m=txt.match(/^---\n([\s\S]*?)\n---\n?([\s\S]*)$/);
  if(m){ m[1].split('\n').forEach(l=>{const i=l.indexOf(':'); if(i>0) fm[l.slice(0,i).trim()]=l.slice(i+1).trim();}); body=m[2]; }
  const secs={};
  ('\n'+body).split(/\n## /).forEach((c,i)=>{ if(i===0) return; const nl=c.indexOf('\n');
    const name=(nl<0?c:c.slice(0,nl)).trim().toLowerCase(); secs[name]=(nl<0?'':c.slice(nl+1)).trim(); });
  return {fm,secs,body};
}

/* nav */
function buildBookPick(){ $('#bookpick').innerHTML=M.books.map(b=>'<option value="'+b.n+'">Book '+b.roman+' — '+b.title+'</option>').join(''); }
function pickBook(n){ curBook=+n; const b=M.books[curBook-1]; $('#navhead').textContent='Book '+b.roman; buildList(); }
function buildList(){
  const b=M.books[curBook-1]; const ids=(M.order&&M.order[b.roman])||[]; let h='';
  if(!ids.length){ h='<li class="empty" style="opacity:.5">— no propositions entered —</li>'; }
  ids.forEach(id=>{ const p=M.props[id]; const st=statusOf(id); const num=id.split('-')[1];
    h+='<li class="'+(id===curId?'active':'')+'" onclick="App.open(\''+id+'\')">'+
       '<span class="dot st-'+st+'"></span><span class="pid">'+b.roman+'.'+num+'</span>'+
       '<span>'+(p?p.title:'—')+'</span></li>'; });
  $('#plist').innerHTML=h;
}

/* views */
function open(id){
  curId=id; setView('prop'); $('#foundlink').classList.toggle('active', id==='foundations');
  if(id!=='foundations'){ const b=id.split('-')[0]; curBook=bk(b).n; $('#bookpick').value=curBook; $('#navhead').textContent='Book '+b; }
  buildList(); renderProp();
}
async function renderProp(){
  const c=$('#content'); const txt=await loadMd(curId); const {fm,secs,body}=parseMd(txt);
  curFm=fm; curSecs=secs;
  if(curId==='foundations'){
    c.innerHTML='<div class="kicker">Book I · front matter</div><div class="prose" id="fdoc"></div>';
    render(body.replace(/\n## Notes[\s\S]*$/,''),$('#fdoc'));
    $('#statusSel').value='todo'; $('#noteEdit').value=secs['notes']&&!/empty/i.test(secs['notes'])?secs['notes']:'';
    $('#pathhint').textContent='content/foundations.md'; noteTab('edit'); return;
  }
  const p=M.props[curId]||{}; const [rm,num]=curId.split('-');
  const deps=(p.deps||[]).map(d=>'<span class="chip dep" onclick="App.open(\''+d+'\')">'+d.replace('-','.')+'</span>').join('');
  c.innerHTML='<div class="kicker">'+rm+'.'+num+' · '+(p.type||'')+'</div>'+
    '<h1 class="title">'+(p.title||'')+'</h1>'+
    '<div class="meta"><span class="chip">'+(p.type||'')+'</span>'+(deps?('depends on '+deps):'<span class="chip">axioms only</span>')+'</div>'+
    '<div class="sec"><h2>Statement</h2><div class="prose" id="stmt"></div></div>'+
    '<div class="sec"><h2>Proof</h2><div class="prose" id="prf"></div></div>'+
    (p.figure?'<div class="sec"><h2>Figure</h2><div class="figwrap" id="figbox"></div></div>':'');
  render(secs['statement']||'',$('#stmt'));
  render(secs['proof']||'',$('#prf'));
  if(p.figure){ const svg=await loadSvg(p.figure); $('#figbox').innerHTML=svg+'<div class="figcap">'+(p.figcap||'')+'</div>'; }
  $('#statusSel').value=statusOf(curId);
  $('#noteEdit').value=secs['notes']&&!/empty/i.test(secs['notes'])?secs['notes']:'';
  $('#pathhint').textContent='content/'+pathFor(curId);
  noteTab('edit');
}

/* notes */
function onNote(){ curSecs['notes']=$('#noteEdit').value; }
function noteTab(which){ const e=$('#noteEdit'),pv=$('#notePrev');
  if(which==='prev'){ e.classList.add('hide'); pv.classList.add('show'); render(e.value,pv); $('#tPrev').classList.add('on'); $('#tEdit').classList.remove('on'); }
  else{ e.classList.remove('hide'); pv.classList.remove('show'); $('#tEdit').classList.add('on'); $('#tPrev').classList.remove('on'); } }
function setStatus(v){ curStatus[curId]=v; if(M.props[curId]) M.props[curId].status=v; buildList(); if($('#map').classList.contains('show')) buildMap(); }
function toast(t){ const e=$('#toast'); e.textContent=t; e.classList.add('on'); setTimeout(()=>e.classList.remove('on'),1300); }
function copyMd(){
  if(curId==='foundations'){ toast('open a proposition'); return; }
  const p=M.props[curId]||{}; const fm=['---','id: '+curId,'title: '+(p.title||''),'type: '+(p.type||''),
    'status: '+statusOf(curId),'deps: ['+((p.deps||[]).join(', '))+']'];
  if(p.figure) fm.push('figure: '+p.figure); fm.push('---','');
  const body=['## Statement','',curSecs['statement']||'','','## Proof','',curSecs['proof']||'_To be worked out together._','',
    '## Notes','',$('#noteEdit').value||'_(empty)_',''];
  navigator.clipboard.writeText(fm.concat(body).join('\n')).then(()=>toast('copied '+curId+'.md'),()=>toast('copy failed'));
}
function copyFig(){ const p=M.props[curId]; if(!p||!p.figure){ toast('no figure'); return; }
  loadSvg(p.figure).then(svg=>navigator.clipboard.writeText(svg).then(()=>toast('copied '+p.figure),()=>toast('copy failed'))); }

/* map */
function setView(v){ const prop=v==='prop'; $('#vProp').classList.toggle('on',prop); $('#vMap').classList.toggle('on',!prop);
  document.querySelector('main').style.display=prop?'grid':'none'; $('#map').classList.toggle('show',!prop); if(!prop) buildMap(); }
function buildMap(){
  let h='<div class="legend"><span><i style="background:var(--faint);opacity:.4"></i>todo</span>'+
    '<span><i style="background:var(--orange)"></i>in progress</span><span><i style="background:var(--cyan)"></i>review</span>'+
    '<span><i style="background:var(--green)"></i>done</span><span style="margin-left:auto;color:var(--faint)">465 propositions</span></div>';
  M.books.forEach(b=>{ let cells=''; for(let i=1;i<=b.count;i++){ const id=b.roman+'-'+i; const p=M.props[id]; const has=!!p; const st=statusOf(id);
      cells+='<div class="cell '+st+' '+(has?'has':'')+'" title="'+b.roman+'.'+i+(has?' — '+p.title:'')+'" '+(has?'onclick="App.open(\''+id+'\')"':'')+'></div>'; }
    h+='<div class="maprow"><span class="bk">'+b.roman+'</span><span class="bt">'+b.title+'</span><div class="cells">'+cells+'</div></div>'; });
  $('#map').innerHTML=h;
}

async function boot(){ M=await loadManifest(); buildBookPick(); $('#bookpick').value=1; buildList();
  open(M.props['I-32']?'I-32':'foundations'); }
if(window.marked) boot(); else window.addEventListener('load',boot);
return {open,pickBook,setView,setStatus,noteTab,onNote,copyMd,copyFig};
})();
