const el = id=> document.getElementById(id)
const set = (id,val)=>{el(id).innerHTML=val}
function choose(id,value){
  for(const btn of el(id).querySelectorAll('button'))
    btn.setAttribute('aria-pressed', Number(btn.dataset.v)===value)
}
function group(id,value,fn){
  choose(id,value)
  el(id).onclick=e=>{
    const button=e.target.closest('button')
    if(button){ const v=Number(button.dataset.v); choose(id,v); fn(v) }
  }
}
function list(id,obj){
  set(id,Object.entries(obj).map(([k,v])=>'<dt>'+k+'</dt><dd>'+v+'</dd>').join(''))
}
let n=2,start=7,step=0,q=5,size=3,N=64
function rotate(){
  const o=orbit(n,start),j=o[step%o.length]
  set('wheel',wheel(n,start,step))
  el('orbittext').textContent=j+' → '+(j*n%257)+'   ·   period '+o.length+'   ·   step '+(step%o.length+1)
}
group('multipliers',n,v=>{n=v;step=0;rotate()})
el('step').onclick=()=>{step++;rotate()}
el('reset').onclick=()=>{n=2;start=7;step=0;choose('multipliers',2);rotate()}
el('wheel').onclick=e=>{
  const box=el('wheel').getBoundingClientRect()
  const x=e.clientX-box.left-box.width/2,y=e.clientY-box.top-box.height/2
  if(hypot(x,y)<.1*box.width)return
  start=(Math.round(Math.atan2(x,-y)*257/tau)+257)%257
  step=0;rotate()
}
function components(q,idx){
  const base=abs(q),sg=q<0?-1:1,r=1+idx/400
  const [,,,real,pole]=readings.tables[base][idx]
  const chi=({1:[1],5:[0,1,2,-2,-1],7:[0,1,1,-1,1,-1,-1]})[base]
  const terms=[['Real place + log q',real,0],['Poles',pole,0]]
  for(let m of [2,3,4,5,7]){
    const f=chi[m%base],z=abs(log(r/m))
    const b=-log(m===4?2:m)/sqrt(m)*Math.max(0,Math.exp(-z/2)-.5*Math.exp(z/2))
    terms.push(['× '+m,abs(f)===1?b*f:0,abs(f)===2?sg*b*f/2:0])
  }
  return terms
}
function move(){
  let idx=Number(el('ratio').value),r=1+idx/400,sg=q<0?-1:1,base=abs(q)
  const data=readings.tables[base], d=data[0][0], [re,im0,ordinary]=data[idx],im=sg*im0
  set('packets',packets(r));set('overlaps',overlap(readings,base,idx,sg))
  set('rvalue',fixed(r,4));choose('snaps',idx)
  el('ratio').setAttribute('aria-valuetext','Scale '+r)
  set('note',({5:'Order four. The shifts at 2 and 3 point in opposite imaginary directions.',
    '-5':'Conjugation reverses the imaginary part and preserves the magnitude.',
    1:'The zeta sector includes two pole terms. All its overlaps are real.',
    7:'The quadratic character modulo 7 gives real overlaps and vanishes on multiples of 7.'})[q])
  set('magnitude',fixed(hypot(re,im)/d,6))
  list('readout',{'Ordinary':fixed(2*ordinary,6),'Real part':fixed(re/d,6),'Imaginary part':fixed(im/d,6),'Diagonal':fixed(d,6)})
  const terms=components(q,idx)
  const dec=x=>abs(x)<1e-8?'—':fixed(x,5)
  set('terms',terms.map(([l,x,y])=>'<tr><td>'+l+'</td><td>'+dec(x)+'</td><td>'+dec(y)+'</td></tr>').join(''))
  return terms
}
group('sector',5,v=>{q=v;move()})
group('snaps',400,v=>{el('ratio').value=v;move()})
el('ratio').oninput=move
function clock(){
  const row=readings.rows[size]
  set('spectrum',eigen(readings,size));set('differences',differences(readings,size));set('error',fixed(Math.max(...row.error),6))
  list('ticks',{'States':row.size,'Tick':fixed(row.tick,8)})
  set('energies',row.energy.map((v,i)=>'<tr><td>'+fixed(v,6)+'</td><td>'+fixed(readings.ref[i],6)+'</td><td>'+fixed(row.error[i],7)+'</td></tr>').join(''))
}
group('size',3,v=>{size=v;clock()})
function wind(){
  const w=Number(el('winding').value)/100, {k,eta}=layers(N,w)
  set('turns',fixed(w,2));set('phases',phases(N,w))
  set('penalty',fixed(50*(1-k),4))
  list('phaseValues',{'Shift error':fixed(eta,6),'Pole strength':fixed(k,6)})
  el('winding').setAttribute('aria-valuetext',w+' turns')
}
group('layers',64,v=>{N=v;wind()})
el('winding').oninput=wind
function twist(){
  const percent=Number(el('share').value), drift=percent/100*log(13)
  set('fraction',percent+'%');set('drift',fixed(drift,6))
  el('share').setAttribute('aria-valuetext',percent+' percent')
  set('twistText',percent?'A '+percent+'% mixture costs '+percent+'% of log 13. The extra scalar produces a continuous component at the quartic character modulo 13.':'At zero mixture the original discrete clocks remain in every sector, assuming GRH.')
  set('twists',[1,5,7,13].map(c=>'<tr><td>'+c+'</td><td>'+(c===13?13:13*c)+'</td><td class="'+(c===13?'red':'')+'">'+fixed(c===13?drift:0,6)+'</td></tr>').join(''))
}
el('share').oninput=twist
rotate(); move(); clock(); wind(); twist()
