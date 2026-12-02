import base64,os,asyncio
S=os.path.dirname(os.path.abspath(__file__))+'/..'
F=S+'/fonts/'
def ff(fam,file,w,st='normal'):
    return f"@font-face{{font-family:'{fam}';src:url(data:font/ttf;base64,{base64.b64encode(open(F+file,'rb').read()).decode()}) format('truetype');font-weight:{w};font-style:{st}}}"
FONTCSS=''.join([ff('Spectral','Spectral-Medium.ttf',500),ff('Spectral','Spectral-SemiBold.ttf',600),ff('Spectral','Spectral-MediumItalic.ttf',500,'italic'),ff('Spectral','Spectral-SemiBoldItalic.ttf',600,'italic'),ff('Barlow','Barlow-Regular.ttf',400),ff('Barlow','Barlow-Medium.ttf',500),ff('Barlow','Barlow-SemiBold.ttf',600),ff('Barlow Semi Condensed','BarlowSemiCondensed-SemiBold.ttf',600)])
STAND={'mangiarotti':S+'/src/mangiarotti.png','vanity':S+'/src/vanity.png','octagon':S+'/src/octagon.png'}
order=[STAND['mangiarotti'],STAND['vanity'],STAND['octagon']]
async def setup(page):
    async def fonts(route): await route.fulfill(status=200,content_type='text/css',body=FONTCSS)
    await page.route('**/fonts.googleapis.com/**',fonts)
    await page.route('**/fonts.gstatic.com/**',lambda r: r.abort())
    async def img(route):
        u=route.request.url
        f=STAND['mangiarotti'] if 'mangiarotti' in u else STAND['vanity'] if 'vanity' in u else STAND['octagon'] if 'octagonal' in u else order[hash(u)%3]
        await route.fulfill(status=200,content_type='image/png',body=open(f,'rb').read())
    await page.route('**/www.marblerestoration.us/images/**',img)
