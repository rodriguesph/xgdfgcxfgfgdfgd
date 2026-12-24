import sys,json;sys.path.insert(0,'/tmp/claude-0/s/444296132617/scratchpad/w')
from l2 import *
import uharfbuzz as hb
from post2 import post
from shapely.affinity import translate as _t
_f=lambda g:_t(g,11,0)
PK=dict(A=16,ptop=22,pbot=112,gcy=122,gr=60,gx=62,barx=66,cut=(82,94))
OLDP=SY['postura'][0]
SY['postura']=([(c,_f(g)) for c,g in post(**PK,thin=7,thick=16)],None)
SMALLP=[(c,_f(g)) for c,g in post(**PK,thin=10.5,thick=19,sw=10,tip=4)]
from shapely.affinity import translate,scale
F='/tmp/claude-0/s/444296132617/scratchpad/fonts/'
def tgeo(font,s,size,x,y,track=0,wght=None,mid=False):
    face=hb.Face(hb.Blob.from_file_path(F+font));f=hb.Font(face)
    if wght:f.set_variations({'wght':wght})
    k=size/face.upem;b=hb.Buffer();b.add_str(s);b.guess_segment_properties();hb.shape(f,b,{'liga':False})
    w=sum(p.x_advance for p in b.glyph_positions)*k+track*(len(s)-1);cx=x-(w/2 if mid else 0);gl=[]
    for g,p in zip(b.glyph_infos,b.glyph_positions):
        R=[];df=hb.DrawFuncs()
        df.set_move_to_func(lambda X,Y,d:R.append([(X,Y)]));df.set_line_to_func(lambda X,Y,d:R[-1].append((X,Y)))
        def q(a,c,X,Y,d):
            x0,y0=R[-1][-1]
            for i in range(1,11):t=i/10;R[-1].append(((1-t)**2*x0+2*t*(1-t)*a+t*t*X,(1-t)**2*y0+2*t*(1-t)*c+t*t*Y))
        df.set_quadratic_to_func(q);df.set_cubic_to_func(lambda a,c,e,h,X,Y,d:R[-1].extend(bez(R[-1][-1],(a,c),(e,h),(X,Y),12)[1:]));df.set_close_path_func(lambda d:None)
        f.draw_glyph(g.codepoint,df,None)
        area=lambda r:sum(r[i-1][0]*r[i][1]-r[i][0]*r[i-1][1] for i in range(len(r)))/2
        if R:
            sg=1 if area(max(R,key=lambda r:abs(area(r))))>0 else -1
            u=unary_union([Polygon(r).buffer(0) for r in R if len(r)>2 and area(r)*sg>0]);h=[Polygon(r).buffer(0) for r in R if len(r)>2 and area(r)*sg<0]
            if h:u=u.difference(unary_union(h))
            gl.append(Polygon([]) if u.is_empty else translate(scale(u,k,-k,origin=(0,0)),cx,y))
        cx+=p.x_advance*k+track
    return gl,w
ST={'abraco':('tenor.ttf',None,'Gabriela Pazinato',58,.5,'Fisioterapeuta osteopata',23,1.2,'tenor.ttf',None),
'contorno':('fra.ttf',300,'Gabriela Pazinato',58,0,'Fisioterapeuta osteopata',22,1.2,'fig.ttf',400),
'postura':('mar.ttf',None,'GABRIELA PAZINATO',46,7,'FISIOTERAPEUTA OSTEOPATA',21.5,4.2,'mar.ttf',None),
'broto':('urb.ttf',500,'Gabriela Pazinato',58,.5,'Fisioterapeuta osteopata',23,1.4,'urb.ttf',500)}
OR=['abraco','contorno','postura','broto']
def lay(k,kind):
    f,wg,n,s,t,sb,s2,t2,f2,wg2=ST[k];S=SY[k][0]
    if kind=='sym':return 200,200,[(c,g) for c,g in S],[]
    if kind=='v':
        a,w=tgeo(f,n,s,310,292,t,wg,True);b,_=tgeo(f2,sb,s2,310,335,t2,wg2,True)
        return 620,350,[(c,translate(g,210,8)) for c,g in S],a+b
    a,w=tgeo(f,n,s,232,98,t,wg);b,w2=tgeo(f2,sb,s2,234,142,t2,wg2)
    return 240+w,200,[(c,g) for c,g in S],a+b
def body(k,kind,K='#b98552'):
    w,h,S,T=lay(k,kind)
    return w,h,''.join(f'<path d="{P(g)}" fill="{"currentColor" if c=="ink" else K}" fill-rule="evenodd"/>' for c,g in S)+(f'<path d="{P(unary_union(T))}" fill="currentColor" fill-rule="evenodd"/>' if T else '')
if __name__=='__main__':
    out={}
    for k in OR:
        for kd in('sym','v','h'):
            w,h,S,T=lay(k,kd);U=S+([('ink',unary_union(T))] if T else [])
            out[k+kd]=dict(w=w,h=h,parts=[dict(c=c,rings=[[ (round(x,2),round(h-y,2)) for x,y in r.coords[:-1]] for q in(g.geoms if hasattr(g,'geoms') else [g]) if q.geom_type=='Polygon' for r in[q.exterior,*q.interiors]]) for c,g in U])
    json.dump(out,open('/tmp/claude-0/s/444296132617/scratchpad/w/geo.json','w'))
    h='<body style="margin:0;display:grid;grid-template-columns:repeat(4,1fr);background:#f3f2ee;color:#141311">'
    for kd in'vh':
        for k in OR:w,hh,b=body(k,kd);h+=f'<div style="padding:16px">{svg(round(w),hh,b)}</div>'
    open('/tmp/claude-0/s/444296132617/scratchpad/w/t.html','w').write(h)
