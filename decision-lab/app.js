const $ = id => document.getElementById(id);
const fmt = n => n.toLocaleString('en-IN', {maximumFractionDigits: 2});
const colors = ['#bcfa77', '#76cbff', '#ffbc86'];
const base = 'https://github.com/rajsing13555/project/tree/main/decision-lab/projects/';
const svg = (width, height, text, label, cls='') =>
  `<svg class="${cls}" viewBox="0 0 ${width} ${height}" role="img" aria-label="${label}">${text}</svg>`;

function drawNetwork() {
  const c = CASES[0], i = +$('loss').value, plan = c.plans[i];
  const [cost, greedy, shortage] = c.values[i];
  const volumes = plan.map(row => row.reduce((a, b) => a+b));
  const targets = [260,195,175,190,165];
  let paths = '', nodes = '';
  const motion = !matchMedia('(prefers-reduced-motion: reduce)').matches;
  for (let h=0; h<3; h++) {
    const y = 44 + 70*h, color = colors[h];
    plan[h].forEach((amount,j) => {
      if (!amount) return;
      const d = `M105 ${y} C230 ${y} 254 ${30+42*j} 397 ${30+42*j}`;
      paths += `<path d="${d}" fill="none" stroke="${color}" stroke-width="${2+amount/23}" opacity=".28"><title>Hub ${'ABC'[h]} to market ${j+1} · ${amount} units</title></path>
        <path d="${d}" stroke="${color}" stroke-width="1.6" fill="none" opacity=".85"/>`;
      if (motion) paths += `<circle r="3" fill="${color}"><animateMotion dur="${3+j*.28}s" begin="-${h+j/2}s" repeatCount="indefinite" path="${d}"/></circle>`;
    });
    nodes += `<g transform="translate(96 ${y})"><text x="-91" y="-1" fill="${color}" font-size="15" font-weight="600">Hub ${'ABC'[h]}</text>
      <text x="-91" y="18" font-size="16" fill="#ecf5fa">${volumes[h]}</text>
      <path d="M0 -15 15 -7 0 1 -15 -7Z" fill="${color}"/><path d="M-15 -7 0 1V17L-15 9Z" fill="${color}" opacity=".75"/>
      <path d="M15 -7 0 1V17L15 9Z" fill="${color}" opacity=".42"/></g>`;
  }
  targets.forEach((n,j)=>{
    const y = 30 + 42*j;
    nodes += `<g transform="translate(400 ${y})"><circle r="7" fill="#132428" stroke="${plan[3][j]?'#ff9089':'#b9ced2'}" stroke-width="2"/>
      <text x="21" y="5" fill="#e4edef" font-size="16">${n-plan[3][j]}/${n}</text></g>`;
  });
  $('network').innerHTML = svg(500,225,paths+nodes,'Units dispatched from three hubs and orders filled in five markets. '+c.notes[i]);
  $('percent').textContent = c.levels[i]+'%';
  $('loss').setAttribute('aria-valuetext',$('percent').textContent);
  $('totals').innerHTML = [['Plan cost','₹'+fmt(cost)],['Savings vs. greedy','₹'+fmt(greedy-cost)],['Units filled', (985-shortage)+'/985']]
    .map(([k,v])=>`<div class="stat">${k}<span class="number">${v}</span></div>`).join('');
}
$('loss').oninput = drawNetwork;
drawNetwork();

function chart(c, metric, selected, compact=false) {
  const values = c.values.map(row=>row[metric]);
  const lo = Math.min(...values), hi = Math.max(...values), last = values.length-1;
  const w = compact ? 168 : ($('panel').clientWidth<500 ? 340 : 610);
  const h = compact ? 56 : 201, left = compact ? 3 : 78, right = w-(compact ? 5 : 29);
  const top = compact ? 6 : 18, bottom = h-(compact ? 6 : 36);
  const x = i=>left+(right-left)*(c.levels[i]-c.levels[0])/(c.levels[last]-c.levels[0]);
  const y = v=>top+(bottom-top)*(hi===lo ? .5 : (hi-v)/(hi-lo));
  const color = colors[metric], coords = values.map((v,i)=>x(i)+','+y(v)).join(' ');
  let html = '';
  if (!compact) {
    for (const v of (lo===hi?[hi]:[hi,(hi+lo)/2,lo])) {
      html += `<path d="M${left} ${y(v)} H${right}" stroke="#34494e"/><text x="${left-8}" y="${y(v)+4}" text-anchor="end" fill="#c4d1d6" font-size="13">${fmt(v)}</text>`;
    }
    for (const i of [0,Math.floor(last/2),last]) html+=`<text x="${x(i)}" y="${h-9}" text-anchor="middle" font-size="13" fill="#c4d1d6">${fmt(c.levels[i])}</text>`;
    html += `<path d="M${x(selected)} ${top} V${bottom}" stroke="#d8e9eb" stroke-dasharray="4 4"/>`;
  }
  html+=`<polygon points="${left},${bottom} ${coords} ${right},${bottom}" fill="${color}" opacity=".07"/>
    <polyline points="${coords}" fill="none" stroke="${color}" stroke-width="${compact?2:2.5}" stroke-linejoin="round"/>`;
  values.forEach((v,i)=>{
    if(!compact || i===last) html+=`<circle cx="${x(i)}" cy="${y(v)}" r="${!compact && i===selected?6:3}" fill="${color}" stroke="#142023"><title>${fmt(c.levels[i])}${c.unit} · ${fmt(v)}</title></circle>`;
  });
  return svg(w,h,html,c.metrics[metric]+' vs '+c.axis,compact?'spark':'');
}

let featured = false;
const role = $('role');
for(const field of [...new Set(CASES.map(c=>c.role))].sort()) role.add(new Option(field,field));
function list() {
  $('all').setAttribute('aria-pressed',String(!featured && !role.value));
  $('top').setAttribute('aria-pressed',String(featured));
  const filtered = CASES.filter(c=>(!role.value || role.value===c.role) && (!featured || c.featured));
  $('projects').innerHTML = filtered.map(c=>`<button class="row" data-id="${c.slug}">
    <span class="category">${c.role}${c.featured?'<span class="tag">Featured</span>':''}</span>
    <span><b>${c.title}</b><span class="sub">${c.question}</span></span>
    ${chart(c,0,0,true)}<span class="plus" aria-hidden="true">+</span></button>`).join('');
}
$('top').onclick=()=>{featured=true;role.value='';list()};
$('all').onclick=()=>{featured=false;role.value='';list()};
role.onchange=()=>{featured=false;list()};
list();

let current, metric=0, csvURL;
const dialog = $('panel'), slider = $('scenario');
function update() {
  const i = +slider.value, c = current;
  $('level').textContent=fmt(c.levels[i])+c.unit;
  slider.setAttribute('aria-valuetext',$('level').textContent);
  $('note').textContent=c.notes?.[i] || '';
  $('readouts').querySelectorAll('button').forEach((button,j)=>{
    button.setAttribute('aria-pressed',String(j===metric));
    button.querySelector('span').textContent=fmt(c.values[i][j]);
  });
  $('plot').innerHTML=chart(c,metric,i);
}
function openCase(c, index=c.default) {
  current=c;
  metric=0;
  $('field').textContent=c.role;
  $('title').textContent=c.title;
  $('question').textContent=c.question;
  $('axis').textContent=c.axis;
  slider.max=c.levels.length-1;
  slider.value=index;
  $('readouts').innerHTML=c.metrics.map(name=>`<button class="metric">${name}<span class="number"></span></button>`).join('');
  $('readouts').querySelectorAll('button').forEach((b,j)=>b.onclick=()=>{metric=j;update()});
  $('content').innerHTML=[['Study finding',c.finding],[c.method,c.how],['Decision rule',c.use],['Limitations',c.limit]]
    .map(([title,text])=>`<h3>${title}</h3><p>${text}</p>`).join('');
  $('source').href=base+c.slug;
  if(csvURL) URL.revokeObjectURL(csvURL);
  const rows=[[c.axis+' ('+c.unit.trim()+')',...c.metrics],...c.values.map((values,k)=>[c.levels[k],...values])];
  if(c.notes) rows.forEach((row,k)=>row.push(k?c.notes[k-1]:'Plan'));
  const csv=rows.map(row=>row.map(v=>'"'+String(v).replaceAll('"','""')+'"').join(',')).join('\r\n');
  csvURL=URL.createObjectURL(new Blob(['\ufeff'+csv],{type:'text/csv;charset=utf-8'}));
  $('download').href=csvURL;
  $('download').download=c.slug+'.csv';
  dialog.showModal();
  dialog.scrollTop=0;
  update();
}
slider.oninput=update;
$('close').onclick=()=>dialog.close();
$('openDispatch').onclick=()=>openCase(CASES[0],+$('loss').value);
$('projects').onclick=e=>{
  const row=e.target.closest('button');
  if(row) openCase(CASES.find(c=>c.slug===row.dataset.id));
};
window.addEventListener('resize',()=>{if(dialog.open)update()});
