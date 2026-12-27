"""Browser controls change only the editable brief, never the saved project."""
STYLE = """
aside #controls .roll {width:32px;height:35px;margin:0;padding:0;border:1px solid #adab92;
background:#fffdf7;color:#204f46;font:23px/1 system-ui;flex:none}
aside #controls .roll:hover{background:#204f46;color:white}
#controls .row{display:flex;align-items:center;gap:6px}
#controls .row select,#controls .row input:not([type=checkbox]){min-width:0;flex:1}
.threads .thread-option{display:flex;align-items:center;gap:4px}
.threads .thread-option label{flex:1;line-height:1.25}
aside #controls .thread-option .roll{width:25px;height:30px;font-size:19px}
#controls .hint{display:block;line-height:1.4;font-size:13px;color:#48655d}
#controls .all{margin:0 0 6px}
#controls .roll:focus-visible{outline:3px solid #bd9759}
"""
SCRIPT = r"""
(() => {
  const form = document.querySelector('#controls');
  const status = form.querySelector('[role=status]');
  const fields = [...form.querySelectorAll('select,input:not([type=hidden])')];
  const pick = a => a[Math.floor(Math.random()*a.length)];
  const names = {
    title: [['Amber','Silver','Hollow','Glass','Cinder','Twilight','Velvet','Storm','Moon','Winter'],
            ['Reach','Fen','Sea','Crown','Vale','Coast','March','Isles','Spires','Haven']],
    people: [['reed','tide','lantern','salt','ash','river','star','iron','cloud','moss'],
             ['keepers','singers','weavers','watchers','pilots','gatherers','runners','carvers']]
  };
  function randomize(field) {
    const name = field.name;
    if (field.type === 'checkbox') {
      field.checked = Math.random()<0.5;
      return field.checked ? 'selected' : 'off';
    }
    if (field.tagName === 'SELECT') {
      const pool = [...field.options].filter(o=>o.value && !o.selected && !o.disabled);
      field.value = pick(pool).value;
      return field.selectedOptions[0].text;
    }
    if (name === 'seed') {
      field.value = Math.random().toString(36).slice(2,11);
    } else {
      const [a,b] = names[name];
      const choice = pick(a.flatMap(x=>b.map(y=>'The '+x+' '+y)).filter(v=>v!==field.value));
      field.value = choice;
    }
    return field.value;
  }
  for (const field of fields) {
    const label = field.closest('label');
    const text = [...label.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join('').trim();
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'roll';
    button.textContent = '⚄';
    button.title = 'Randomize '+text;
    button.setAttribute('aria-label',button.title);
    const wrap = document.createElement('span');
    if (field.type === 'checkbox') {
      wrap.className = 'row thread-option';
      label.before(wrap);
      wrap.append(label,button);
    } else {
      wrap.className = 'row';
      field.before(wrap);
      wrap.append(field,button);
    }
    button.addEventListener('click',()=>{
      status.textContent = text+' · '+randomize(field)+'. Generate preview to apply.';
    });
  }
  const all = form.querySelector('.all');
  all.hidden = false;
  all.addEventListener('click',()=>{
    const threads = fields.filter(f=>f.name.startsWith('thread_'));
    for (const field of fields) {
      if (field.name.startsWith('pick_') || threads.includes(field)) continue;
      if (field.name==='fall' && form.elements.era.value!=='after') continue;
      if (field.name==='price' && form.elements.fantasy.value==='grounded') continue;
      randomize(field);
    }
    for (const f of threads) f.checked=false;
    for (let n=pick([1,2,3]); n>0; n--) pick(threads.filter(f=>!f.checked)).checked=true;
    status.textContent = 'Randomized. Pins and premise kept. Generate preview to apply.';
  });
})();
"""
