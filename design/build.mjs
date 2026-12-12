import {readFileSync as file,writeFileSync as write,existsSync,mkdirSync} from "node:fs"
import {fileURLToPath,pathToFileURL} from 'node:url'
import {resolve,dirname} from 'node:path'
import {execFileSync} from 'node:child_process'
import {chromium} from 'playwright-core'
import temml from 'temml'
process.chdir(resolve(dirname(fileURLToPath(import.meta.url)),'..'))
const read = p=>file(p,'utf8')
const options=process.argv.slice(2)
const wanted = key=>!options.length||options.includes(key)
const branch='https://github.com/tobiasosborne/riemann-channel'
const source=branch+'/blob/master/'
const css = read('design/type.css').replace(/FONT-(\w+)/g,(_,name)=>'data:font/woff2;base64,'+file('design/fonts/'+name+'.woff2').toString('base64'))
const licenses=['Garamond','Math','Inter'].map(s=>read('design/fonts/'+s+'-LICENSE.txt')).join('\n').replaceAll('--','—')
const figures=read('design/plates.js'), readings=JSON.parse(read('design/readings.json'))
const plates=new Function('readings',figures+`
  return {gap:gap(),difference:differences(readings,3),wheel:wheel(),packets:packets(),overlap:overlap(readings),eigen:eigen(readings),
    phases:phases(),strip:orbitStrip(),trace:trace(),triple:wheel(3),single:wheel(2,7,0,false),
    mark:svg(48,48,'',seq(17).map(j=>line(24+22*sin(tau*j/17),24-22*cos(tau*j/17),24+22*sin(tau*2*j/17),24-22*cos(tau*2*j/17),C.blue,1.9)).join(''))}
`)(readings)
const macros={...plates,repo:branch,bundle:branch+'/raw/refs/heads/master/design/riemann-channel-html.zip',guide:source+'beds/RESEARCH.md',checks:source+'beds/VERIFICATION.md',
  paper:source+'paper/paper.pdf',summary:source+'summary/summary.pdf',design:'<a href="'+source+'DESIGN.md">Design notes ↗</a>'}
const math=(s,block)=>temml.renderToString(s.trim().replaceAll('&lt;', '<').replaceAll('&gt;', '>'),{displayMode:block,throwOnError:true,strict:true,annotate:true})
function typeset(s){
  return s.replace(/\\\[([\s\S]*?)\\\]/g,(_,tex)=>'<div class="mathline">'+math(tex,true)+'</div>')
   .replace(/\\\(([\s\S]*?)\\\)/g,(_,tex)=>math(tex,false))
   .replace(/\[\[bed:([^|]+)\|([^\]]+)\]\]/g,(_,p,t)=>{
     if(!existsSync('beds/'+p.split('#')[0]))throw Error('Missing source '+p)
     return '<a href="'+source+'beds/'+p+'">'+t+'</a>'
   }).replace(/\[\[([a-z]+)\]\]/g,(_,tag)=>{if(!macros[tag])throw Error(tag);return macros[tag]})
}
function html(title,content,style='',script=''){
  return '<!doctype html>\n<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#fcfaf4"><title>'+title+'</title>\n<!-- Embedded type licenses\n'+licenses+'-->\n<style>\n'+css+'\n'+style+'</style></head>\n<body>\n'+content+(script?'\n<script>\n'+script+'\n</script>':'')+'\n</body></html>\n'
}
if(wanted('web')){
  write('index.html',html('Riemann Channel · An interactive essay',typeset(read('web/source.html')),read('web/essay.css'),figures+'\nconst readings='+JSON.stringify(readings)+';\n'+read('web/essay.js')))
}
const browser=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/google-chrome',args:['--disable-dev-shm-usage']})
const page=await browser.newPage({viewport:{width:1380,height:940},deviceScaleFactor:1})
page.on('pageerror',err=>{console.error(err);process.exitCode=1})
async function load(path) {
  await page.goto(pathToFileURL(resolve(path)).href)
  await page.evaluate(()=>document.fonts.ready)
}
const tmp=process.env.PROOFS
if(tmp)mkdirSync(tmp,{recursive:true})
if(wanted('web')&&tmp){
  await load('index.html')
  await page.screenshot({path:tmp+'/web.png',fullPage:true})
  await page.setViewportSize({width:390,height:843})
  await page.screenshot({path:tmp+'/mobile.png',fullPage:true})
  await page.setViewportSize({width:1380,height:940})
}
for(const ed of ['summary','paper']){
  if(!wanted(ed))continue
  const synopsis=ed==='summary'
  const title='Riemann Channel · '+(synopsis?'A short guide':'Dilation, arithmetic overlaps and the measured clock')
  const pages=read(ed+'/source.html').trim().split(/^%% /m).filter(Boolean)
  const leaves=pages.map((part,i)=>{
    const [head,...rest]=part.trim().split('\n')
    const [id,running,links='']=head.split('|')
    const count=String(i+1).padStart(2,'0')
    const reference=links?links.split(' ').map((item,i,all)=>{
      const bed=item.slice(0,2)
      const path=read('design/beds.txt').trim().split('\n')[Number(bed)-1]
      const ref=path+'/'+(item.slice(3)||'REPORT.md')
      const same=all.filter(link=>link.startsWith(bed))
      const label=bed+(same.length>1?String.fromCharCode(97+same.indexOf(item)):'')
      return '[[bed:'+ref+'|'+label+' ↗]]'
    }).join(' &nbsp; '):''
    return '<article id="'+id+'" class="leaf '+(i===0?'cover':'')+'">'+
      '<header><a href="#'+(i===0?'front':'contents')+'">'+plates.mark+' Riemann Channel</a><span>'+running+'</span></header>'+
      '<div class="matter">'+typeset(rest.join('\n'))+'</div>'+
      '<footer><span>'+(reference?'Sources &nbsp; '+typeset(reference):'12 December 2026')+'</span>'+
      '<a href="#'+id+'">'+(synopsis?'Short guide':'Research paper')+' &nbsp; / &nbsp; '+count+'</a></footer></article>'
  })
  const out=ed+'/'+ed
  write(out+'.html',html(title,'<main class="'+ed+'">'+leaves.join('\n')+'</main>',read('design/print.css')))
  await load(out+'.html')
  await page.emulateMedia({media:'print'})
  const result=await page.evaluate(()=>{
    return [...document.querySelectorAll('.leaf')].map(leaf=>{
      const m=leaf.querySelector('.matter'),r=m.getBoundingClientRect()
      const bottom=Math.max(...[...m.children].map(c=>c.getBoundingClientRect().bottom))
      const over=[...m.querySelectorAll('math,.mathline,table')].filter(c=>c.getBoundingClientRect().right>r.right+2||c.scrollWidth>c.clientWidth+3&&c.clientWidth).map(c=>c.tagName)
      return [leaf.id,Math.round(r.bottom-bottom),over.join(',')]
    })
  })
  console.log(ed,result.map(([k,g,o])=>k+':'+g+(o?'!'+o:'')).join(' '))
  if(result.some(([k,g,o])=>g<0||o))throw Error('Typesetting overflow in '+ed)
  const pdf=await page.pdf({printBackground:true,preferCSSPageSize:true,tagged:true,outline:true})
  // Compare without wall-clock fields and Chrome's session-specific structure
  // identifiers. Retain the identity relationships between the tagged nodes.
  // Leave the actual tagged PDF produced by Chrome intact.
  function comparable(bytes){
    const ids=new Map()
    return bytes.toString('latin1')
      .replace(/\/(CreationDate|ModDate) \(D:[^)]+\)/g,'')
      .replace(/\(node\d+\)/g,key=>{
        if(!ids.has(key))ids.set(key,ids.size)
        return '(node'+ids.get(key)+')'
      })
  }
  if(!existsSync(out+'.pdf')||comparable(file(out+'.pdf'))!==comparable(pdf))write(out+'.pdf',pdf)
  await page.emulateMedia({media:'screen'})
}
if(wanted('readme')){
  mkdirSync('design/readme',{recursive:true})
  const cover=await browser.newPage({viewport:{width:1250,height:500},deviceScaleFactor:1.6})
  await cover.setContent(html('Riemann Channel',typeset(read('design/readme.html')),read('design/readme.css')))
  await cover.evaluate(()=>document.fonts.ready)
  await cover.screenshot({path:'design/readme/cover.png',fullPage:true})
  for(const [ed,ids] of [['summary',['contents','wave','pole']],['paper',['front','form','launch']]]){
    await load(ed+'/'+ed+'.html')
    await page.setViewportSize({width:2292,height:1000})
    await page.addStyleTag({content:'main{display:flex;gap:26px;padding:35px 48px;background:#e6e5e0}.leaf{flex:none;margin:0;box-shadow:0 4px 11px #161c2a22}'})
    await page.evaluate(ids=>{
      const leaves=ids.map(id=>document.getElementById(id))
      document.querySelector('main').replaceChildren(...leaves)
    },ids)
    await page.locator('main').screenshot({path:'design/readme/'+ed+'.png'})
  }
}
await browser.close()
if(wanted('bundle'))execFileSync('python3',['design/bundle.py'])
