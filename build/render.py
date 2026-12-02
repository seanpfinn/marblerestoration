import asyncio,sys,subprocess,os
sys.path.insert(0,'.')
from harness import FONTCSS
from playwright.async_api import async_playwright
OG='/root/marble-restoration/og/'
MODE=sys.argv[1]
async def r():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1200,'height':630})
    async def fonts(route): await route.fulfill(status=200,content_type='text/css',body=FONTCSS)
    await pg.route('**/fonts.googleapis.com/**',fonts)
    await pg.goto('file://'+OG+'og-video.html'); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
    if MODE=='keys':
        for t in [0.6,1.3,3.1,4.6,6.4,8.0]:
            await pg.evaluate(f"render({t})"); await pg.screenshot(path=f'og-{t}.png')
    else:
        tmp=OG+'og-video.tmp.mp4'
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','60','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',tmp],stdin=subprocess.PIPE)
        for i in range(481):
            await pg.evaluate(f"render({i/60})")
            ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
        ff.stdin.close(); rc=ff.wait()
        if rc==0: os.replace(tmp,OG+'og-video.mp4')
        await pg.screenshot(path=OG+'og-image.jpg',type='jpeg',quality=90)
        print('rc',rc)
    await b.close()
asyncio.run(r())
