import asyncio,sys,json
from playwright.async_api import async_playwright
sys.path.insert(0,'.')
from harness import setup
URL='file:///root/marble-restoration/index.html'
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for w,h,name in [(1440,900,'d'),(390,844,'m'),(360,740,'s')]:
      pg=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=1)
      errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
      await setup(pg); await pg.goto(URL); await pg.wait_for_timeout(4500)
      fl=await pg.evaluate("[...document.fonts].filter(f=>f.status=='loaded').map(f=>f.family+f.weight+f.style).join(',')")
      sw=await pg.evaluate("document.documentElement.scrollWidth")
      over=await pg.evaluate(f"[...document.querySelectorAll('body *')].filter(e=>{{const r=e.getBoundingClientRect();return r.right>{w}+1&&r.width>0&&!e.closest('.proj-grid,.chips,.fix-tabs,svg')}}).slice(0,8).map(e=>e.tagName+'.'+e.className+' '+Math.round(e.getBoundingClientRect().right))")
      print(name,'errs',errs,'sw',sw,'over',over); 
      if name=='d': print('fonts',fl)
      await pg.screenshot(path=f'hero-{name}.png')
      await pg.add_style_tag(content='html{scroll-behavior:auto}')
      await pg.evaluate("window.scrollTo(0,document.body.scrollHeight)"); await pg.wait_for_timeout(2000)
      await pg.evaluate("window.scrollTo(0,0)"); await pg.wait_for_timeout(300)
      await pg.screenshot(path=f'full-{name}.png',full_page=True)
      print(name,'height',await pg.evaluate("document.documentElement.scrollHeight"))
      await pg.close()
    await b.close()
asyncio.run(run())
