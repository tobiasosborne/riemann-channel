import {existsSync, readFileSync} from 'node:fs'
import {execFileSync} from 'node:child_process'
import {strict as assert} from 'node:assert'
import {fileURLToPath,pathToFileURL} from 'node:url'
import {resolve,dirname} from 'node:path'
import {chromium} from 'playwright-core'
process.chdir(resolve(dirname(fileURLToPath(import.meta.url)),'..'))
const browser=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/google-chrome'})
const page=await browser.newPage({offline:true,reducedMotion:'reduce'})
page.setDefaultTimeout(5000)
const errors=[]
page.on('pageerror',err=>errors.push(err.message))
page.on('request',req=>{if(/^https?:/.test(req.url())) errors.push('external request '+req.url())})
const output=(cmd,...args)=>execFileSync(cmd,args,{encoding:'utf8'})
const root='https://github.com/tobiasosborne/riemann-channel/blob/master/'
const checkPath=path=>assert(existsSync(path.split('#')[0]),'Missing '+path)
async function load(path){
  await page.goto(pathToFileURL(resolve(path)).href)
  await page.evaluate(()=>document.fonts.ready)
  const links=await page.evaluate(()=>[...document.links].map(a=>a.getAttribute('href')))
  for(const a of links){
    if(a.startsWith('#'))assert.equal(await page.locator(a).count(),1,a)
    if(a.startsWith(root))checkPath(a.slice(root.length))
  }
  assert.equal(await page.locator('merror').count(),0)
  assert.equal(await page.evaluate(()=>document.body.innerText.includes('[[')),false)
  assert(await page.evaluate(()=>[...document.fonts].every(font=>font.status!=='error')))
  return links
}
async function layout(name){
  for(const width of [320,375,390,550,740,768,920,1100,1440]){
    await page.setViewportSize({width,height:900})
    const amount=await page.evaluate(()=>document.documentElement.scrollWidth-innerWidth)
    assert(amount<2,name+' overflows at '+width+' by '+amount+' px')
  }
}
try {
  await load('index.html')
  const txt=selector=>page.locator(selector).textContent()
  const choose=(grp,v)=>page.click('#'+grp+' button[data-v="'+v+'"]')
  const input=(key,v)=>page.locator('#'+key).fill(String(v))
  assert.equal(await txt('#magnitude'),'0.751656')
  assert.match(await txt('#orbittext'),/7 → 14.*period 16/)
  await choose('multipliers',3)
  await page.click('#step')
  assert.match(await txt('#orbittext'),/21 → 63.*period 256/)
  await page.click('#reset')
  assert.match(await txt('#orbittext'),/7 → 14/)
  await choose('snaps',0)
  assert.equal(await txt('#magnitude'),'1.000000')
  await input('ratio',400)
  await choose('sector',-5)
  assert.equal(await txt('#magnitude'),'0.751656')
  assert.equal(await txt('#readout dd:nth-of-type(3)'),'0.308024')
  for(const q of [1,7]){
    await choose('sector',q)
    assert.equal(await txt('#readout dd:nth-of-type(3)'),'0.000000')
  }
  await choose('sector',5)
  const imbalance=await page.evaluate(()=>{
    let worst=0
    for(const c of [1,7,5,-5])for(let i=0;i<=1200;i++){
      const [x,y]=readings.tables[abs(c)][i]
      const [a,b]=components(c,i).reduce(([r,s],[,u,v])=>[r+u,s+v],[0,0])
      worst=Math.max(worst,hypot(x-a,Math.sign(c)*y-b))
    }
    return worst
  })
  assert(imbalance<2e-11)
  for(const [j,value] of ['0.484600','0.032220','0.000813','0.000195'].entries()){
    await choose('size',j)
    assert.equal(await txt('#error'),value)
    assert.equal(await page.locator('#energies tr').count(),6)
  }
  assert.equal(await txt('#penalty'),'50.0000')
  await choose('layers',1024)
  assert.equal(await txt('#phaseValues dd:first-of-type'),'0.031846')
  await input('winding',0)
  assert.equal(await txt('#penalty'),'0.0000')
  assert.equal(await txt('#drift'),'0.641237')
  await input('share',0)
  assert.equal(await txt('#drift'),'0.000000')
  await input('share',100)
  assert.equal(await txt('#drift'),'2.564949')
  for(const item of await page.locator('details > summary').all())await item.click()
  await layout('essay')
  console.log('Essay • all controls offline • 4,804 sums • worst discrepancy',imbalance)
  for(const [ed,count] of [['summary',8],['paper',24]]){
    const stem=ed+'/'+ed, pdf=stem+'.pdf'
    const links=await load(stem+'.html')
    await layout(ed)
    assert.equal(await page.locator('.leaf').count(),count)
    const info=output('pdfinfo',pdf)
    assert.equal(Number(info.match(/Pages:\s+(\d+)/)[1]),count)
    const urls=output('pdfinfo','-url',pdf)
    const dests=output('pdfinfo','-dests',pdf)
    for(const link of links){
      if(link.startsWith('#'))assert(dests.includes('"'+link.slice(1)+'"'),link)
      else assert(urls.includes(link),link)
    }
    const leaves=output('pdftotext','-layout',pdf,'-').split('\f')
    for(let i=0;i<count;i++)assert(leaves[i].includes('Riemann Channel')&&leaves[i].length>150)
    await page.emulateMedia({media:'print'})
    const gaps=await page.evaluate(()=>[...document.querySelectorAll('.leaf')].map(leaf=>{
      const footer=leaf.querySelector('footer').getBoundingClientRect().top
      return footer-Math.max(...[...leaf.querySelectorAll('.matter > *')].map(e=>e.getBoundingClientRect().bottom))
    }))
    assert(Math.min(...gaps)>10)
    await page.emulateMedia({media:'screen'})
    console.log(ed,'•',count,'pages •',new Set(links).size,'destinations • minimum footer clearance',Math.floor(Math.min(...gaps))+'px')
  }
  for(const name of ['README.md','DESIGN.md']){
    const source=readFileSync(name,'utf8')
    for(const [,p] of source.matchAll(/(?:\]\(|(?:href|src)=")([^")]+)[")]/g))if(!p.startsWith('https://')&&!p.startsWith('#'))checkPath(p)
  }
  execFileSync('python3',['-c',[
    'from pathlib import Path',
    'from zipfile import ZipFile',
    'with ZipFile("design/riemann-channel-html.zip") as z:',
    '    for f in map(Path, ["index.html","paper/paper.html","summary/summary.html"]):',
    '        assert z.read(f.name) == f.read_bytes()'
  ].join('\n')])
  assert.deepEqual(errors,[])
  console.log('All checks passed')
}finally{
  await browser.close()
}
