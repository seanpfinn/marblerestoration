import sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
S=sys.argv[1]
def outline(text, wght, x0, x1, base, cap):
    f=TTFont(f'{S}/fonts/Arimo%5Bwght%5D.ttf'); f=instantiateVariableFont(f,{'wght':wght})
    gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm
    capH=f['OS/2'].sCapHeight; sc=cap/capH
    adv=sum(f['hmtx'][cmap[ord(c)]][0] for c in text)
    # horizontal scale to fit width
    sx=(x1-x0)/(adv*sc)
    pen=SVGPathPen(gs); x=0
    for c in text:
        g=cmap[ord(c)]
        tp=TransformPen(pen,(sc*sx,0,0,-sc,x0+x*sc*sx,base)); gs[g].draw(tp); x+=f['hmtx'][g][0]
    return pen.getCommands()
abc=outline('ABC STONE',700,108,792,706,96)
inc=outline('INCORPORATED',400,98,802,880,74)
bars=[(75,420,128),(155,230,297),(318,312,372),(398,108,515),(537,245,590),(614,183,737),(760,316,815)]
br=''.join(f'<rect x="{a}" y="{y}" width="{b-a}" height="{600-y}"/>' for a,y,b in bars)
sym=f'''<symbol id="brand-logo" viewBox="60 20 770 880"><clipPath id="lgc"><path d="M60 20H830V548Q420 433 60 548Z"/></clipPath><clipPath id="lgs"><rect x="75" y="30" width="740" height="600"/></clipPath><g clip-path="url(#lgc)"><rect x="75" y="30" width="740" height="520" fill="var(--lg-sky,#B1CCD5)"/><g clip-path="url(#lgs)" fill="var(--lg-bar,#6F6F6F)" stroke="var(--lg-gap,#fff)" stroke-width="22" paint-order="stroke">{br}</g></g><path d="M75 568Q420 452 815 528V752Q815 765 802 765H88Q75 765 75 752Z" fill="var(--lg-blue,#0161C9)"/><path d="{abc}" fill="var(--lg-word,#fff)"/><path d="{inc}" fill="var(--lg-inc,#6F6F6F)"/></symbol>'''
mono=f'''<symbol id="brand-mark" viewBox="60 20 770 760"><clipPath id="mkc"><path d="M60 20H830V548Q420 433 60 548Z"/></clipPath><clipPath id="mks"><rect x="75" y="30" width="740" height="600"/></clipPath><g clip-path="url(#mkc)"><g clip-path="url(#mks)" fill="var(--mk-bar,#fff)">{br}</g></g><path d="M75 568Q420 452 815 528V752Q815 765 802 765H88Q75 765 75 752Z" fill="var(--mk-blue,#0161C9)"/></symbol>'''
open(f'{S}/build/logo-symbol.svg','w').write(sym)
open(f'{S}/build/mark-symbol.svg','w').write(mono)
open(f'{S}/build/logo.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="60 20 770 880" width="770" height="880">{sym.replace("<symbol id=\"brand-logo\" viewBox=\"60 20 770 880\">","").replace("</symbol>","")}</svg>')
print(len(sym))
