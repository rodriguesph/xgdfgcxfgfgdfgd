import sys;sys.path.insert(0,'/tmp/claude-0/s/444296132617/scratchpad/w')
from marks import text,ell,svg
from shapely.geometry import Polygon,LineString,box,Point
from shapely.ops import unary_union
import math
K='#b98552'
def P(q):
    q=[q] if q.geom_type=='Polygon' else [g for g in q.geoms if g.geom_type=='Polygon'];o=''
    for g in q:
        for r in[g.exterior,*g.interiors]:o+='M'+'L'.join(f'{a:.2f} {b:.2f}' for a,b in r.coords[:-1])+'Z'
    return o
def arc(cx,cy,r,a0,a1,n=90):  # degrees, y up
    return[(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cy-r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def L(p,w,cap='flat',j='mitre'):return LineString(p).buffer(w/2,cap_style=cap,join_style=j,quad_segs=24)
# each symbol: list of (kind ink/wood, geometry)  + centerlines for the drawing animation
def broto():
    w=11;x=100;cy=60;r=42
    base=126
    left=bez((x-r-0,cy+r),(x-18,cy+r),(x,cy+r+6),(x,base+4))
    g=arc(x-r,cy,r,44,270)+left[1:]
    bar=[(x-30,cy+4),(x,cy+4)]
    right=[(2*x-a,b) for a,b in left]
    p=[(x,190),(x,cy)]+arc(x+r,cy,r,180,-90)+right[1:]
    return [('ink',unary_union([L(g,w),L(p,w),L(bar,w)]))],[('ink',p,w),('ink',g,w),('ink',bar,w)]
def taper(pts,wmax,a=.12,b=.12,wmin=.8):
    ls=LineString(pts);n=80;l=[];r=[]
    for i in range(n+1):
        t=i/n;q=ls.interpolate(t,normalized=True);q0=ls.interpolate(max(0,t-.01),normalized=True);q1=ls.interpolate(min(1,t+.01),normalized=True)
        dx,dy=q1.x-q0.x,q1.y-q0.y;d=math.hypot(dx,dy) or 1
        h=(wmin+(wmax-wmin)*math.sin(math.pi*t)**.75 if 0<t<1 else wmin)/2
        l.append((q.x-dy/d*h,q.y+dx/d*h));r.append((q.x+dy/d*h,q.y-dx/d*h))
    return Polygon(l+r[::-1]).buffer(0)
def contorno():
    A=path(((86,8),(88,30),(88,42),(66,50)),((66,50),(40,58),(30,74),(28,104)),((28,104),(27,122),(23,134),(16,148)))
    B=path(((117,4),(115,26),(116,37),(138,44)),((138,44),(166,52),(175,70),(175,100)),((175,100),(175,118),(180,132),(188,144)))
    Cc=path(((54,88),(58,112),(74,120),(68,142)),((68,142),(64,160),(46,168),(45,194)))
    D=path(((150,84),(147,108),(131,118),(136,140)),((136,140),(140,158),(158,166),(159,190)))
    M=path(((104,58),(114,88),(94,112),(100,142)),((100,142),(102,154),(104,164),(102,180)))
    q=[('ink',A,8.5),('ink',B,8.5),('ink',Cc,9),('ink',D,9),('wood',M,8)]
    return [('ink',unary_union([taper(l,w) for c,l,w in q[:4]])),('wood',taper(M,8))],q
def abraco():
    w=11.5;c=100;R=82;yb=106
    a=math.degrees(math.asin((c-yb)/R)) # angle where bar meets ring
    r=27
    ring=arc(c,c,R,40,360+a)
    x0=84
    p=ring+[(x0+r,yb)]+[(x0,yb)]
    bowl=[(x0,152),(x0,yb-2*r)]+[(x0+r-2,yb-2*r)]+arc(x0+r-2,yb-r,r,90,-90)
    cln=lambda q:max((lambda z:z.geoms if hasattr(z,'geoms') else [z])(q.buffer(-.15,join_style='mitre').buffer(.15,join_style='mitre')),key=lambda z:z.area).simplify(.01)
    ink=cln(L(p,w).difference(box(0+x0-w,yb-w,x0+w/2,yb+w)));return [('ink',ink),('wood',cln(L(bowl,w).difference(box(x0+w/2,yb-w/2,200,yb+w/2))))],[('ink',p,w),('wood',bowl,w)]
def postura():
    sx=lambda y:104-13*math.sin((y-100)/96*math.pi)
    ys=[4+192*i/160 for i in range(161)]
    hw=lambda y:1.2+6.6*abs(math.sin(math.pi*(y-4)/192))**.9
    stem=Polygon([(sx(y)-hw(y),y) for y in ys]+[(sx(y)+hw(y),y) for y in reversed(ys)])
    gap=stem.buffer(4.5)
    Lf=Polygon([(-50,-50)]+[(sx(y),y) for y in ys]+[(-50,250)]);Rt=Polygon([(300,-50)]+[(sx(y),y) for y in ys]+[(300,250)])
    G=ell(66,112,62,62).difference(ell(75,112,50,56.5)).intersection(Lf).difference(box(88,30,200,108))
    bar=box(72,106,sx(107),112)
    Pp=ell(120,72,66,52).difference(ell(109,72,59,46.5)).intersection(Rt)
    return [('ink',unary_union([G,bar,Pp]).difference(stem).difference(gap.intersection(Rt))),('wood',stem)],None
def bez(p0,p1,p2,p3,n=30):return[tuple((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d for a,b,c,d in zip(p0,p1,p2,p3)) for t in[i/n for i in range(n+1)]]
def path(*seg):
    o=[]
    for s in seg:o+=bez(*s)
    return o
SY={'broto':broto(),'postura':postura(),'contorno':contorno(),'abraco':abraco()}
def sym(k):return ''.join(f'<path d="{P(g)}" fill="{"currentColor" if c=="ink" else K}" fill-rule="evenodd"/>' for c,g in SY[k][0])
if __name__=='__main__':
    F={'broto':[('urb.ttf',500,'Gabriela Pazinato',1),('outf.ttf',300,'Gabriela Pazinato',.5),('jost.ttf',400,'Gabriela Pazinato',.5)],
     'postura':[('mar.ttf',None,'GABRIELA PAZINATO',6),('tenor.ttf',None,'GABRIELA PAZINATO',6),('bod.ttf',400,'Gabriela Pazinato',0)],
     'contorno':[('corm.ttf',500,'Gabriela Pazinato',0),('fra.ttf',300,'Gabriela Pazinato',0),('ital.ttf',None,'Gabriela Pazinato',0)],
     'abraco':[('tenor.ttf',None,'Gabriela Pazinato',.5),('jost.ttf',400,'GABRIELA PAZINATO',7),('mar.ttf',None,'Gabriela Pazinato',.5)]}
    h='<body style="margin:0;display:grid;grid-template-columns:repeat(4,1fr)">'
    for k in SY:
        b=''.join(f'<path d="{text(f,n,40,250,260+i*55,t,w,"m")[0]}" fill="currentColor"/>' for i,(f,w,n,t) in enumerate(F[k]))
        h+=f'<div style="background:#f3f2ee;color:#141311">{svg(500,400,f"""<g transform="translate(150 10)">{sym(k)}</g>{b}""")}</div>'
    for k in SY:h+=f'<div style="background:#141311;color:#f3f2ee;padding:20px">{svg(200,200,sym(k),"width=290")}{svg(200,200,sym(k),"width=40")}</div>'
    open('/tmp/claude-0/s/444296132617/scratchpad/w/t.html','w').write(h)
