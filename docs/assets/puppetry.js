(function(){
  'use strict';
  const root=document.getElementById('puppetry-demo');if(!root)return;
  const $=s=>root.querySelector(s),all=s=>Array.from(root.querySelectorAll(s));
  const data=JSON.parse(document.getElementById('puppetry-modules').textContent);
  const materialData=JSON.parse(document.getElementById('puppetry-materials').textContent);
  const materials=Object.fromEntries(materialData.map(m=>[m.id,m]));
  const modules=Object.fromEntries(data.map(m=>[m.id,m]));
  const defaults=f=>f==='Trap'?['Blade','Plating','Capture']:f==='Armoured'?['Blade','Shield','Smoke']:['Blade','Needles','Plating','Smoke'];
  let state={name:'Crow',frame:'Standard',material:'Wood',human:false,modules:defaults('Standard'),signatures:[]},face=0,saved=[];
  const facings=['south','east','north','east'],labels=['South','East','North','West'];
  const copy=x=>JSON.parse(JSON.stringify(x));
  const status=s=>{$('[data-pp-status]').textContent=s;};
  function show(id){all('[data-pppage]').forEach(p=>{p.hidden=p.dataset.pppage!==id;});all('[data-pptab]').forEach(b=>{const on=b.dataset.pptab===id;b.setAttribute('aria-selected',on);b.tabIndex=on?0:-1;});}
  function problem(s){
    if(!s.name.trim())return 'Give the puppet a name.';
    for(const socket of ['Weapon','Defence','Utility'])if(s.modules.filter(id=>modules[id].socket===socket).length>(socket==='Weapon'?(s.frame==='Trap'?1:2):1))return socket+' sockets are over capacity. Remove a mechanism first.';
    if(s.modules.includes('Capture')&&s.frame!=='Trap')return 'A capture chamber needs the Trap frame.';
    if(s.modules.includes('Shield')&&s.frame!=='Armoured')return 'The shield frill needs the Armoured frame.';
    return null;
  }
  function armour(s){const m=materials[s.material];const frame=s.human?40:s.frame==='Light'?20:s.frame==='Armoured'?60:s.frame==='Trap'?40:30;return Math.max(1,Math.round(frame*m.durability*(1+m.sharp+m.blunt))+(s.modules.includes('Plating')?20:0));}
  function render(){
    const body=state.human?'Human':state.frame==='Trap'?'BlackAnt':state.frame==='Armoured'?'Salamander':'Crow';
    const im=$('[data-pp-image]');im.src='../assets/puppetry/'+body+'_'+facings[face]+'.png';im.alt=labels[face]+'-facing '+body+' chassis';im.style.transform=face===3?'scaleX(-1)':'';
    const mat=materials[state.material];
    im.style.filter=state.material==='Steel'?'saturate(.35) brightness(.8)':state.material==='Plasteel'?'saturate(.6) hue-rotate(15deg)':'';
    $('[data-ppface]').textContent='Facing: '+labels[face];$('[data-pp-headnote]').hidden=!state.human;
    $('[data-pp-name]').textContent=state.name;$('[data-pp-body]').textContent=state.frame+' / '+mat.label+' · '+armour(state)+' AP';
    const load=(state.human?3:state.frame==='Light'?1:state.frame==='Standard'?2:3)+state.modules.reduce((n,id)=>n+modules[id].load,0);
    $('[data-pp-load]').textContent=load+' / 10 capacity';
    $('[data-pp-slots]').textContent=['Weapon','Defence','Utility'].map(k=>state.modules.filter(id=>modules[id].socket===k).length+' / '+(k==='Weapon'?(state.frame==='Trap'?1:2):1)+' '+k.toLowerCase()).join(' · ');
    $('[data-pp-count]').textContent=state.signatures.length+(state.human?' / 4':'');
    $('[data-pp-cost]').textContent=state.human?mat.humanCost:mat.buildCost;
    $('#pp-material').value=state.material;
    $('[data-pp-materialstats]').textContent='Armour points: '+armour(state)+' AP · absorbs '+(armour(state)*2.7).toFixed(1)+' damage before wounds. Mechanism durability '+Math.round(mat.durability*100)+'% · packed mass ×'+mat.massFactor+'. Workshop service restores AP; folding and rest do not.';
    $('#pp-name').value=state.name;$('[data-pp-signatures]').hidden=!state.human;
    all('[data-frame]').forEach(b=>b.setAttribute('aria-pressed',state.frame===b.dataset.frame));all('[data-material]').forEach(b=>b.setAttribute('aria-pressed',state.material===b.dataset.material));
    all('[data-module]').forEach(b=>{const on=state.modules.includes(b.dataset.module);b.textContent=on?'Remove':'Fit';b.setAttribute('aria-pressed',on);});
    all('[data-signature]').forEach(b=>b.setAttribute('aria-pressed',state.signatures.includes(b.dataset.signature)));
    $('[data-ppqueue]').textContent=state.human?'Queue human preservation bill':'Queue construction bill';
    const box=$('[data-pp-saved]');box.replaceChildren();if(!saved.length){const p=document.createElement('p');p.textContent='No plans saved in this demonstration yet.';box.append(p);}saved.forEach((s,i)=>{const b=document.createElement('button');b.type='button';b.className='mbtn';b.dataset.load=String(i);b.textContent=s.name+' · '+s.frame;box.append(b);});
  }
  const moduleBox=$('[data-pp-modules]');data.forEach(m=>{const row=document.createElement('div');row.className='pp-module';const name=document.createElement('strong');name.textContent=m.label+' ['+m.socket+']'+(m.load?' · +1 load':'');const b=document.createElement('button');b.type='button';b.className='mbtn';b.dataset.module=m.id;b.setAttribute('aria-label','Fit or remove '+m.label);const p=document.createElement('p');p.textContent=m.description;row.append(name,b,p);moduleBox.append(row);});
  $('#pp-material').addEventListener('change',e=>{state.material=e.target.value;render();status('Material selected; review costs and frame properties.');});
  root.addEventListener('click',e=>{
    const b=e.target.closest('button');if(!b||!root.contains(b))return;
    if(b.dataset.pptab){show(b.dataset.pptab);return;}
    if(b.dataset.preset||b.dataset.frame){const f=b.dataset.preset||b.dataset.frame;state.frame=f;state.human=false;state.signatures=[];state.modules=defaults(f);if(b.dataset.preset){state.name={Standard:'Crow',Trap:'Black Ant',Armoured:'Salamander',Light:'Light scout'}[f];show('frame');}status('Frame selected. Choose materials or open Mechanisms.');}
    else if(b.dataset.material){state.material=b.dataset.material;status('Material selected; review the construction package.');}
    else if(b.dataset.module){const id=b.dataset.module;if(state.modules.includes(id))state.modules=state.modules.filter(x=>x!==id);else{const draft=copy(state);draft.modules.push(id);const why=problem(draft);if(why){status(why);return;}state=draft;}status('Mechanism loadout changed. No game item was modified.');}
    else if(b.hasAttribute('data-ppface'))face=(face+1)%4;
    else if(b.hasAttribute('data-donor')){state={name:'Renji puppet',frame:'Human',human:true,material:state.material,modules:defaults('Standard'),signatures:[]};status('Example donor chosen. Select up to four supported signatures for this Master Preservation example.');}
    else if(b.dataset.signature){const s=b.dataset.signature;state.signatures=state.signatures.includes(s)?state.signatures.filter(x=>x!==s):state.signatures.concat(s).slice(0,4);status('Example signature selection updated. The real game checks the donor and training again at completion.');}
    else if(b.hasAttribute('data-ppsave')){const why=problem(state);if(why){status(why);return;}saved=saved.filter(x=>x.name!==state.name);saved.push(copy(state));status('Example blueprint saved for this page session. No finished puppet was created.');}
    else if(b.hasAttribute('data-load')){state=copy(saved[Number(b.dataset.load)]);show('frame');status('Example saved blueprint loaded.');}
    else if(b.hasAttribute('data-ppqueue')){status(problem(state)||'Mockup only: in game this queues one real '+(state.human?'preservation':'construction')+' bill. No browser action spends materials or creates a puppet.');}
    else if(b.dataset.service)status('Mockup only: select the corresponding existing packed puppet or core in game, then work its '+b.dataset.service.toLowerCase()+' bill.');
    render();
  });
  $('#pp-name').addEventListener('input',e=>{state.name=e.target.value;$('[data-pp-name]').textContent=state.name;});
  root.querySelector('[role="tablist"]').addEventListener('keydown',e=>{const tabs=all('[data-pptab]');let n=tabs.indexOf(document.activeElement);if(n<0)return;if(e.key==='ArrowRight')n=(n+1)%tabs.length;else if(e.key==='ArrowLeft')n=(n+tabs.length-1)%tabs.length;else if(e.key==='Home')n=0;else if(e.key==='End')n=tabs.length-1;else return;e.preventDefault();show(tabs[n].dataset.pptab);tabs[n].focus();});
  const roster=document.getElementById('puppetry-roster');if(roster)roster.addEventListener('click',e=>{const b=e.target.closest('[data-order]');if(!b)return;roster.querySelector('[data-roster-status]').textContent='Example Crow order: '+b.dataset.order+'. In game, Recall returns before sealing; Seal folds immediately. No game command was sent.';});
  render();show('blueprints');
})();
