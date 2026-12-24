from PIL import Image, ImageDraw, ImageFont, ImageFilter
BI='/usr/share/fonts/truetype/dejavu/DejaVuSerif-BoldItalic.ttf'; B='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def fit(d, txt, f, sz, maxw=1000):
    while d.textlength(txt, font=ImageFont.truetype(f, sz)) > maxw: sz -= 2
    return sz
def make(path, part, sub=None):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    tsz=min(fit(d,"The Town Mouse",BI,92), fit(d,"and the Country Mouse",BI,92))
    items=[("The Town Mouse",BI,tsz,360,(246,232,190)),("and the Country Mouse",BI,tsz,470,(246,232,190)),("Tales from the Olive Tree",B,40,545,(201,210,160)),
           (f"Part {part} of 2",B,58,1470,(246,232,190))]
    if sub: items.append((sub,B,40,1555,(225,222,215)))
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ds=ImageDraw.Draw(sh)
    for txt,f,sz,y,col in items:
        fnt=ImageFont.truetype(f,sz); w=d.textlength(txt,font=fnt)
        ds.text((540-w/2+4,y+4),txt,font=fnt,fill=(0,0,0,200),anchor='ls')
        d.text((540-w/2,y),txt,font=fnt,fill=col+(255,),anchor='ls')
    sh=sh.filter(ImageFilter.GaussianBlur(3)); out=Image.alpha_composite(sh,im); out.save(path); print(path, tsz)
make('out/ov1.png',1,'Part 2 on my page'); make('out/ov2.png',2)
