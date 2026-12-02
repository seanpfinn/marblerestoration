import asyncio,sys,json
from playwright.async_api import async_playwright
sys.path.insert(0,'.')
from harness import setup
URL='file:///root/marble-restoration/index.html'
AXE=open('../node_modules/axe-core/axe.min.js').read()
async def page(b,w,h,rm=False):
    ctx=await b.new_context(viewport={'width':w,'height':h},reduced_motion='reduce' if rm else 'no-preference')
    pg=await ctx.new_page(); pg.errs=[]; pg.on('pageerror',lambda e:pg.errs.append(str(e)))
    await setup(pg); await pg.goto(URL); await pg.wait_for_timeout(3800 if not rm else 800)
    await pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    await pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')")
    return pg
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for w,h in [(1440,900),(390,844)]:
        pg=await page(b,w,h)
        await pg.add_script_tag(content=AXE)
        r=await pg.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21aa','wcag22aa','best-practice']}).then(r=>r.violations.map(v=>({id:v.id,n:v.nodes.length,t:v.nodes.slice(0,3).map(n=>n.target.join(' ')+' '+JSON.stringify((n.any[0]||{}).data||'').slice(0,90))})))")
        print('AXE',w,json.dumps(r,indent=0)[:2500])
        # target sizes
        small=await pg.evaluate("""[...document.querySelectorAll('a,button,input,select,textarea,summary')].filter(e=>{const r=e.getBoundingClientRect();if(!r.width||getComputedStyle(e).visibility=='hidden')return false;if(e.closest('p,li.honest,.lede,.pay,.form-foot p,.work-foot p'))return false;if(e.classList.contains('ba-r'))return false;return r.width<24||r.height<24}).map(e=>e.tagName+'.'+e.className+' '+e.textContent.trim().slice(0,20)+' '+Math.round(e.getBoundingClientRect().width)+'x'+Math.round(e.getBoundingClientRect().height))""")
        print('SMALL',w,small)
        types=await pg.evaluate("""(()=>{const m={};const tw=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=tw.nextNode()){if(!n.textContent.trim())continue;const e=n.parentElement;if(e.closest('svg,script,style,.sr,[aria-hidden=true]'))continue;const s=getComputedStyle(e);if(s.display=='none'||e.offsetParent===null&&s.position!='fixed')continue;const fs=parseFloat(s.fontSize);const lh=s.lineHeight=='normal'?'n':(parseFloat(s.lineHeight)/fs).toFixed(2);const ls=s.letterSpacing=='normal'?0:(parseFloat(s.letterSpacing)/fs).toFixed(3);const k=s.fontFamily.split(',')[0]+' '+s.fontWeight+' '+fs+'px lh'+lh+' ls'+ls;m[k]=(m[k]||0)+1}return Object.entries(m).sort((a,b)=>parseFloat(a[0].split(' ').find(x=>x.endsWith('px')))-0)})()""")
        if w==390: print('TYPES',[t for t in types if float([x for x in t[0].split() if x.endswith('px')][0][:-2])<14 or 'lhn' in t[0]])
        await pg.close()
    # tab bar tests
    for rm in [False,True]:
        pg=await page(b,390,844,rm)
        res=[]
        for sel in ['#top','#fixes','#work','#eugene','#ladder','footer']:
            await pg.evaluate(f"document.querySelector('{sel}').scrollIntoView({{block:'start'}});window.scrollBy(0,40)"); await pg.wait_for_timeout(250)
            st=await pg.evaluate("(()=>{const t=document.querySelector('#tbar');const r=t.getBoundingClientRect();return [getComputedStyle(t).transform,Math.round(r.bottom),[...document.querySelectorAll('.tb-i.on')].map(a=>a.textContent.trim())]})()")
            res.append((sel,st))
        print('TBAR rm' if rm else 'TBAR',res, pg.errs)
        await pg.close()
    pg=await page(b,1440,900)
    print('TBAR desktop display',await pg.evaluate("getComputedStyle(document.querySelector('#tbar')).display"))
    # keyboard tabs
    await pg.focus('#tab-crack'); await pg.keyboard.press('ArrowDown'); a=await pg.evaluate("document.activeElement.id+' '+!document.querySelector('#p-dull').hidden")
    await pg.keyboard.press('End'); b2=await pg.evaluate("document.activeElement.id"); await pg.keyboard.press('Home'); c=await pg.evaluate("document.activeElement.id")
    print('TABS',a,b2,c)
    # skip link first tab
    await pg.evaluate("window.scrollTo(0,0);document.activeElement.blur()"); await pg.keyboard.press('Tab'); print('FIRST TAB',await pg.evaluate("document.activeElement.className"))
    # layout stability of fix stage and ladder readout
    for w,h in [(1440,900),(390,844),(360,740)]:
        pg2=await page(b,w,h); out=[]
        for tid in ['crack','dull','stain','chip','coat','cut','sink','floor']:
            await pg2.evaluate(f"document.querySelector('#tab-{tid}').click()"); await pg2.wait_for_timeout(50)
            out.append(await pg2.evaluate("Math.round(document.querySelector('#fixStage').getBoundingClientRect().height)+'/'+Math.round(document.querySelector('#work').getBoundingClientRect().top+scrollY)"))
        lad=[]
        for i in range(5):
            await pg2.evaluate(f"document.querySelectorAll('#ladSteps button')[{i}].click()"); await pg2.wait_for_timeout(50)
            lad.append(await pg2.evaluate("Math.round(document.querySelector('#ladOut').getBoundingClientRect().height)+'/'+Math.round(document.querySelector('#faq').getBoundingClientRect().top+scrollY)"))
        print('STABLE',w,len(set(out))==1,set(out),len(set(lad))==1,set(lad))
        await pg2.close()
    await b.close()
asyncio.run(run())
