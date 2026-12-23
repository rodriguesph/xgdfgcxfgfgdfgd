"""timeline + data -> film.html, plus audio mix"""
import sys,json,math,numpy as np,soundfile as sf;sys.path.insert(0,'/tmp/claude-0/s/444296132617/scratchpad/w')
from geo import *
S='/tmp/claude-0/s/444296132617/scratchpad/';D=json.load(open(S+'tts/dur.json'))
t=1.0;cue={};
def say(i,gap=.45,at=None):
    global t
    cue[i]=round(t,2);t+=D[i]+gap
ch=[]
say('i1',.7);say('i2',.6);say('i3',1.0);intro_end=t
for k,l in(('abraco','a'),('contorno','c'),('postura','p'),('broto','b')):
    c=dict(k=k,t0=t);t+=.35;say(l+'1',.7);c['build']=t
    say(l+'2',.35)
    if l!='b':say(l+'3',.5)
    t+=.7;c['mean']=t;say(l+'4',.6);c['lock']=t;t+=3.7;c['apps']=t;t+=.5;say(l+'5',0);t=c['apps']+5*2.7;c['end']=t;ch.append(c)
fin=t;t+=.5;say('f1',.7);out=t;say('f2',3.2);DUR=t
# audio
sr=24000;v=np.zeros(int((DUR+1)*sr))
for i,x in cue.items():
    a,_=sf.read(S+f'tts/{i}.wav');p=int(x*sr);v[p:p+len(a)]+=a
v*=.9/np.abs(v).max()
n=len(v);m=np.zeros(n);rng=np.random.default_rng(3)
hz=lambda q:440*2**((q-69)/12)
CH=[(45,[57,60,64,71]),(41,[57,60,64,67]),(48,[55,60,64,71]),(43,[55,59,62,69])];bar=6.0
for b in range(int(DUR/bar)+1):
    root,ns=CH[b%4];p=int(b*bar*sr);L=int((bar+2.5)*sr);T=np.arange(L)/sr;env=np.clip(T/1.8,0,1)*np.clip((bar+2.5-T)/2.5,0,1)
    x=sum(np.sin(2*np.pi*hz(q)*T*(1+d))*.05 for q in ns for d in(-.0012,.0012))+np.sin(2*np.pi*hz(root)*T)*.13
    e=min(n,p+L);m[p:e]+=(x*env)[:e-p]
    for j,s in enumerate((0,1.5,3,3.75,4.5)):
        q=ns[(j*2+b)%4]+12;p2=int((b*bar+s)*sr);T2=np.arange(int(2.6*sr))/sr;f=hz(q);y=(np.sin(2*np.pi*f*T2)+.35*np.sin(4*np.pi*f*T2)*np.exp(-3*T2)+.12*np.sin(6*np.pi*f*T2)*np.exp(-6*T2))*np.exp(-2.1*T2)*np.clip(T2/.006,0,1)*.085*(.8+.4*rng.random())
        for dl,gn in((0,1),(.31,.35),(.62,.16)):
            a=p2+int(dl*sr);e=min(n,a+len(y))
            if a<n:m[a:e]+=y[:e-a]*gn
w=int(.35*sr);act=np.convolve((np.abs(v)>.01).astype(float),np.ones(w)/w,'same');act=np.clip(act*2,0,1);act=np.convolve(act,np.ones(w)/w,'same')
T=np.arange(n)/sr;m*=(.62-.36*act)*np.clip(T/1.5,0,1)*np.clip((DUR-T)/2.8,0,1)
mix=v+m;mix=np.tanh(mix*1.05)*.9;sf.write(S+'mix.wav',mix[:int(DUR*sr)],sr)
# data
d2=lambda p:'M'+'L'.join(f'{a:.2f} {b:.2f}' for a,b in p)
sx=lambda y:104-13*math.sin((y-100)/96*math.pi)
el=lambda cx,cy,rx,ry,a,b:[(cx+rx*math.cos(math.radians(a+(b-a)*i/90)),cy-ry*math.sin(math.radians(a+(b-a)*i/90))) for i in range(91)]
CL={'abraco':[('ink',SY['abraco'][1][0][1],14),('wood',SY['abraco'][1][1][1],14)],
'contorno':[(c,l,w+5) for c,l,w in SY['contorno'][1]],
'postura':[('ink',el(68,112,56,60,70,330),24),('ink',[(70,109),(110,109)],8),('ink',[(104,20)]+el(116,72,62,50,90,-100),26),('wood',[(sx(y),y) for y in range(2,199,3)],20)],
'broto':[(c,l,14) for c,l,w in SY['broto'][1]]}
data={}
for k in OR:
    f,wg,nm,s,tr,sb,s2,t2,f2,w2=ST[k];g,_=tgeo(f,nm,s,310,292,tr,wg,True);b,_=tgeo(f2,sb,s2,310,334,t2,w2,True)
    data[k]=dict(shape=[(c,P(q)) for c,q in SY[k][0]],cl=[(c,d2(l),w) for c,l,w in CL[k]],glyphs=[P(q) for q in g if not q.is_empty],sub=P(unary_union(b)))
json.dump(dict(cue=cue,dur=D,ch=ch,intro=intro_end,fin=fin,out=out,DUR=DUR,data=data),open(S+'w/film.json','w'));print(DUR,ch)
