import sys;sys.path.insert(0,'/tmp/claude-0/s/444296132617/scratchpad/w')
from l2 import *
def post(A=18,sw=7.5,tip=1.6,ptop=16,pbot=112,px=122,prx=54,thick=17,thin=6.5,barx=62,gx=60,gcy=130,gr=57,cut=(80,92),tap=0,gap=0):
    sx=lambda y:102-A*math.sin((y-98)/98*math.pi);ys=[2+196*i/200 for i in range(201)]
    hw=lambda y:tip/2+(sw-tip/2)*max(0,math.sin(math.pi*(y-2)/196))**.8
    stem=Polygon([(sx(y)-hw(y),y) for y in ys]+[(sx(y)+hw(y),y) for y in reversed(ys)])
    Lf=Polygon([(-80,2)]+[(sx(y),y) for y in ys]+[(-80,198)]);Rt=Polygon([(300,2)]+[(sx(y),y) for y in ys]+[(300,198)])
    pc=(ptop+pbot)/2;pr=(pbot-ptop)/2
    out=unary_union([ell(px,pc,prx,pr).intersection(box(px,-9,400,400)),box(0,ptop,px+.1,pbot)])
    inn=unary_union([ell(px,pc,prx-thick,pr-thin).intersection(box(px,-9,400,400)),box(-9,ptop+thin,px+.1,pbot-thin)])
    Pp=out.difference(inn).intersection(Rt)
    bar=Polygon([(barx,pbot-thin-tap),(sx(pbot)+2,pbot-thin),(sx(pbot)+2,pbot),(barx,pbot+tap)]).difference(Rt)
    G=ell(gx,gcy,gr,gr).difference(ell(gx+(thick-thin)*.55,gcy,gr-(thick+thin)/2,gr-thin)).intersection(Lf)
    yt=pbot-thin-1;G=G.difference(Polygon([(cut[0],yt),(cut[1],-50),(300,-50),(300,yt)]))
    ink=unary_union([G,bar,Pp]).difference(stem.buffer(gap) if gap else stem)
    ink=unary_union([g for g in (ink.geoms if hasattr(ink,'geoms') else [ink]) if g.area>25])
    return [('ink',ink),('wood',stem)]
if __name__=='__main__':
    V=[SY['postura'][0],post(),post(gap=2.6),post(A=20,ptop=14,pbot=108,gcy=132,gr=58,gx=58,barx=56,px=126,prx=52,cut=(76,92)),post(A=16,ptop=22,pbot=112,gcy=122,gr=60,gx=62,barx=66,cut=(82,94),thin=7,thick=16),post(A=20,ptop=12,pbot=110,gcy=128,gr=62,gx=54,barx=54,px=122,prx=60,cut=(74,92),thick=20,thin=6.5,sw=8.5)]
    h='<body style="margin:0;display:grid;grid-template-columns:repeat(6,1fr)">'
    for bg,fg,m in(('#f3f2ee','#141311',0),('#141311','#f3f2ee',0),('#141311','#b98552',1)):
        for v in V:
            q=''.join(f'<path d="{P(g)}" fill="{fg if c=="ink" or m else K}" fill-rule="evenodd"/>' for c,g in v)
            h+=f'<div style="background:{bg};padding:24px">{svg(200,200,q,"width=220 style=overflow:visible")}{svg(200,200,q,"width=30 style=overflow:visible")}</div>'
    open('/tmp/claude-0/s/444296132617/scratchpad/w/t.html','w').write(h)
