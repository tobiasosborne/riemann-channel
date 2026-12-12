// SVG plates shared by the book, the short edition and the interactive essay.
// Dimensions are viewBox units. Arithmetic is kept at full precision until drawing.
const C = {blue:'#183f95', red:'#bb371b', ink:'#161c2a', muted:'#4d5460', grid:'#b2b5b7', paper:'#fcfaf4'}
const {sin,cos,PI,log,sqrt,abs,hypot} = Math, tau=2*PI
const seq = n=>Array.from({length:n},(_,i)=>i)
const fixed = (x,k=3)=>(abs(x)<.5*10**-k?0:x).toFixed(k).replace('-','−')
const sign = (x,k=3)=>(x>0?'+':'')+fixed(x,k)
const svg = (w,h,label,g)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}" role="img" aria-label="${label}">${g}</svg>`
const xy = (x,y)=>x.toFixed(2)+','+y.toFixed(2)
const path = (d,stroke=C.ink,width=1,fill='none',extra='')=>`<path d="${d}" stroke="${stroke}" stroke-width="${width}" fill="${fill}" ${extra}/>`
const line = (x,y,x2,y2,c=C.grid,w=1,attr='')=>path('M'+xy(x,y)+'L'+xy(x2,y2),c,w,'none',attr)
const dot = (x,y,r=3,fill=C.red,stroke=fill)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${fill}" stroke="${stroke}" />`
const label = (x,y,s,anchor='start',size=13,c=C.muted,style='')=>`<text x="${x}" y="${y}" font-family="Labels, sans-serif" font-size="${size}" text-anchor="${anchor}" fill="${c}" ${style}>${s}</text>`
const circlePt = (j,r=262)=>[300+r*sin(tau*j/257),300-r*cos(tau*j/257)]
function orbit(n,start) {
  let j=start,a=[]
  do { a.push(j); j=n*j%257 } while(j!==start)
  return a
}
function wheel(n=2,start=7,step=0,detail=true) {
  const orb=orbit(n,start),current=orb[step%orb.length]
  let g='', lines='',ticks=''
  for(let j=0;j<257;j++){
    const [x,y]=circlePt(j)
    lines+='M'+xy(x,y)+'L'+xy(...circlePt(n*j))
    ticks+='M'+xy(...circlePt(j,266))+'L'+xy(...circlePt(j,j%16===0&&j!==256?278:270))
  }
  g+=path(lines,C.blue,1,'none','stroke-opacity=".82"')
  g+=path(ticks,C.ink,1.05)+dot(300,300,262,'none',C.blue)
  if(detail){
    for(let j=0;j<257;j+=32){
      if(j===256)continue
      const [x,y]=circlePt(j,290)
      g+=label(x,y+4,j,'middle',13,C.ink)
    }
  }
  // Draw up to sixteen successive chords, starting at the chosen label.
  for(let i=0;i<Math.min(16,orb.length);i++){
    let j=orb[(step+i)%orb.length]
    g+=line(...circlePt(j),...circlePt(n*j),C.red,1.95)
  }
  const a=circlePt(current), b=circlePt(current*n)
  g+=line(...a,...b,C.red,3.8)+dot(...a,6,C.paper,C.red)+dot(...b,5.5)
  return svg(600,600,`Multiplication by ${n} modulo 257. Starting at ${current}, the orbit has ${orb.length} labels.`,g)
}

function packets(r=2) {
  // Position coordinate, each polygon shows sqrt(r)/x on [r,2r).
  const X=x=>24+x*69.7, Y=y=>157-y*119
  let g = ''
  for(let i=1;i<=8;i++)g+=line(X(i),155,X(i),163,C.ink)+label(X(i),181,i,'middle',14)
  for(const [a,c,k] of [[1,C.blue,0],[r,C.red,1]]){
    const d=seq(91).map(i=>{let x=a*(1+i/90);return (i?'L':'M')+xy(X(x),Y(sqrt(a)/x))}).join('')
    g+=path(d+'L'+xy(X(2*a),157)+'L'+xy(X(a),157)+'Z','none',0,c,'fill-opacity=".13"')
    g+=path(d,c,2.4)+line(X(a),157,X(a),Y(1/sqrt(a)),c,1.25)
    g+=dot(X(a),Y(1/sqrt(a)),3.6,c)+dot(X(2*a),Y(.5/sqrt(a)),3.6,C.paper,c)
    if(!k||r>1.5)g+=label(X(a)+3,Y(1/sqrt(a))-13,k?'moved':'fixed','start',14,c)
  }
  g+=line(24,157,594,157,C.ink)+label(606,162,'x')
  return svg(620,192,'Two reciprocal packets at scales one and '+fixed(r,3),g)
}

function overlap(data,q=5,j=400,conj=1){
  const tbl=data.tables[q],d=tbl[0][0], X=i=>42+550*i/1200, Y=v=>126-98*v
  let g=''
  for(let y of [1,.5,0,-.5,-1])g+=line(42,Y(y),592,Y(y),y?C.grid:C.ink,.75)+label(32,Y(y)+4,fixed(y,1),'end',12)
  for(let i of [0,400,800,1200])g+=line(X(i),224,X(i),230,C.ink)+label(X(i),247,1+i/400,'middle',14)
  for(let [key,c,dash] of [[2,C.muted,'stroke-dasharray="4 4"'],[0,C.blue,''],[1,C.red,'']]){
    const v=p=>key===2?2*p[2]:p[key]/d*(key?conj:1)
    g+=path(tbl.map((p,i)=>(i?'L':'M')+xy(X(i),Y(v(p)))).join(''),c,key===2?1.6:2.2,'none',dash)
    g+=dot(X(j),Y(v(tbl[j])),key===2?3.5:4,c)
  }
  g+=line(X(j),20,X(j),224,C.ink,.85,'stroke-dasharray="2 3"')
  return svg(620,254,'Normalized ordinary and arithmetic overlap as the scale runs from 1 to 4',g)
}
function eigen(data,index=3) {
  const row=data.rows[index], X=e=>34+552*(e+14)/28
  let g=''
  for(let x=-12;x<=12;x+=4)g+=line(X(x),93,X(x),100,C.ink)+label(X(x),118,fixed(x,0),'middle',14)
  g+=line(34,93,586,93,C.ink)+line(34,177,586,177,C.ink)
  g+=label(310,23,row.size+' states','middle',16,C.blue)+label(310,212,'reference','middle',16,C.red)
  data.ref.forEach((v,i)=>{
    const x=X(row.energy[i]), y=X(v)
    g+=line(x,41,x,93,C.blue,2)+dot(x,41,3.4,C.blue)
    g+=line(y,131,y,177,C.red,2)+dot(y,177,3.4,C.paper,C.red)
    g+=line(x,96,y,126,C.grid,.9,'stroke-dasharray="2 3"')
  })
  return svg(620,222,'Six central energies and six independently located sign changes on one scale',g)
}
function layers(N,w) {
  let re=0, im=0, dist=1
  for(let j=0;j<N;j++){
    const a=tau*w*j/N
    re+=cos(a)/N; im+=sin(a)/N
    if(j)dist+=2-2*cos(tau*w/N)
  }
  return {re,im,k:re*re+im*im,eta:sqrt(dist/N)}
}
function phases(N=64,w=1) {
  let g='', k=layers(N,w)
  const X=i=>22+342*(i+.5)/N
  for(let i=0;i<4;i++)g+=line(22,52+40*i,364,52+40*i,C.grid,.65)
  const p=t=>[495+89*cos(t),114-89*sin(t)]
  g+=dot(495,114,89,'none',C.grid)+line(395,114,595,114)+line(495,14,495,214)
  let a=495,b=114
  for(let i=0;i<N;i++){
    let t=tau*w*i/N, y=172-120*w*i/N
    g+=line(X(i),172,X(i),y,C.blue,Math.min(2,170/N))
    g+=dot(X(i),y,Math.min(2.6,100/N),C.blue)
    g+=line(495,114,...p(t),C.blue,.75,'stroke-opacity=".62"')
    g+=dot(...p(t),Math.min(2,106/N),C.blue)
    const x=a+89*cos(t)/N,z=b-89*sin(t)/N
    g+=line(a,b,x,z,C.red,3)
    a=x; b=z
  }
  g+=dot(a,b,4,C.red)
  g+=label(21,224,N+' layers in order','start',14,C.ink)+label(495,240,'mean phase','middle',14,C.red)
  g+=label(22,35,'one turn','start',13)+label(22,191,'zero','start',13)
  return svg(620,248,'Phase by layer and the sum of the scaled phases, ending at the mean, squared length '+fixed(k.k,4),g)
}
function orbitStrip(){
  return '<div class="strip">'+[2,3,4].map(n=>'<div>'+wheel(n,7,0,false)+'<small>× '+n+'  ·  period '+orbit(n,7).length+'</small></div>').join('')+'</div>'
}
function trace(){
  // First 23 trials of the log-time step search on the cover of the clock.
  let g=''
  for(let i=1;i<=23;i++){
    let j=Math.round(i*log(2)/log(3))
    const y=8+8*i, x=310+490*(i*log(2)-j*log(3))
    g+=line(310,y,x,y,C.blue,1.2)+dot(x,y,2.3,C.blue)
  }
  g+=line(310,8,310,204,C.red,1.4)
  g+=label(310,225,'0','middle',14,C.red)+label(38,225,'−½ log 3')+label(582,225,'+½ log 3','end')
  return svg(620,232,'Signed distance from i log 2 to its nearest multiple of log 3 for i 1 through 23',g)
}
function gap(){
  const X=x=>50+610*x
  let g=line(X(0),117,X(.86),117,C.ink)
  for(const [a,b,c,text] of [[0,.25,C.blue,'first wave'],[.25,.5,C.red,'second wave']]){
    g+=path('M'+xy(X(a),117)+'V42H'+X(b)+'V117',c,2,c,'fill-opacity=".10"')
    g+=label(X((a+b)/2),28,text,'middle',13,c)
  }
  g+=line(X(log(2)),22,X(log(2)),118,C.ink,1,'stroke-dasharray="3 4"')
  g+=label(X(log(2)),18,'first prime shift','middle',13,C.ink)
  for(const [x,s] of [[0,'0'],[.25,'¼'],[.5,'½'],[log(2),'log 2']])
    g+=line(X(x),117,X(x),123,C.ink)+label(X(x),141,s,'middle',14)
  return svg(620,149,'Two unit log waves fit strictly before the first prime shift.',g)
}
function differences(data,index){
  const row=data.rows[index],range=[.5,.04,.001,.0002][index]
  let g=''
  const X=x=>310+255*x/range
  for(let j=0;j<6;j++){
    const d=row.energy[j]-data.ref[j],y=j*20+31
    g+=line(55,y,565,y,C.grid,.65)+label(37,y+4,j+1,'end',12)
    g+=line(310,y,X(d),y,d>0?C.red:C.blue,2)+dot(X(d),y,3,d>0?C.red:C.blue)
  }
  g+=line(310,16,310,142,C.ink)+label(310,163,'0','middle')
  g+=label(55,163,'−'+range)+label(565,163,'+'+range,'end')
  return svg(620,178,'Signed error by level from low to high. Horizontal limits are plus or minus '+range+'.',g)
}
