from shapely.geometry import Polygon,box
import math, uharfbuzz as hb
from fontTools.ttLib import TTFont
F='/tmp/claude-0/s/444296132617/scratchpad/fonts/'
def text(font,s,size,x,y,track=0,wght=None,anchor='l'):
    """outline text; returns (path d, width)"""
    face=hb.Face(hb.Blob.from_file_path(F+font)); f=hb.Font(face)
    if wght: f.set_variations({'wght':wght})
    k=size/face.upem; b=hb.Buffer(); b.add_str(s); b.guess_segment_properties()
    hb.shape(f,b,{'liga':False})
    w=sum(p.x_advance for p in b.glyph_positions)*k+track*(len(s)-1)
    cx=x-(w/2 if anchor=='m' else 0); out=[]
    df=hb.DrawFuncs(); P=lambda a,b_:f'{cx+a*k:.2f} {y-b_*k:.2f}'
    df.set_move_to_func(lambda X,Y,d:out.append('M'+P(X,Y)))
    df.set_line_to_func(lambda X,Y,d:out.append('L'+P(X,Y)))
    df.set_quadratic_to_func(lambda a,b_,X,Y,d:out.append('Q'+P(a,b_)+' '+P(X,Y)))
    df.set_cubic_to_func(lambda a,b_,c,e,X,Y,d:out.append('C'+P(a,b_)+' '+P(c,e)+' '+P(X,Y)))
    df.set_close_path_func(lambda d:out.append('Z'))
    for g,p in zip(b.glyph_infos,b.glyph_positions):
        f.draw_glyph(g.codepoint,df,None); cx+=p.x_advance*k+track
    return ''.join(out),w
# --- symbols, each inside 200x200, ink=currentColor, accent=var
def A():
    r=43;cx,cy=52,76;j=cx+r;a=math.radians(48)
    x,y=cx+r*math.cos(a),cy-r*math.sin(a)
    d=f'M{x:.2f} {y:.2f}A{r} {r} 0 1 0 {j} {cy}M{cx+4} {cy}H{j}V172M{j} {cy}A{r} {r} 0 1 1 {j+2*r} {cy}A{r} {r} 0 1 1 {j} {cy}'
    return f'<path transform="translate(5 0)" d="{d}" fill="none" stroke="currentColor" stroke-width="10.5" stroke-linecap="round" stroke-linejoin="round"/>'
def Bm(xs=(-76,-53,-31,-11,11,31,53,76),sw=7.5,dot=11,am=17):
    R=94;ky=88;o=''
    for x0 in xs:
        h=math.sqrt(R*R-x0*x0);pts=[]
        for i in range(41):
            y=100-h+2*h*i/40;t=(y-ky)/34
            push=(1 if x0>0 else -1)*am*math.exp(-t*t)*math.exp(-(abs(x0)-11)/34)
            env=1-((y-100)/h)**2
            sway=9*math.sin((y-100)/R*math.pi)*env
            pts.append((100+x0+push+sway,y))
        d=f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
        for i in range(len(pts)-1):
            p0=pts[max(i-1,0)];p1=pts[i];p2=pts[i+1];p3=pts[min(i+2,len(pts)-1)]
            d+='C%.1f %.1f %.1f %.1f %.1f %.1f'%(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,*p2)
        o+=f'<path d="{d}"/>'
    dx=100+9*math.sin((ky-100)/R*math.pi)
    return f'<g fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round">{o}</g><circle cx="{dx:.1f}" cy="{ky}" r="{dot}" fill="var(--k,#b98552)"/>'
def ell(cx,cy,rx,ry):
    return Polygon([(cx+rx*math.cos(2*math.pi*i/240),cy+ry*math.sin(2*math.pi*i/240)) for i in range(240)])
def C():
    sx=lambda y:104-11*math.sin((y-100)/92*math.pi)
    ys=[6+188*i/120 for i in range(121)]
    hw=lambda y:.8+5.6*abs(math.sin(math.pi*(y-6)/188))**.8
    stem=Polygon([(sx(y)-hw(y),y) for y in ys]+[(sx(y)+hw(y),y) for y in reversed(ys)])
    L=Polygon([(-50,-50)]+[(sx(y),y) for y in[-50]+ys+[250] if 0<=y<=200]+[(-50,250)])
    R=Polygon([(300,-50)]+[(sx(y),y) for y in ys]+[(300,250)])
    G=ell(70,104,64,64).difference(ell(77,104,56,61))
    G=G.intersection(L).difference(box(92,30,200,104))
    G=G.union(box(76,102,sx(104),105.5))
    P=ell(118,70,66,50).difference(ell(110,70,59,47)).intersection(R)
    def path(q):
        q=[q] if q.geom_type=='Polygon' else q.geoms;o=''
        for g in q:
            for r in[g.exterior,*g.interiors]:o+='M'+'L'.join(f'{a:.2f} {b:.2f}' for a,b in r.coords[:-1])+'Z'
        return o
    return f'<g transform="translate(5 0)"><path d="{path(G.union(P))}" fill="currentColor" fill-rule="evenodd"/><path d="{path(stem)}" fill="var(--k,#b98552)"/></g>'
SYM={'a':A(),'b':Bm(),'c':C()}
SMALL=dict(SYM,b=Bm((-70,-41,-13,13,41,70),12,15,20))
SPEC={'a':('urb.ttf',500,1,'Gabriela Pazinato','urb.ttf',500),
      'b':('mar.ttf',None,.5,'Gabriela Pazinato','fig.ttf',400),
      'c':('gil.ttf',None,.3,'Gabriela Pazinato','fig.ttf',400)}
SUB='Fisioterapeuta osteopata'
def lock(k,layout):
    f,w,t,n,f2,w2=SPEC[k]
    if layout=='v':
        n1,a=text(f,n,56,300,292,t,w,'m'); s1,_=text(f2,SUB,23,300,336,1.6,w2,'m')
        return 600,360,f'<g transform="translate(205 20) scale(.95)">{SYM[k]}</g><path d="{n1}{s1}" fill="currentColor"/>'
    n1,a=text(f,n,60,205,98,t,w); s1,b=text(f2,SUB,25,207,142,1.6,w2)
    return round(215+a),180,f'<g transform="translate(5 5) scale(.85)">{SYM[k]}</g><path d="{n1}{s1}" fill="currentColor"/>'
def svg(w,h,body,extra=''):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" {extra}>{body}</svg>'
