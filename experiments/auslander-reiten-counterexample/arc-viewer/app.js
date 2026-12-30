"use strict";
const DATA = JSON.parse(document.getElementById("arc-data").textContent);
const $ = id => document.getElementById(id);
const esc = x => String(x).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const A = new Map(DATA.arrows.map(a => [a.name,a]));
const V = new Map(DATA.vertices.map(v => [v.id,v]));
const R = new Map(DATA.relations.map(r => [r.id,r]));
let COLORS = {}, PALETTE = {};
const THEME_KEY = "arc-counterexample-viewer-theme";
const themeMedia = matchMedia("(prefers-color-scheme: dark)");
const INITIAL = {L0:[140,160],L1:[140,470],L2:[315,320],L3:[430,530],U0:[860,160],U1:[860,470],U2:[685,320],U3:[570,530]};
const state = {mode:"module",tab:"arrows",layer:"all",query:"",nonzero:true,selected:{type:"arrow",id:"b15"},basis:1,
  positions:structuredClone(INITIAL),camera:{x:0,y:0,z:1},theme:"system",resolvedTheme:"dark"};
const pairs = new Map();
for(const a of DATA.arrows){const key=[a.source,a.target].sort().join("|");if(!pairs.has(key))pairs.set(key,[]);pairs.get(key).push(a.name);}
const layerOf = a => a.name[0]==="b" ? "B" : a.source[0];

// Exact scalar arithmetic is only for illustrating the supplied matrices.
// This is not an algebra, module-category, resolution, or Ext engine.
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b];}return a;}
function fraction(n,d=1n){if(!d)throw Error("Zero denominator");if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return [n/g,d/g];}
function rat(s){const p=String(s).split("/");return fraction(BigInt(p[0]),p.length===2?BigInt(p[1]):1n);}
function plus(a,b){return fraction(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);}
function times(a,b){return fraction(a[0]*b[0],a[1]*b[1]);}
function ratText(a){return a[1]===1n?String(a[0]):`${a[0]}/${a[1]}`;}
function accumulate(v,i,x){const y=plus(v.get(i)||[0n,1n],x);if(y[0])v.set(i,y);else v.delete(i);}
function applyArrow(name,vector){const out=new Map();for(const [row,col,c] of A.get(name).entries){if(vector.has(col))accumulate(out,row,times(rat(c),vector.get(col)));}return out;}
function termImage(term,col){let vector=new Map([[col,[1n,1n]]]);for(const name of [...term.word].reverse())vector=applyArrow(name,vector);const out=new Map();for(const [i,c] of vector)accumulate(out,i,times(rat(term.coefficient),c));return out;}
function relationImage(r,col){const out=new Map();for(const term of r.terms)for(const [i,c] of termImage(term,col))accumulate(out,i,c);return out;}
function vectorText(vector,vertex){if(!vector.size)return "0";return [...vector].sort((a,b)=>a[0]-b[0]).map(([i,c],j)=>{const negative=c[0]<0n;const abs=[negative?-c[0]:c[0],c[1]];const coeff=ratText(abs)==="1"?"":ratText(abs)+"·";return `${negative?(j?" − ":"−"):(j?" + ":"")}${coeff}e(${vertex},${i})`;}).join("");}
function wordText(t){const c=String(t.coefficient);return (c==="1"?"":c==="-1"?"−":c+"·")+t.word.join("·");}
function relationHTML(r){return r.terms.map((t,i)=>{const c=BigInt(t.coefficient),n=c<0n?-c:c;const sign=c<0n?(i?" − ":"−"):(i?" + ":"");return `<span class="term">${sign}${n===1n?"":n+"·"}${t.word.map(a=>`<button data-arrow="${a}" title="Inspect ${a}">${a}</button>`).join("·")}</span>`;}).join("")+" = 0";}
function showAbout(){$("about").showModal();}
function layerMatch(layer){return state.layer==="all"||state.layer===layer;}
function visibleArrows(){return DATA.arrows.filter(a=>layerMatch(layerOf(a))&&(state.mode!=="module"||!state.nonzero||a.entries.length));}
function selectedArrowSet(){if(state.selected.type==="arrow")return new Set([state.selected.id]);if(state.selected.type==="relation")return new Set(R.get(state.selected.id).terms.flatMap(t=>t.word));const id=state.selected.id;return new Set(DATA.arrows.filter(a=>a.source===id||a.target===id).map(a=>a.name));}
function syncControls(){
  $("mode-module").setAttribute("aria-pressed",state.mode==="module");$("mode-algebra").setAttribute("aria-pressed",state.mode==="algebra");
  $("only-nonzero").checked=state.nonzero;$("only-nonzero").disabled=state.mode!=="module";
  $("layer").value=state.layer;$("search").value=state.query;
  document.querySelectorAll("[data-tab]").forEach(b=>b.setAttribute("aria-pressed",b.dataset.tab===state.tab));
  $("diagram-title").textContent=state.mode==="module"?"The witness Z":"The bound quiver of Λ";
  $("orientation-note").textContent=state.mode==="module"?"Arrows show left-module actions: opposite to the algebra quiver. Numbers at vertices are dimensions of Z.":"Original quiver orientation. Paths multiply in traversal order. Each diagonal layer is the 190-dimensional core R.";
}
function selectArrow(name){const a=A.get(name);state.selected={type:"arrow",id:name};state.basis=1;state.tab="arrows";state.query="";if(!layerMatch(layerOf(a)))state.layer="all";if(!a.entries.length)state.nonzero=false;render();}
function selectRelation(id){const r=R.get(id);state.selected={type:"relation",id};state.basis=1;state.tab="relations";state.query="";state.layer="all";if(r.terms.some(t=>t.word.some(n=>!A.get(n).entries.length)))state.nonzero=false;render();}
function selectVertex(id){state.selected={type:"vertex",id};state.tab="vertices";state.query="";state.layer="all";render();}
function setMode(mode){state.mode=mode;render();}
function setTheme(choice,persist=false){
  state.theme=["light","dark","system"].includes(choice)?choice:"system";
  state.resolvedTheme=state.theme==="system"?(themeMedia.matches?"dark":"light"):state.theme;
  document.documentElement.dataset.theme=state.resolvedTheme;
  $("theme-select").value=state.theme;
  const styles=getComputedStyle(document.documentElement),css=name=>styles.getPropertyValue(name).trim();
  COLORS={L:css("--lower"),U:css("--upper"),B:css("--bridge")};
  PALETTE={selected:css("--graph-selected"),node:css("--graph-node"),text:css("--graph-text"),muted:css("--graph-muted"),canvas:css("--canvas-base"),matrixZero:css("--matrix-zero"),matrixHighlight:css("--matrix-highlight")};
  if(persist){try{localStorage.setItem(THEME_KEY,state.theme);}catch{/* Local files or privacy settings can disable storage. */}}
  render();
}
function renderCatalog(){
  const query=state.query.trim().toLowerCase();let items=[],total=0;
  if(state.tab==="arrows"){
    total=43;items=DATA.arrows.filter(a=>layerMatch(layerOf(a))&&`${a.name} ${a.source} ${a.target}`.toLowerCase().includes(query)).map(a=>({id:a.name,type:"arrow",layer:layerOf(a),title:a.name,meta:`${a.source} → ${a.target}`,badge:a.entries.length?`${a.entries.length} nz`:"zero"}));
  }else if(state.tab==="relations"){
    total=106;items=DATA.relations.filter(r=>layerMatch(r.layer)&&(`${r.id} ${r.source} ${r.target} `+r.terms.map(wordText).join(" ")).toLowerCase().includes(query)).map(r=>({id:r.id,type:"relation",layer:r.layer,title:r.id,meta:r.terms.map(wordText).join(" + "),badge:`${r.terms.length} ${r.terms.length===1?"term":"terms"}`}));
  }else{
    total=8;items=DATA.vertices.filter(v=>layerMatch(v.id[0])&&v.id.toLowerCase().includes(query)).map(v=>({id:v.id,type:"vertex",layer:v.id[0],title:v.id,meta:`dim Z_${v.id} = ${v.dimension}`,badge:v.dimension?String(v.dimension):"zero"}));
  }
  $("catalog-count").textContent=`${items.length} of ${total} ${state.tab} · catalog includes zero actions`;
  $("catalog-list").innerHTML=items.length?items.map(o=>`<button class="catalog-item ${state.selected.type===o.type&&state.selected.id===o.id?"active":""}" data-object="${o.type}" data-id="${o.id}" aria-label="Inspect ${o.type} ${o.id}"><i class="dot" style="background:${COLORS[o.layer]}"></i><span class="item-main"><span class="item-name">${esc(o.title)}</span><span class="item-meta">${esc(o.meta)}</span></span><span class="badge">${esc(o.badge)}</span></button>`).join(""):"<p class=\"empty\">No matches. Try an arrow name such as l0, an endpoint such as U3, or clear the filters.</p>";
  $("catalog-list").querySelectorAll("[data-object]").forEach(b=>b.addEventListener("click",()=>{({arrow:selectArrow,relation:selectRelation,vertex:selectVertex})[b.dataset.object](b.dataset.id);}));
}
function radius(id){return state.mode==="module"?24+Math.sqrt(V.get(id).dimension)*.75:25;}
function pathGeometry(a){
  const [ox,oy]=state.positions[a.source], [tx,ty]=state.positions[a.target];
  const key=[a.source,a.target].sort().join("|"),siblings=pairs.get(key),index=siblings.indexOf(a.name);
  if(a.source===a.target){
    const side=a.source[0]==="L"?-1:1,reach=62+index*38,r=radius(a.source);let start=[ox+side*r*.8,oy-r*.55],end=[ox+side*r*.8,oy+r*.55];
    let c1=[ox+side*(r+reach),oy-reach],c2=[ox+side*(r+reach),oy+reach];
    if(state.mode==="module"){[start,end]=[end,start];[c1,c2]=[c2,c1];}
    return {d:`M${start} C${c1} ${c2} ${end}`,label:[ox+side*(r+reach*.78),oy+(index?22:-12)]};
  }
  const [first,second]=key.split("|"),p=state.positions[first],q=state.positions[second],dx=q[0]-p[0],dy=q[1]-p[1],len=Math.hypot(dx,dy)||1;
  const offset=(index-(siblings.length-1)/2)*(len<200?62:66);
  const control=[(ox+tx)/2-dy/len*offset,(oy+ty)/2+dx/len*offset];
  let source=a.source,target=a.target;if(state.mode==="module"){source=a.target;target=a.source;}
  const s=state.positions[source],t=state.positions[target],ds=Math.hypot(control[0]-s[0],control[1]-s[1])||1,dt=Math.hypot(t[0]-control[0],t[1]-control[1])||1;
  const start=[s[0]+(control[0]-s[0])/ds*(radius(source)+3),s[1]+(control[1]-s[1])/ds*(radius(source)+3)];
  const end=[t[0]-(t[0]-control[0])/dt*(radius(target)+6),t[1]-(t[1]-control[1])/dt*(radius(target)+6)];
  return {d:`M${start} Q${control} ${end}`,label:[.25*start[0]+.5*control[0]+.25*end[0],.25*start[1]+.5*control[1]+.25*end[1]-7]};
}
function renderGraph(){
  const arrows=visibleArrows(),focus=selectedArrowSet(),focusVertices=new Set(),hasVisibleFocus=arrows.some(a=>focus.has(a.name));for(const n of focus){const a=A.get(n);focusVertices.add(a.source);focusVertices.add(a.target);}
  const {x,y,z}=state.camera;
  let svg=`<defs>${[...Object.entries(COLORS),["selected",PALETTE.selected]].map(([k,c])=>`<marker id="marker-${k}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="${c}"/></marker>`).join("")}</defs><g transform="translate(${x} ${y}) scale(${z})"><rect x="38" y="90" width="428" height="515" rx="22" fill="${COLORS.L}" opacity=".035"/><rect x="534" y="90" width="428" height="515" rx="22" fill="${COLORS.U}" opacity=".035"/><text x="68" y="74" class="layer-title">L · LOWER CORE</text><text x="747" y="74" class="layer-title">U · UPPER CORE</text>`;
  for(const a of arrows){const g=pathGeometry(a),active=focus.has(a.name),color=COLORS[layerOf(a)],opacity=active?1:(hasVisibleFocus?(state.resolvedTheme==="light" ? .62 : .48):.85);svg+=`<g data-edge="${a.name}" opacity="${opacity}"><path d="${g.d}" fill="none" stroke="${active?PALETTE.selected:color}" stroke-width="${active?2.7:1.6}" marker-end="url(#marker-${active?"selected":layerOf(a)})"/><path class="edge-hit" d="${g.d}" fill="none" stroke="transparent" stroke-width="16" data-arrow="${a.name}" tabindex="0" role="button" aria-label="Inspect arrow ${a.name}"><title>${a.name}: quiver ${a.source} → ${a.target}; action ${a.target} → ${a.source}</title></path><text class="edge-label" x="${g.label[0]}" y="${g.label[1]}" text-anchor="middle" fill="${active?PALETTE.selected:color}">${a.name}</text></g>`;}
  for(const v of DATA.vertices){const [px,py]=state.positions[v.id],r=radius(v.id),zero=state.mode==="module"&&!v.dimension,selected=state.selected.type==="vertex"&&state.selected.id===v.id;svg+=`<g class="vertex" data-node="${v.id}" transform="translate(${px} ${py})" tabindex="0" role="button" aria-label="Vertex ${v.id}, module dimension ${v.dimension}; drag or use arrow keys to move"><circle r="${r+7}" fill="${COLORS[v.id[0]]}" opacity="${(focusVertices.has(v.id)||selected) ? .12 : .035}"/><circle class="vertex-ring" r="${r}" fill="${PALETTE.node}" stroke="${selected?PALETTE.selected:COLORS[v.id[0]]}" stroke-width="${selected?3:1.6}" opacity="${zero ? .45 : 1}" ${zero?'stroke-dasharray="4 4"':""}/><text class="vertex-name" y="6" text-anchor="middle" fill="${zero?PALETTE.muted:PALETTE.text}">${v.id}</text>${state.mode==="module"?`<text class="vertex-dim" y="${r+24}" text-anchor="middle" fill="${zero?PALETTE.muted:COLORS[v.id[0]]}">${v.dimension===0?"0-space":"dim "+v.dimension}</text>`:""}</g>`;}
  svg+="</g>";$("quiver").innerHTML=svg;
  $("visible-count").textContent=`${arrows.length} / 43 arrows shown`;
  $("quiver").querySelectorAll("[data-arrow]").forEach(el=>{el.addEventListener("click",()=>selectArrow(el.dataset.arrow));el.addEventListener("keydown",e=>{if(e.key==="Enter"||e.key===" "){e.preventDefault();selectArrow(el.dataset.arrow);}});});
  $("quiver").querySelectorAll("[data-node]").forEach(el=>el.addEventListener("keydown",e=>{const id=el.dataset.node;if(e.key==="Enter"||e.key===" "){e.preventDefault();selectVertex(id);return;}const moves={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]};if(moves[e.key]){e.preventDefault();const d=moves[e.key],step=e.shiftKey?20:8;state.positions[id][0]+=d[0]*step;state.positions[id][1]+=d[1]*step;renderGraph();$("quiver").querySelector(`[data-node="${id}"]`).focus();}}));
}
function matrixSVG(a){
  if(!a.rows||!a.cols)return `<svg class="matrix-view" viewBox="0 0 300 95" role="img" aria-label="Zero map involving a zero-dimensional space"><text x="150" y="42" text-anchor="middle" fill="${PALETTE.muted}" font-size="15">${a.rows} × ${a.cols} zero matrix</text><text x="150" y="65" text-anchor="middle" fill="${PALETTE.muted}" font-size="11">A zero-dimensional space has an empty basis.</text></svg>`;
  const cell=11,pad=18,width=a.cols*cell+pad*2,height=a.rows*cell+pad*2,lookup=new Map(a.entries.map(([r,c,x])=>[`${r},${c}`,x]));
  let svg=`<svg class="matrix-view" viewBox="0 0 ${Math.max(width,70)} ${height}" role="img" aria-label="${a.rows} by ${a.cols} matrix; exact entries available in the sparse table"><rect x="${pad+(state.basis-1)*cell}" y="${pad-3}" width="${cell}" height="${a.rows*cell+6}" fill="${PALETTE.matrixHighlight}" opacity=".13"/>`;
  for(let r=1;r<=a.rows;r++)for(let c=1;c<=a.cols;c++){const val=lookup.get(`${r},${c}`)||"0",color=val==="0"?PALETTE.matrixZero:val[0]==="-"?COLORS.B:COLORS.L;svg+=`<rect class="matrix-cell" x="${pad+(c-1)*cell+.5}" y="${pad+(r-1)*cell+.5}" width="${cell-1}" height="${cell-1}" fill="${color}" data-row="${r}" data-col="${c}" data-value="${val}"><title>Row ${r}, column ${c}: ${val}</title></rect>`;}
  svg+=`<text x="${pad}" y="10" fill="${PALETTE.muted}" font-size="8">1</text>${a.cols>1?`<text x="${pad+(a.cols-1)*cell}" y="10" fill="${PALETTE.muted}" font-size="8">${a.cols}</text>`:""}<text x="3" y="${pad+9}" fill="${PALETTE.muted}" font-size="8">1</text><text x="2" y="${pad+(a.rows-1)*cell+9}" fill="${PALETTE.muted}" font-size="8">${a.rows}</text></svg>`;return svg;
}
function bindInspector(){
  $("inspector").querySelectorAll("[data-arrow]").forEach(b=>b.addEventListener("click",()=>selectArrow(b.dataset.arrow)));
  $("inspector").querySelectorAll("[data-relation]").forEach(b=>b.addEventListener("click",()=>selectRelation(b.dataset.relation)));
  $("inspector").querySelectorAll("[data-vertex]").forEach(b=>b.addEventListener("click",()=>selectVertex(b.dataset.vertex)));
  const basis=$("basis-index");if(basis)basis.addEventListener("change",()=>{const n=Number(basis.value);state.basis=Math.max(1,Math.min(Number(basis.max),Number.isFinite(n)?Math.trunc(n):1));renderInspector();});
  $("inspector").querySelectorAll(".matrix-cell").forEach(el=>{el.addEventListener("pointerenter",()=>{$("matrix-caption").textContent=`Row ${el.dataset.row}, column ${el.dataset.col}: ${el.dataset.value}. Click to inspect this input column.`;});el.addEventListener("click",()=>{state.basis=Number(el.dataset.col);renderInspector();});});
  const more=$("find-relations");if(more)more.addEventListener("click",()=>{state.tab="relations";state.query=state.selected.id;state.layer="all";syncControls();renderCatalog();});
}
function renderInspector(){
  const choice=state.selected;let html="";
  if(choice.type==="overview"){
    html=`<p class="kicker">THE WHOLE PICTURE</p><h2 class="object-title">Λ &amp; Z</h2><div class="info-card"><strong>Algebra: 190 + 7328 + 190 = 7708</strong><p style="margin:7px 0 0">Two copies of the diagonal core R are joined by the 7328-dimensional connecting bimodule. The displayed arrows and relations present this algebra over ℚ.</p></div><div class="info-card"><strong>Witness: 109 + 1 = 110</strong><p style="margin:7px 0 0">The lower layer has dimensions (26,30,40,13). The upper layer is a single basis vector at U3.</p></div><h3>Its five nonzero connecting actions</h3><div class="chips">${["b5","b10","b11","b15","b16"].map(n=>`<button class="chip" data-arrow="${n}">${n} ↦ ${esc(vectorText(applyArrow(n,new Map([[1,[1n,1n]]])),A.get(n).source))}</button>`).join("")}</div><div class="divider"></div><p class="description">Choose any arrow to inspect its exact matrix. Choose a relation to see the paths and their cancellation on a basis vector. All data come from the two published lists.</p><button class="quiet small" data-relation="R2">Try the relation 2·l0·l1 + l1·l0 = 0</button>`;
  }else if(choice.type==="arrow"){
    const a=A.get(choice.id),related=DATA.relations.filter(r=>r.terms.some(t=>t.word.includes(a.name)));
    html=`<p class="kicker">${a.name[0]==="b"?"CONNECTING ARROW":"DIAGONAL ARROW"}</p><h2 class="object-title">${a.name}</h2><div class="route"><span>${a.source}</span> → <span>${a.target}</span></div><p class="description">Quiver direction above. On the left module: <strong>Z_${a.target} → Z_${a.source}</strong>.</p><div class="divider"></div><h3>The exact matrix</h3><div class="matrix-meta"><span>${a.rows} rows × ${a.cols} columns</span><span>${a.entries.length} nonzero entries</span></div>${matrixSVG(a)}<p id="matrix-caption" class="matrix-caption">Cyan/teal = positive; amber = negative. Hover for exact values; click a column to apply it.</p>`;
    if(a.cols){const image=applyArrow(a.name,new Map([[state.basis,[1n,1n]]]));html+=`<label class="basis-control" for="basis-index">Input e(${a.target}, <input id="basis-index" type="number" min="1" max="${a.cols}" value="${state.basis}" aria-label="Input basis index"> )</label><div class="vector-output ${image.size?"":"zero-output"}" id="action-output">${a.name} · e(${a.target},${state.basis}) = ${esc(vectorText(image,a.source))}</div>`;}else html+=`<div class="info-card">Z_${a.target} is the zero space, so this is the unique zero map out of it.</div>`;
    html+=`<details><summary>Exact sparse entries · row, column, coefficient</summary><div class="sparse-table-wrap"><table class="sparse-table"><thead><tr><th>row</th><th>column</th><th>coefficient</th></tr></thead><tbody>${a.entries.map(([r,c,x])=>`<tr><td>${r}</td><td>${c}</td><td>${x}</td></tr>`).join("")||'<tr><td colspan="3">All entries are zero.</td></tr>'}</tbody></table></div></details><div class="divider"></div><h3>Relations containing ${a.name}</h3><div class="chips">${related.slice(0,12).map(r=>`<button class="chip" data-relation="${r.id}">${r.id}</button>`).join("")||'<span class="muted small">No displayed relation contains this arrow.</span>'}</div>${related.length>12?`<button id="find-relations" class="quiet small" style="margin-top:10px">Show all ${related.length} in the catalog</button>`:""}`;
  }else if(choice.type==="relation"){
    const r=R.get(choice.id),d=V.get(r.target).dimension,names=[...new Set(r.terms.flatMap(t=>t.word))];
    html=`<p class="kicker">${r.layer==="B"?"CONNECTING":"DIAGONAL"} RELATION</p><h2 class="object-title">${r.id}</h2><p class="description">Paths from ${r.source} to ${r.target}. Their module actions map Z_${r.target} to Z_${r.source}. This is relation ${r.index} in the published list.</p><div class="relation-expression">${relationHTML(r)}</div><p class="description" style="margin-top:9px">Click an arrow name to inspect its matrix. Products act on a vector from right to left.</p><div class="divider"></div><h3>See the cancellation on a basis vector</h3>`;
    if(d){const sum=relationImage(r,state.basis);html+=`<label class="basis-control" for="basis-index">Input e(${r.target}, <input id="basis-index" type="number" min="1" max="${d}" value="${state.basis}" aria-label="Input basis index"> )</label><div class="relation-terms">${r.terms.map(t=>`<div class="term-card"><div>${esc(wordText(t))}</div><div class="small muted">Apply ${esc([...t.word].reverse().join(", then "))}.</div><div class="term-image">${esc(vectorText(termImage(t,state.basis),r.source))}</div></div>`).join("")}</div><h3 style="margin-top:15px">Sum of the weighted images</h3><div id="relation-output" class="vector-output ${sum.size?"":"zero-output"}">${esc(vectorText(sum,r.source))}${sum.size?"":" ✓"}</div>`;}else html+=`<div id="relation-output" class="vector-output zero-output">Z_${r.target} = 0: there is no input basis vector. Every term acts as zero.</div>`;
    html+=`<p class="description small" style="margin-top:12px">An exact illustration on the selected vector, not an Ext computation. The complete saved matrices were checked against all 106 relations by QPA.</p><div class="divider"></div><h3>Arrows used</h3><div class="chips">${names.map(n=>`<button class="chip" data-arrow="${n}">${n}</button>`).join("")}</div>`;
  }else{
    const v=V.get(choice.id),incident=DATA.arrows.filter(a=>a.source===v.id||a.target===v.id),actionIn=incident.filter(a=>a.source===v.id&&a.entries.length),actionOut=incident.filter(a=>a.target===v.id&&a.entries.length);
    html=`<p class="kicker">${v.id[0]==="L"?"LOWER":"UPPER"} VERTEX</p><h2 class="object-title">${v.id}</h2><div class="info-card"><strong>dim Z_${v.id} = ${v.dimension}</strong><p style="margin:7px 0 0">${v.dimension?`Basis: e(${v.id},1), …, e(${v.id},${v.dimension}).`:"This vertex carries the zero vector space in Z. It is still a genuine vertex of the algebra."}</p></div>${v.id==="U3"?'<p class="description">The entire upper component of Z lives here: a single basis vector. Its five nonzero connecting actions land in the lower layer.</p>':""}<h3>Nonzero actions into this space</h3><div class="chips">${actionIn.map(a=>`<button class="chip" data-arrow="${a.name}">${a.name}: ${a.target} → ${a.source}</button>`).join("")||'<span class="small muted">None.</span>'}</div><h3 style="margin-top:16px">Nonzero actions out of this space</h3><div class="chips">${actionOut.map(a=>`<button class="chip" data-arrow="${a.name}">${a.name}: ${a.target} → ${a.source}</button>`).join("")||'<span class="small muted">None.</span>'}</div><div class="divider"></div><h3>All incident quiver arrows</h3><div class="chips">${incident.map(a=>`<button class="chip" data-arrow="${a.name}">${a.name}</button>`).join("")}</div><p class="description small" style="margin-top:12px">Loops appear in both action lists. Action directions are opposite to quiver directions.</p>`;
  }
  $("inspector").innerHTML=html;bindInspector();
}
function render(){syncControls();renderCatalog();renderGraph();renderInspector();}
function svgPoint(event){const p=$("quiver").createSVGPoint();p.x=event.clientX;p.y=event.clientY;return p.matrixTransform($("quiver").getScreenCTM().inverse());}
let drag=null;
$("quiver").addEventListener("pointerdown",e=>{if(e.button!==0||e.target.closest("[data-arrow]"))return;const p=svgPoint(e),node=e.target.closest("[data-node]")?.dataset.node;drag={id:e.pointerId,node,start:[p.x,p.y],pos:node?[...state.positions[node]]:[state.camera.x,state.camera.y],moved:false};$("quiver").setPointerCapture(e.pointerId);e.preventDefault();});
$("quiver").addEventListener("pointermove",e=>{if(!drag||drag.id!==e.pointerId)return;const p=svgPoint(e),dx=p.x-drag.start[0],dy=p.y-drag.start[1];drag.moved ||= Math.hypot(dx,dy)>3;if(drag.node){state.positions[drag.node]=[drag.pos[0]+dx/state.camera.z,drag.pos[1]+dy/state.camera.z];}else{state.camera.x=drag.pos[0]+dx;state.camera.y=drag.pos[1]+dy;}renderGraph();});
function endDrag(e){if(!drag||drag.id!==e.pointerId)return;const d=drag;drag=null;if($("quiver").hasPointerCapture(e.pointerId))$("quiver").releasePointerCapture(e.pointerId);if(d.node&&!d.moved)selectVertex(d.node);}
$("quiver").addEventListener("pointerup",endDrag);$("quiver").addEventListener("pointercancel",()=>{drag=null;});
function zoom(factor,point={x:500,y:350}){const old=state.camera.z,next=Math.min(3,Math.max(.5,old*factor));state.camera.x=point.x-(point.x-state.camera.x)*next/old;state.camera.y=point.y-(point.y-state.camera.y)*next/old;state.camera.z=next;renderGraph();}
$("quiver").addEventListener("wheel",e=>{e.preventDefault();zoom(Math.exp(-e.deltaY*.001),svgPoint(e));},{passive:false});
$("zoom-in").onclick=()=>zoom(1.2);$("zoom-out").onclick=()=>zoom(1/1.2);
$("fit-view").onclick=()=>{const pos=Object.values(state.positions),xmin=Math.min(...pos.map(p=>p[0]))-145,xmax=Math.max(...pos.map(p=>p[0]))+145,ymin=Math.min(...pos.map(p=>p[1]))-100,ymax=Math.max(...pos.map(p=>p[1]))+100;const z=Math.min(1000/(xmax-xmin),650/(ymax-ymin),1.3);state.camera={z,x:500-(xmin+xmax)/2*z,y:350-(ymin+ymax)/2*z};renderGraph();};
$("reset-layout").onclick=()=>{state.positions=structuredClone(INITIAL);state.camera={x:0,y:0,z:1};renderGraph();};
$("overview").onclick=()=>{state.selected={type:"overview",id:"overview"};render();};
$("mode-algebra").onclick=()=>setMode("algebra");$("mode-module").onclick=()=>setMode("module");
$("only-nonzero").onchange=e=>{state.nonzero=e.target.checked;renderGraph();};
$("layer").onchange=e=>{state.layer=e.target.value;renderCatalog();renderGraph();};
$("search").oninput=e=>{state.query=e.target.value;renderCatalog();};
$("clear-search").onclick=()=>{state.query="";state.layer="all";syncControls();renderCatalog();renderGraph();};
document.querySelectorAll("[data-tab]").forEach(b=>b.onclick=()=>{state.tab=b.dataset.tab;syncControls();renderCatalog();});
function tour(action){state.mode="module";state.nonzero=true;state.layer="all";state.query="";state.positions=structuredClone(INITIAL);state.camera={x:0,y:0,z:1};action();}
$("tour-bridge").onclick=()=>tour(()=>selectArrow("b15"));$("tour-relation").onclick=()=>tour(()=>selectRelation("R2"));$("tour-loop").onclick=()=>tour(()=>selectArrow("l0"));
$("about-open").onclick=showAbout;$("about-footer").onclick=showAbout;$("about-close").onclick=()=>$("about").close();
$("about").addEventListener("click",e=>{if(e.target===$("about")){const b=$("about").getBoundingClientRect();if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)$("about").close();}});
function download(name,content,type){const url=URL.createObjectURL(new Blob([content],{type})),a=document.createElement("a");a.href=url;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);}
$("save-data").onclick=()=>download("arc-counterexample-exact-data.json",JSON.stringify(DATA,null,2),"application/json");
$("save-svg").onclick=()=>{const svg=$("quiver").cloneNode(true),style=document.createElementNS("http://www.w3.org/2000/svg","style");style.textContent=$("app-style").textContent;svg.prepend(style);svg.setAttribute("width","1000");svg.setAttribute("height","700");svg.setAttribute("data-theme",state.resolvedTheme);const bg=document.createElementNS("http://www.w3.org/2000/svg","rect");bg.setAttribute("width","100%");bg.setAttribute("height","100%");bg.setAttribute("fill",PALETTE.canvas);svg.insertBefore(bg,svg.children[1]);download("arc-quiver.svg",new XMLSerializer().serializeToString(svg),"image/svg+xml");};
$("dimension-strip").innerHTML=DATA.vertices.map(v=>`<button class="dimension-cell ${v.dimension?"":"zero"}" data-v="${v.id}" aria-label="Inspect ${v.id}, dimension ${v.dimension}"><span>${v.id}</span><strong>${v.dimension}</strong></button>`).join("");
$("dimension-strip").querySelectorAll("[data-v]").forEach(b=>b.onclick=()=>selectVertex(b.dataset.v));
$("fingerprints").innerHTML=DATA.sources.map(s=>`<p>${esc(s.path)}<br>${s.sha256}</p>`).join("");
$("theme-select").onchange=e=>setTheme(e.target.value,true);
themeMedia.addEventListener("change",()=>{if(state.theme==="system")setTheme("system");});
let initialTheme="system";
try{initialTheme=localStorage.getItem(THEME_KEY)||"system";}catch{/* Use the OS preference when local storage is unavailable. */}
setTheme(initialTheme);
