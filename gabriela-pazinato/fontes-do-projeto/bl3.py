import bpy,json,math,sys,random,time
from mathutils import Vector
S='/tmp/claude-0/s/444296132617/scratchpad/'
G=json.load(open(S+'w/geo.json'))
def lin(h,a=1):
    c=[int(h[i:i+2],16)/255 for i in(1,3,5)];return[(x/12.92 if x<.04045 else((x+.055)/1.055)**2.4) for x in c]+[a]
INK,WHITE,WOOD,GREEN='#141311','#f3f2ee','#b98552','#2c4635'
def mat(n,col,rough=.5,metal=0,em=0,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=lin(col);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if em:b.inputs['Emission Color'].default_value=lin(col);b.inputs['Emission Strength'].default_value=em
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return m
def N(m,t,**k):
    n=m.node_tree.nodes.new(t)
    for a,v in k.items():setattr(n,a,v)
    return n
def bump(m,h,s=.2,d=.01):
    b=N(m,'ShaderNodeBump');b.inputs['Strength'].default_value=s;b.inputs['Distance'].default_value=d
    m.node_tree.links.new(h,b.inputs['Height']);m.node_tree.links.new(b.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Normal']);return b
def noisy(m,scale=60,s=.15,d=.003):
    n=N(m,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=6
    c=N(m,'ShaderNodeTexCoord');m.node_tree.links.new(c.outputs['Object'],n.inputs['Vector']);bump(m,n.outputs[0],s,d);return m
def wood(n,c1,c2,axis='Z',sc=1,rough=.42):
    m=mat(n,c1,rough);l=m.node_tree.links;c=N(m,'ShaderNodeTexCoord');mp=N(m,'ShaderNodeMapping')
    mp.inputs['Scale'].default_value=[(1.2 if a==axis else 16)*sc for a in'XYZ']
    oi=N(m,'ShaderNodeObjectInfo');v=N(m,'ShaderNodeVectorMath',operation='ADD');mu=N(m,'ShaderNodeVectorMath',operation='SCALE');mu.inputs['Scale'].default_value=1
    cb=N(m,'ShaderNodeCombineXYZ');mm=N(m,'ShaderNodeMath',operation='MULTIPLY');mm.inputs[1].default_value=40;l.new(oi.outputs['Random'],mm.inputs[0]);[l.new(mm.outputs[0],cb.inputs[i]) for i in range(3)]
    l.new(c.outputs['Object'],mp.inputs[0]);l.new(mp.outputs[0],v.inputs[0]);l.new(cb.outputs[0],v.inputs[1])
    t=N(m,'ShaderNodeTexNoise');t.inputs['Scale'].default_value=1.6;t.inputs['Detail'].default_value=8;t.inputs['Distortion'].default_value=1.2;l.new(v.outputs[0],t.inputs['Vector'])
    r=N(m,'ShaderNodeValToRGB');r.color_ramp.elements[0].position=.32;r.color_ramp.elements[1].position=.68;r.color_ramp.elements[0].color=lin(c2);r.color_ramp.elements[1].color=lin(c1)
    l.new(t.outputs[0],r.inputs[0]);l.new(r.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color']);bump(m,t.outputs[0],.12,.004);return m
def box(x,y,z,sx,sy,sz,m,bev=0,rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.scale=(sx,sy,sz);bpy.ops.object.transform_apply(location=False,rotation=False)
    if rot:o.rotation_euler=rot
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=4
    o.data.materials.append(m);return o
def logo(key,width,ink,woodm,ext=.0005,bev=0):
    """logo as curves, XY plane, centred; returns empty parent"""
    g=G[key];e=bpy.data.objects.new('logo',None);bpy.context.collection.objects.link(e);k=width/g['w']
    for p in g['parts']:
        c=bpy.data.curves.new('l','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=ext/k;c.bevel_depth=bev/k
        for r in p['rings']:
            s=c.splines.new('POLY');s.points.add(len(r)-1)
            for q,(x,y) in zip(s.points,r):q.co=(x-g['w']/2,y-g['h']/2,0,1)
            s.use_cyclic_u=True
        o=bpy.data.objects.new('p',c);bpy.context.collection.objects.link(o);o.data.materials.append(ink if p['c']=='ink' else woodm);o.parent=e
    e.scale=(k,k,k);return e
def area(loc,to,size,pw,col=(1,1,1),sy=None):
    d=bpy.data.lights.new('a','AREA');d.energy=pw;d.size=size;d.color=col
    if sy:d.shape='RECTANGLE';d.size_y=sy
    o=bpy.data.objects.new('a',d);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def cam(loc,to,lens=50,f=None,foc=None):
    d=bpy.data.cameras.new('c');d.lens=lens;o=bpy.data.objects.new('c',d);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.camera=o
    if f:d.dof.use_dof=True;d.dof.aperture_fstop=f;d.dof.focus_distance=(Vector(foc or to)-Vector(loc)).length
def world(c,s):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;b=w.node_tree.nodes.get('Background');b.inputs[0].default_value=lin(c);b.inputs[1].default_value=s
def leaf(base,az,tilt,ln,wd,m):
    vs=[];fs=[];n=14
    for i in range(n+1):
        t=i/n;w=wd*math.sin(math.pi*min(1,t*.93+.07))**.8*(1-t*.15);a=tilt+t*t*.75
        r=ln*t*math.sin(tilt+t*.45);z=ln*t*math.cos(tilt+t*.45)
        for s,dz in((-1,.12),(-.5,.03),(0,0),(.5,.03),(1,.12)):
            vs.append((base[0]+r*math.cos(az)-s*w*math.sin(az),base[1]+r*math.sin(az)+s*w*math.cos(az),base[2]+z+dz*w*2))
    for i in range(n):
        for j in range(4):q=i*5+j;fs.append((q,q+1,q+6,q+5))
    me=bpy.data.meshes.new('f');me.from_pydata(vs,[],fs);o=bpy.data.objects.new('f',me);bpy.context.collection.objects.link(o);me.materials.append(m)
    me.polygons.foreach_set('use_smooth',[True]*len(fs));o.modifiers.new('s','SUBSURF').render_levels=1
def plant(x,y,z,sc,n=13,seed=2):
    random.seed(seed);ms=[mat('lf',c,.38) for c in('#2f5236','#3b6541','#244029','#4b7a4c')]
    for i in range(n):leaf((x,y,z),i*2.4+random.random()*.4,.12+.75*(i/n)+random.random()*.12,sc*(1.05-.35*i/n),sc*.13,ms[i%4])
def lathe(prof,loc,m,seg=96):
    vs=[(r*math.cos(2*math.pi*j/seg),r*math.sin(2*math.pi*j/seg),z) for r,z in prof for j in range(seg)]
    fs=[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(len(prof)-1) for j in range(seg)]
    me=bpy.data.meshes.new('l');me.from_pydata(vs,[],fs);o=bpy.data.objects.new('l',me);bpy.context.collection.objects.link(o);o.location=loc;me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(fs));
    b=o.modifiers.new('b','BEVEL');b.width=.0012;b.segments=2;b.limit_method='ANGLE';return o
def decal(tex,r,w,h,loc,ang,rough=.4):
    m=mat('d','#ffffff',rough);l=m.node_tree.links;i=N(m,'ShaderNodeTexImage');i.image=bpy.data.images.load(tex);b=m.node_tree.nodes['Principled BSDF'];l.new(i.outputs[0],b.inputs['Base Color']);l.new(i.outputs[1],b.inputs['Alpha'])
    n=48;vs=[];uv=[]
    for a in range(n+1):
        t=ang+(a/n-.5)*w/r
        for k in(0,1):vs.append((r*math.cos(t),r*math.sin(t),(k-.5)*h));uv.append((a/n,k))
    fs=[(2*a,2*a+2,2*a+3,2*a+1) for a in range(n)];me=bpy.data.meshes.new('d');me.from_pydata(vs,[],fs);u=me.uv_layers.new()
    for lp in me.loops:u.data[lp.index].uv=uv[lp.vertex_index]
    me.polygons.foreach_set('use_smooth',[True]*n);me.materials.append(m);o=bpy.data.objects.new('d',me);bpy.context.collection.objects.link(o);o.location=loc
# ---------- scenes
def wall(k):
    world('#fff1e0',.12)
    W=noisy(mat('w','#1b1a18',.75),9,.35,.012);box(0,.1,1.6,9,.2,3.6,W)
    fl=wood('fl','#8a6442','#5d3f27','X',.9,.35);[box(-4+1.6*i+(j%2)*.8,-3.2+.19*j,-.21,1.595,.187,.02,fl,.002) for i in range(6) for j in range(18)]
    sl=wood('sl','#c08a56','#8a5a33','Z',1.4);box(2.55,-.01,1.6,1.7,.03,3.6,mat('bk','#0c0b0a',.9))
    for i in range(17):box(1.78+i*.096,-.05,1.6,.052,.06,3.6,sl,.004)
    bt=wood('bt','#b98552','#8a5a33','X',1);box(-.35,-.55,.16,2.3,.46,.07,bt,.01)
    lg=mat('lg','#0d0c0b',.4,.6);[box(x,-.55,-.04,.04,.4,.33,lg) for x in(-1.35,.65)]
    box(-1.0,-.55,.225,.55,.4,.07,noisy(mat('cu','#e4ddd0',.95),200,.3,.002),.03)
    lathe([(0,0),(.17,0),(.21,.42),(.19,.42),(.18,.36),(0,.36)],(-2.3,-.6,-.2),noisy(mat('pt','#d8d2c6',.7),40,.2,.003));plant(-2.3,-.6,.15,1.05,15)
    o=logo(k+'v',2.15,mat('i','#efece5',.35),wood('wl','#c8935d','#9a6a3e','Y',.05),.007,.0012);o.rotation_euler=(math.pi/2,0,0);o.location=(-.35,-.024,1.72)
    h=logo(k+'v',2.15,mat('h','#ffd9a8',em=7),mat('h2','#ffd9a8',em=7),.0015);h.rotation_euler=(math.pi/2,0,0);h.location=(-.35,-.012,1.72)
    area((-.4,-1.0,3.2),(-.35,.0,1.5),1.6,55,(1,.87,.72),.15);area((2.5,-.8,3.2),(2.5,0,1),1.2,40,(1,.85,.68),.12);area((-4,-4,2.6),(0,0,1),2.5,170,(1,.95,.9))
    cam((-.9,-5.6,1.4),(.1,0,1.22),36)
def cards(k):
    world('#ffffff',.25);box(0,0,-.06,3,3,.1,wood('tb','#6b4a31','#3f2a1b','X',7,.45))
    blk=noisy(mat('b','#151412',.6),900,.12,.0004);wh=noisy(mat('p','#f1eee7',.75),900,.12,.0004);we=mat('e',WOOD,.5)
    def card(x,y,z,r,m,key,ink,wd=.066,tilt=0):
        e=bpy.data.objects.new('c',None);bpy.context.collection.objects.link(e);o=box(0,0,0,.09,.055,.0011,m,.0002);o.parent=e
        l=logo(k+key,wd,ink,mat('wd',WOOD,.35,.55),.00004);l.parent=e;l.location=(0,0,.0006);e.location=(x,y,z);e.rotation_euler=(tilt,0,r);return e
    iw=mat('iw',WHITE,.5);ib=mat('ib',INK,.5)
    for i in range(9):box(-.034+random.uniform(-.0004,.0004),.03,-.0094+i*.00118,.09,.055,.0011,blk,.0002,(0,0,.32))
    card(-.034,.03,-.0094+9*.00118,.32,blk,'v',iw,.068)
    card(.052,-.03,-.0092,.32,wh,'h',ib,.07);box(.05,-.031,-.0094,.09,.055,.0009,we,.0002,(0,0,.27))
    st=noisy(mat('st','#2b2a27',.8),60,.5,.002);s=lathe([(0,0),(.028,.001),(.034,.007),(.03,.013),(0,.015)],(.068,.062,-.0098),st)
    e=logo(k+'sym',.034,mat('gi',WOOD,.35,.4),mat('gw',WHITE,.5),.0001);e.location=(.068,.062,.0056)
    plant(-.17,.1,-.02,.13,9,5)
    area((-.35,.45,.45),(0,0,0),.25,9,(1,.95,.88));area((.5,-.2,.4),(0,0,0),.5,1.3,(.9,.95,1))
    cam((.04,-.3,.25),(.012,.006,-.003),64,11,(0,0,0))
def gifts(k):
    world('#ffffff',.35);bg=noisy(mat('bg','#cfc4b4',.9),30,.1,.002);box(0,0,-.05,4,4,.1,wood('tb','#c39563','#9c6d42','X',4,.45),.0);box(0,.55,.9,4,.1,2,bg)
    A=-math.pi/2-.05
    mw=mat('mg','#191816',.28);R=.043;lathe([(0,.002),(.038,0),(R,.006),(R,.098),(R-.0035,.098),(R-.004,.008),(0,.008)],(.015,-.1,0),mw)
    bpy.ops.mesh.primitive_torus_add(major_radius=.027,minor_radius=.0055,major_segments=64,minor_segments=20,location=(.015+.048,-.1,.051),rotation=(math.pi/2,0,0));o=bpy.context.object;o.scale=(.95,1.2,1);o.data.materials.append(mw);bpy.ops.object.shade_smooth()
    decal(S+f'tex/{k}-wsym.png',R+.0003,.056,.056,(.015,-.1,.052),A-.12)
    bm=mat('bt','#e4dccf',.45);R=.036;z0=.2;lathe([(0,0),(R-.002,0),(R,.003),(R,z0),(R-.008,z0+.016),(R-.012,z0+.018)],(.165,-.03,0),bm);lathe([(0,0),(R-.009,0),(R-.009,.032),(0,.034)],(.165,-.03,z0+.0185),wood('cp','#c08a56','#8a5a33','X',30))
    decal(S+f'tex/{k}-bsym.png',R+.0003,.058,.058,(.165,-.03,.115),A-.35)
    # tote bag
    vs=[];fs=[];nx,nz=60,60;w,h=.29,.33
    def f(u,v,s):
        p=(math.sin(math.pi*u)*math.sin(math.pi*min(1,v*.9+.05)))**.6;wr=.0035*math.sin(9*u+5*v)*math.sin(7*v+2*u)+.0025*math.sin(23*u-9*v)
        return((u-.5)*w*(1+.03*math.sin(3*v)),s*(.028*p+wr*p),v*h)
    me=bpy.data.meshes.new('t')
    for s in(-1,1):
        for i in range(nx+1):
            for j in range(nz+1):vs.append(f(i/nx,j/nz,s))
    of=(nx+1)*(nz+1)
    for q in(0,of):
        for i in range(nx):
            for j in range(nz):a=q+i*(nz+1)+j;fs.append((a,a+nz+1,a+nz+2,a+1))
    me.from_pydata(vs,[],fs);u=me.uv_layers.new()
    for lp in me.loops:
        q=lp.vertex_index%of;u.data[lp.index].uv=(q//(nz+1)/nx,q%(nz+1)/nz)
    me.polygons.foreach_set('use_smooth',[True]*len(fs))
    o=bpy.data.objects.new('t',me);bpy.context.collection.objects.link(o);o.location=(-.155,.08,0);o.rotation_euler=(-.05,0,.1)
    c=mat('cv','#ece5d8',.95);l=c.node_tree.links;uv=N(c,'ShaderNodeTexCoord');mp=N(c,'ShaderNodeMapping');im=N(c,'ShaderNodeTexImage',extension='CLIP');im.image=bpy.data.images.load(S+f'tex/{k}-bv.png')
    asp=2000/1130;ww=.84;hh=ww*w/asp/h;mp.vector_type='TEXTURE';mp.inputs['Location'].default_value=((1-ww)/2,.36,0);mp.inputs['Scale'].default_value=(ww,hh,1)
    l.new(uv.outputs['UV'],mp.inputs[0]);l.new(mp.outputs[0],im.inputs[0]);mx=N(c,'ShaderNodeMix',data_type='RGBA');mx.inputs['A'].default_value=lin('#ece5d8');l.new(im.outputs[0],mx.inputs['B']);l.new(im.outputs[1],mx.inputs['Factor']);l.new(mx.outputs['Result'],c.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
    ws=[]
    for d in'XY':
        wv=N(c,'ShaderNodeTexWave',bands_direction=d);wv.inputs['Scale'].default_value=55;l.new(uv.outputs['UV'],wv.inputs[0]);ws.append(wv)
    ad=N(c,'ShaderNodeMath',operation='ADD');l.new(ws[0].outputs[1],ad.inputs[0]);l.new(ws[1].outputs[1],ad.inputs[1]);bump(c,ad.outputs[0],.25,.001);me.materials.append(c)
    hc=mat('hd','#e4dccd',.95)
    for s in(-1,1):
        cu=bpy.data.curves.new('h','CURVE');cu.dimensions='3D';sp=cu.splines.new('BEZIER');sp.bezier_points.add(2)
        for p,(x,z) in zip(sp.bezier_points,((-.06,h-.02),(0,h+.13),(.06,h-.02))):p.co=(x,s*.012,z);p.handle_left_type=p.handle_right_type='AUTO'
        cu.extrude=.011;cu.bevel_depth=.0012;cu.twist_mode='Z_UP';q=bpy.data.objects.new('h',cu);bpy.context.collection.objects.link(q);q.parent=o;cu.materials.append(hc)
    area((-.7,-.7,.9),(0,0,.1),.5,17,(1,.95,.88));area((.8,-.5,.6),(0,0,.1),.6,4,(.92,.96,1))
    cam((.04,-1.05,.3),(.005,0,.165),47,9,(0,-.08,.1))
def uniform(k):
    world('#ffffff',.12);n=260;W=.42;H=.28;vs=[];fs=[]
    def hgt(x,y):
        d=x*.8+y*.6;return .016*math.sin(d*19+1.1)*math.exp(-((x+.15)/.09)**2)+.015*math.sin((x*.5-y)*21)*math.exp(-((x-.16)/.09)**2)+.004*math.sin(x*11+y*8)
    for i in range(n+1):
        for j in range(n+1):x=(i/n-.5)*W;y=(j/n-.5)*H;vs.append((x,y,hgt(x,y)))
    for i in range(n):
        for j in range(n):a=i*(n+1)+j;fs.append((a,a+n+1,a+n+2,a+1))
    me=bpy.data.meshes.new('t');me.from_pydata(vs,[],fs);me.polygons.foreach_set('use_smooth',[True]*len(fs));o=bpy.data.objects.new('t',me);bpy.context.collection.objects.link(o)
    m=mat('fb','#1a1917',.92,Sheen_Weight=.06);l=m.node_tree.links;c=N(m,'ShaderNodeTexCoord')
    mp=N(m,'ShaderNodeMapping');mp.vector_type='TEXTURE';lw=.15;lh=lw*1130/2000;mp.inputs['Location'].default_value=(-lw/2+.012,-lh/2,0);mp.inputs['Scale'].default_value=(lw,lh,1)
    im=N(m,'ShaderNodeTexImage',extension='CLIP');im.image=bpy.data.images.load(S+f'tex/{k}-wv.png');l.new(c.outputs['Object'],mp.inputs[0]);l.new(mp.outputs[0],im.inputs[0])
    def wave(d,s,dist=0):
        w=N(m,'ShaderNodeTexWave',bands_direction=d);w.inputs['Scale'].default_value=s;w.inputs['Distortion'].default_value=dist;l.new(c.outputs['Object'],w.inputs[0]);return w.outputs[1]
    def M(op,a,b,cc=None):
        q=N(m,'ShaderNodeMath',operation=op)
        for i,v in enumerate((a,b,cc)):
            if v is None:continue
            if isinstance(v,(int,float)):q.inputs[i].default_value=v
            else:l.new(v,q.inputs[i])
        return q.outputs[0]
    th=wave('DIAGONAL',330,1.2);we=M('ADD',wave('X',420),wave('Y',420))
    mx=N(m,'ShaderNodeMix',data_type='RGBA');mx.inputs['A'].default_value=lin('#1a1917');l.new(im.outputs[1],mx.inputs['Factor'])
    sh=N(m,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');sh.inputs['Factor'].default_value=.35;l.new(im.outputs[0],sh.inputs['A']);l.new(th,sh.inputs['B']);l.new(sh.outputs['Result'],mx.inputs['B']);l.new(mx.outputs['Result'],m.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
    h=M('ADD',M('MULTIPLY',im.outputs[1],M('MULTIPLY_ADD',th,.45,1.0)),M('MULTIPLY',M('SUBTRACT',1,im.outputs[1]),M('MULTIPLY',we,.16)));bump(m,h,.9,.0008);me.materials.append(m)
    area((-.45,.3,.17),(0,0,0),.12,7,(1,.95,.88));area((.4,-.3,.4),(0,0,0),.4,.5,(.9,.95,1))
    cam((.03,-.17,.27),(.008,.0,0),54,7,(.012,0,0))
def phone(k):
    world('#ffffff',.3);box(0,0,-.05,3,3,.1,noisy(mat('gr','#3a2f27',.6),25,.12,.003))
    bm=mat('pb','#0c0c0d',.25,.7);e=bpy.data.objects.new('p',None);bpy.context.collection.objects.link(e)
    W,H=.0715,.1475
    def rr(w,h,r,z,ext,m,uv=False):
        c=bpy.data.curves.new('r','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=ext;pts=[(sx*(w/2-r)+r*math.cos(a+b),sy*(h/2-r)+r*math.sin(a+b)) for sx,sy,a in((1,1,0),(-1,1,math.pi/2),(-1,-1,math.pi),(1,-1,1.5*math.pi)) for b in[math.pi/2*i/16 for i in range(17)]]
        if not uv:c.bevel_depth=.0012;c.bevel_resolution=4
        s=c.splines.new('POLY');s.points.add(len(pts)-1)
        for p,q in zip(s.points,pts):p.co=(*q,0,1)
        s.use_cyclic_u=True;o=bpy.data.objects.new('r',c);bpy.context.collection.objects.link(o);o.location.z=z;c.materials.append(m);o.parent=e
    rr(W-.0024,H-.0024,.0095,.0045,.003,bm)
    sm=mat('sc','#000000',.12);l=sm.node_tree.links;c=N(sm,'ShaderNodeTexCoord');mp=N(sm,'ShaderNodeMapping');mp.vector_type='TEXTURE';sw,shh=W-.0042,H-.0042;mp.inputs['Location'].default_value=(-sw/2,-shh/2,0);mp.inputs['Scale'].default_value=(sw,shh,1)
    im=N(sm,'ShaderNodeTexImage');im.image=bpy.data.images.load(S+f'tex/{k}-phone.png');l.new(c.outputs['Object'],mp.inputs[0]);l.new(mp.outputs[0],im.inputs[0]);b=sm.node_tree.nodes['Principled BSDF'];l.new(im.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1.15
    rr(sw,shh,.0082,.0089,0,sm,True);rr(.018,.0052,.0026,.00895,0,mat('is','#000000',.3),True);e.children[-1].location.y=H/2-.0072
    e.rotation_euler=(0,0,.42);e.location=(.036,0,0)
    # card and stone beside
    o=box(-.075,-.012,.0006,.09,.055,.0011,noisy(mat('p','#151412',.65),900,.1,.0004),.0002,(0,0,.42));q=logo(k+'v',.066,mat('iw',WHITE,.5),mat('wd',WOOD,.35,.5),.00004);q.location=(-.075,-.012,.0013);q.rotation_euler=(0,0,.42)
    lathe([(0,0),(.05,0),(.05,.008),(0,.008)],(-.1,.085,0),wood('co','#c08a56','#8a5a33','X',12));plant(.15,.09,-.01,.12,9,3)
    area((-.4,.4,.5),(0,0,0),.25,6,(1,.95,.88));area((.5,-.3,.4),(0,0,0),.5,1.2,(.9,.95,1))
    cam((.0,-.25,.33),(-.002,-.002,0),50,11,(0,0,.005))

def tube(x,y,z,r,l,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=l,location=(x,y,z),rotation=rot,vertices=48);o=bpy.context.object;o.data.materials.append(m);bpy.ops.object.shade_smooth_by_angle();return o
def bed(x,y,rot,m,fr,pil=None):
    e=bpy.data.objects.new('bed',None);bpy.context.collection.objects.link(e)
    L=[box(-.25,0,.74,1.35,.68,.12,m,.05),box(.73,0,.745,.56,.62,.11,m,.045,(0,-.1,0)),box(-.1,0,.655,1.5,.5,.05,fr,.01),box(-.1,0,.06,1.15,.5,.07,fr,.02),box(-.45,0,.35,.12,.16,.6,fr,.01),box(.25,0,.35,.12,.16,.6,fr,.01)]
    if pil:L.append(box(.76,0,.845,.4,.5,.1,pil,.048,(0,-.1,0)))
    for o in L:o.parent=e
    e.location=(x,y,0);e.rotation_euler=(0,0,rot)
def led(x,y,z,sx,sy,sz,p=9,c='#ffc68a'):box(x,y,z,sx,sy,sz,mat('led',c,em=p))
def oak(c1='#a87c50',c2='#7a5534',x0=-4.4,nx=7,y0=-6.2,ny=34):
    f=wood('fl',c1,c2,'X',.9,.38);[box(x0+1.6*i+(j%2)*.8,y0+.19*j,-.01,1.596,.187,.02,f,.002) for i in range(nx) for j in range(ny)]
def down(pts,z,pw=28,c=(1,.82,.62)):
    for x,y in pts:
        tube(x,y,z-.004,.05,.01,mat('dl','#ffe2bd',em=18));d=bpy.data.lights.new('s','SPOT');d.energy=pw;d.spot_size=1.35;d.spot_blend=.7;d.color=c;d.shadow_soft_size=.05;o=bpy.data.objects.new('s',d);bpy.context.collection.objects.link(o);o.location=(x,y,z-.03)
def sign(key,w,x,z,ink,wd,y=-.022,halo=6):
    o=logo(key,w,ink,wd,.007,.0012);o.rotation_euler=(math.pi/2,0,0);o.location=(x,y,z)
    if halo:h=logo(key,w,mat('h','#ffcf98',em=halo),mat('h2','#ffcf98',em=halo),.0015);h.rotation_euler=(math.pi/2,0,0);h.location=(x,y+.012,z)
def sala(k):
    world('#ffe9d2',.1);B=noisy(mat('w','#171513',.7),9,.3,.01);box(0,.1,1.4,9,.2,2.8,B);box(3.3,-3,1.4,.2,6.4,2.8,B);box(-3.5,-3,1.4,.2,6.4,2.8,B);box(0,-3,2.85,9,6.4,.1,mat('cl','#0f0e0d',.9));oak('#9b7046','#6d4a2d')
    sl=wood('sl','#c08a56','#83552f','Z',1.4);W2=wood('ct','#b98552','#845632','X',1)
    x0,x1=-3.38,-.42
    for i in range(28):box(x0+.05+i*.107,-.06,2.12,.058,.06,1.36,sl,.004)
    for i in range(24):box(-3.37,-.45-i*.107,1.4,.06,.058,2.8,sl,.004)
    box(-1.9,-.17,1.42,2.96,.3,.045,W2,.004);led(-1.9,-.27,1.393,2.9,.012,.008,38);box(-1.9,-.28,.93,2.96,.56,.05,W2,.004);box(-1.9,-.27,.45,2.94,.5,.88,mat('cb','#131211',.45),.003)
    for x in(-2.64,-1.9,-1.16):box(x,-.523,.45,.004,.004,.86,mat('g','#050505',.9))
    st=noisy(mat('st','#24221f',.45),35,.2,.004);box(-1.85,-.3,1.01,.62,.36,.12,st,.012);tube(-1.85,-.1,1.2,.012,.16,mat('tp','#0b0b0b',.3,.9),(math.pi/2,0,0))
    tw=noisy(mat('tw','#e9e2d6',.95),120,.5,.004)
    for x,z in((-2.78,1.005),(-2.67,1.005),(-2.725,1.1)):tube(x,-.3,z,.052,.3,tw,(math.pi/2,0,0))
    lathe([(0,0),(.05,0),(.11,.07),(.105,.07),(.045,.01),(0,.01)],(-1.05,-.3,.955),W2);[lathe([(0,0),(.03,0),(.03,.13),(.012,.15),(.012,.18),(0,.18)],(x,-.24,.955),m) for x,m in((-.72,mat('b1','#3a2415',.2)),(-.62,mat('b2','#e8e0d2',.5)))]
    bed(.35,-1.75,-.22,noisy(mat('up','#cfc4b2',.5),140,.12,.002),mat('mt','#1a1a1a',.35,.8))
    sign(k+'v',1.95,1.35,1.72,mat('i','#efece5',.35),wood('wl','#c8935d','#9a6a3e','Y',.05))
    lathe([(0,0),(.17,0),(.2,.4),(.18,.4),(.17,.34),(0,.34)],(2.75,-.5,0),noisy(mat('pt','#26231f',.7),40,.2,.003));plant(2.75,-.5,.33,.95,15)
    down([(-1.9,-1.4),(1.35,-.75),(.4,-2.2),(2.75,-1)],2.8,60);area((1,-5.6,2.4),(0,0,1),2.4,75,(1,.93,.86));area((0,-2,2.7),(0,-2,0),2,22,(1,.88,.74))
    cam((.45,-5.0,1.52),(-.12,0,1.22),25)
def recepcao(k):
    world('#ffe9d2',.12);box(0,-3,2.85,12,8,.1,mat('cl','#0f0e0d',.9));box(0,.15,1.4,12,.1,2.8,mat('bk','#120f0c',.9))
    cp=mat('cp','#7c5a40',.98);noisy(cp,55,.7,.012);box(0,-3,-.02,12,8,.04,cp)
    pn=wood('pn','#a4774a','#72492a','Z',.9,.45)
    ed=[-3.125,-2.35,-1.6,1.6,2.35,3.125]
    for a,b_ in zip(ed,ed[1:]):box((a+b_)/2,.03,1.4,b_-a-.05,.05,2.8,pn,.003);led(b_,.075,1.4,.012,.01,2.8,26)
    led(-3.125,.075,1.4,.012,.01,2.8,26);box(-4.6,.0,1.4,2.9,.1,2.8,noisy(mat('bw','#171513',.75),9,.3,.01));box(4.7,.0,1.4,3.1,.1,2.8,noisy(mat('bw2','#171513',.75),9,.3,.01))
    st=mat('st','#0e0d0c',.16);t=N(st,'ShaderNodeTexNoise');t.inputs['Scale'].default_value=90;r=N(st,'ShaderNodeValToRGB');r.color_ramp.elements[0].position=.6;r.color_ramp.elements[1].position=.75;r.color_ramp.elements[0].color=lin('#0d0c0b');r.color_ramp.elements[1].color=lin('#4a4037');c=N(st,'ShaderNodeTexCoord');l=st.node_tree.links;l.new(c.outputs['Object'],t.inputs[0]);l.new(t.outputs[0],r.inputs[0]);l.new(r.outputs[0],st.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
    box(.35,-1.75,.62,3.5,.6,.86,st,.006);box(-1.1,-1.15,.62,.6,1.0,.86,st,.006);box(.35,-1.7,.1,3.2,.42,.2,mat('kk','#1b130c',.7));led(.35,-2.02,.185,3.3,.012,.01,14)
    g=logo(k+'sym',.42,mat('br','#d9b183',.3,.75),mat('br2','#d9b183',.3,.75),.004,.0008);g.rotation_euler=(math.pi/2,0,0);g.location=(1.55,-2.056,.63)
    o=box(-.55,-1.7,1.17,.42,.03,.26,mat('sc','#0a0a0a',.2),.006);box(-.55,-1.66,1.07,.03,.03,.1,mat('sc2','#0a0a0a',.3));lathe([(0,0),(.06,0),(.075,.16),(.065,.16),(.055,.02),(0,.02)],(1.75,-1.7,1.05),noisy(mat('vs','#d8cfc0',.7),50,.2,.002));plant(1.75,-1.7,1.17,.3,9,4)
    bl=mat('i','#0f0e0d',.35,.3);sign(k+'v',2.35,.0,1.9,mat('i3','#f3ece0',.4),bl,-.016,2.5)
    lathe([(0,0),(.2,0),(.24,.5),(.22,.5),(.2,.42),(0,.42)],(-3.75,-.7,0),noisy(mat('pt','#d8d2c6',.7),40,.2,.003));plant(-3.75,-.7,.42,1.25,17)
    down([(-2.5,-.8),(-1.25,-.8),(0,-.8),(1.25,-.8),(2.5,-.8),(-1,-2.7),(1.4,-2.7),(-3.7,-1.4)],2.8,48);area((0,-6.5,2.5),(0,0,1),3,120,(1,.93,.86));area((5,-3,1.6),(0,-1.5,.8),2,45,(1,.95,.9))
    cam((-1.05,-6.0,1.5),(-.03,0,1.27),29)
def mural(k):
    world('#fff6ea',.5);B=noisy(mat('w','#151412',.8),9,.25,.008);box(-.6,.1,1.45,7,.2,2.9,B);wh=mat('ww','#ddd6ca',.7);box(2.9,-3,1.45,.2,6.4,2.9,wh);oak('#b99065','#94693f')
    box(-.6,-3,2.95,8,6.4,.1,mat('cl','#d9d3c8',.9));box(-.6,-.015,.06,7,.03,.12,mat('rb','#0d0c0b',.5));box(2.79,-3,.07,.03,6.4,.14,wh)
    for y in(-.75,-2.05,-3.35):
        for a in(((0,1.12),(.0,1.06,.02)),((0,2.62),(0,1.06,.02)),((-.53,1.87),(0,.02,1.5)),((.53,1.87),(0,.02,1.5)),((0,.93),(0,1.06,.02)),((0,.25),(0,1.06,.02)),((-.53,.59),(0,.02,.68)),((.53,.59),(0,.02,.68))):box(2.79,y+a[0][0],a[0][1],.022,a[1][1],a[1][2],wh,.004)
        box(2.775,y,1.87,.03,.62,.86,mat('fr','#0d0c0b',.4),.004);box(2.758,y,1.87,.004,.55,.79,mat('pp','#f3eee4',.8))
    ink=mat('ik','#141311',.8);bz=mat('bz','#a8754a',.6)
    def art(key,w,y,z,a,b):o=logo(key,w,a,b,.0004);o.rotation_euler=(math.pi/2,0,-math.pi/2);o.location=(2.754,y,z)
    art(k+'sym',.4,-.75,1.87,ink,bz);art(k+'v',.46,-2.05,1.87,ink,bz);art(k+'sym',.4,-3.35,1.87,bz,ink)
    m=logo(k+'sym',2.35,mat('mi','#e9e3d8',.85),mat('mw','#b98552',.75),.0006);m.rotation_euler=(math.pi/2,0,0);m.location=(-.95,-.003,1.5)
    up=noisy(mat('up','#141312',.42),140,.12,.002);fr=mat('mt','#cfcac2',.35,.6);pl=noisy(mat('pl','#f0ebe2',.95),20,.4,.02)
    bed(1.35,-1.0,0,up,fr,pl);bed(1.35,-2.45,0,up,fr,pl)
    for x,y in((.05,-1.75),(-.1,-3.0)):tube(x,y,.52,.18,.07,up).modifiers.new('b','BEVEL').width=.02;tube(x,y,.28,.022,.45,fr);[box(x+.13*math.cos(a),y+.13*math.sin(a),.05,.27,.03,.025,fr,.006,(0,0,a)) for a in[i*1.2566 for i in range(5)]]
    lathe([(0,0),(.17,0),(.2,.4),(.18,.4),(.17,.34),(0,.34)],(-2.75,-.55,0),noisy(mat('pt','#d8d2c6',.7),40,.2,.003));plant(-2.75,-.55,.34,1.0,15)
    area((-3.9,-3.2,2.0),(1.5,-1,.6),2.2,190,(1,.94,.86));area((0,-6.3,2.4),(0,0,1.2),3,120,(1,.97,.93));down([(-1.6,-1),(-.3,-1),(1.3,-1.2)],2.9,30,(1,.9,.78))
    cam((-1.15,-5.7,1.55),(.12,0,1.2),25)
if __name__=='__main__':
    smp,pct,thr=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
    for job in sys.argv[4:]:
        sc,k=job.split(':');t=time.time();bpy.ops.wm.read_factory_settings(use_empty=True);random.seed(1);globals()[sc](k)
        s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=smp;s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.max_bounces=6
        s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=pct if pct<100 else 92;s.render.threads_mode='FIXED';s.render.threads=thr
        s.view_settings.exposure=dict(sala=.95,recepcao=.6).get(sc,0);s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=94;s.render.filepath=S+f'r3/{"p-" if pct<100 else ""}{sc}-{k}.jpg'
        bpy.ops.render.render(write_still=True);print(job,round(time.time()-t,1),flush=True)
