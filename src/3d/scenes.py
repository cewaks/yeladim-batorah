import sys; from world3d import *
def box(name,c,h,m,rot=0,bev=.01): 
    v=[(x*h[0],y*h[1],z*h[2]) for x in (-1,1) for y in (-1,1) for z in (-1,1)]; o=mesh(name,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],None,m,None,False); o.location=c; o.rotation_euler=(0,0,rot); b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3; return o
def light(p,e,c,r=.05): l=bpy.data.lights.new('p','POINT'); l.energy=e; l.color=srgb(c); l.shadow_soft_size=r; o=link(bpy.data.objects.new('p',l)); o.location=p; return o
def openbook(p,rot,s=1,glow=6):
    R=empty('book',p,0,s); R.rotation_euler=rot; pg=mat('page','#fff3cf',rough=.8,emit='#ffcf7a',estr=glow); cv=mat('cover','#234a8c',rough=.5,coat=.2)
    for q in (-1,1):
        u=np.linspace(0,1,16); v=np.linspace(-1,1,5); Q=np.array([[(q*a*.17,b*.12,.030*math.sin(a*2.6)+.008) for b in v] for a in u]); grid_mesh('pg',Q if q>0 else Q[::-1],pg,R).modifiers.new('s','SOLIDIFY').thickness=.012; Q=np.array([[(q*a*.18,b*.128,-.004+.012*a) for b in v] for a in u]); grid_mesh('cv',Q if q>0 else Q[::-1],cv,R).modifiers.new('s','SOLIDIFY').thickness=.006
    ink=mat('ink','#5a4326',rough=1)
    for q in (-1,1):
        for i in range(8): a0=.03; tube('l',[(q*x,.085-i*.023,.030*math.sin(x/.17*2.6)+.0095) for x in np.linspace(.025,.145,8)],.0016,ink,R)
    return R
def room(win='rain'):
    wall=mat('wall','#5f86a8' if win=='rain' else '#86a9bf',rough=.9,bump=(40,.08,.01)); wh=mat('trim','#f0ebe0',rough=.45,coat=.2); W0,W1,Z0,Z1=-.15,1.55,.95,2.25; Y=1.9
    for x0,x1,z0,z1 in ((-3.4,W0,0,3),(W1,3.4,0,3),(W0,W1,0,Z0),(W0,W1,Z1,3)): mesh('wall',[(x0,Y,z0),(x1,Y,z0),(x1,Y,z1),(x0,Y,z1)],[(0,1,2,3)],None,wall,None,False)
    for x in (-2.6,3.0): mesh('wall',[(x,Y,0),(x,-5,0),(x,-5,3),(x,Y,3)],[(0,1,2,3)],None,wall,None,False)
    mesh('ceil',[(-3.4,Y,2.9),(3.4,Y,2.9),(3.4,-5,2.9),(-3.4,-5,2.9)],[(0,1,2,3)],None,mat('cl','#efeae0'),None,False)
    for c,h in ((((W0+W1)/2,Y-.03,Z0-.04),(.95,.09,.03)),(((W0+W1)/2,Y,Z1+.04),(.92,.05,.05)),((W0-.03,Y-.008,(Z0+Z1)/2-.006),(.05,.05,.655)),((W1+.03,Y-.008,(Z0+Z1)/2-.006),(.05,.05,.655)),(((W0+W1)/2,Y+.02,(Z0+Z1)/2),(.025,.02,.66)),(((W0+W1)/2,Y+.012,1.68),(.85,.02,.022))): box('tr',c,h,wh)
    box('base',(0,Y-.02,.07),(3.4,.02,.07),wh)
    p=Planks(5); p.wall((-3,-5,0),(0,7,0),(6.4,0,0),(0,0,1),.16,.03,.004,1.6); p.build('floor',woodmat('fl','#7a4a28','#c08a56',.35,.25),None,.002)
    # estante
    sw=woodmat('shelfw','#5a3820','#8f6240',.5); p=Planks(8); X0,X1=-2.35,-1.0; 
    for z in (.12,.62,1.12,1.62,2.12): p.wall((X0+.03,1.45,z),(X1-X0-.06,0,0),(0,.41,0),(0,0,1),.21,.045,.002,3)
    for x in (X0,X1): p.wall((x,1.436,.05),(0,0,2.15),(0,.434,0),(1 if x==X1 else -1,0,0),.21,.05,.002,3)
    p.wall((X0,1.86,.05),(0,0,2.1),(X1-X0,0,0),(0,-1,0),.2,.02,.002,3); p.build('shelf',sw,None,.004)
    r=np.random.default_rng(4); cs=['#b8323a','#2a5fa8','#e0a52e','#2f7a4d','#6a4a9a','#d9733a','#e8dfc8','#1f3f6a','#8a2f4a']; ms=[mat('bk',c,rough=.55,coat=.15) for c in cs]; gd=mat('gd','#d9b45a',rough=.3,metal=1)
    for z in (.145,.645,1.145,1.645):
        x=X0+.05
        while x<X1-.14:
            w=r.uniform(.022,.045); h=r.uniform(.16,.215)*(1.05); 
            if r.random()<.08: x+=r.uniform(.06,.16); continue
            box('bk',(x+w,1.62+r.uniform(-.015,.015),z+h),(w*.95,.13,h),ms[r.integers(len(ms))],0,.006)
            for dz in (.72,.35): 
                if r.random()<.6: box('g',(x+w,1.489,z+2*h*dz),(w*.9,.0025,.006),gd,0,.001)
            x+=2*w+.002
    # cama
    q=mat('quilt','#e9e2d2',rough=.9,sheen=.5,bump=(120,.3,.005)); q2=mat('quilt2','#2f62b5',rough=.9,sheen=.6,bump=(120,.4,.006)); box('bf',(2.35,.85,.25),(.62,1.0,.16),mat('bfm','#7d5232',rough=.45,coat=.2),0,.02); 
    u=np.linspace(-1,1,60); A,Bb=np.meshgrid(u,u,indexing='ij'); Z=.62*(1-np.abs(A)**7*.42)*(1-np.abs(Bb)**9*.4)+.03*noise2(A*3+5,Bb*3+5,3); grid_mesh('mt',np.stack([2.35+A*.66,.70+Bb*1.0,Z],-1),q2); sdf('pil',[B((2.35,1.52,.70),(.46,.24,.11),.10,'#f2ede2')],.016,mat('pl',rough=.9,sheen=.5,vcol=True),disp=lambda X:.012*np.sin(X[...,0]*14)*np.sin(X[...,1]*11)); 
    # tapete felpudo redondo
    n=200000; a=r.uniform(0,2*np.pi,n); d=1.18*np.sqrt(r.random(n)); x,y=d*np.cos(a)*1.25+.15,d*np.sin(a)*.95-.12; t=np.linspace(0,1,4)[None,:,None]; ring=((d>.86)&(d<.98))[:,None]; c=np.where(ring,srgb('#f0c04a'),srgb('#e9e0cf'))*r.uniform(.75,1.1,(n,1)); P=np.c_[x,y,np.full(n,.004)][:,None]+(V(0,0,1)*t+r.normal(0,.4,(n,3))[:,None]*V(1,1,0)*t**1.4)*.038; strands('rug',P,.0021,c,M['fur'])
    # luminaria
    box('nt',(1.52,1.45,.28),(.19,.19,.28),mat('ntm','#7d5232',rough=.45,coat=.2),0,.012); ball('lb',(1.52,1.45,.66),(.085,.085,.10),mat('lb','#d9733a',rough=.25,coat=.8)); a=np.linspace(0,2*np.pi,40,endpoint=False); grid_mesh('sh',np.array([[(1.52+math.cos(t)*rr,1.45+math.sin(t)*rr,z) for rr,z in ((.17,.76),(.105,.99))] for t in a]),mat('sh','#fff0cf',rough=.9,emit='#ffc877',estr=2.6 if win=='rain' else .8),None,True); light((1.52,1.40,.88),16 if win=='rain' else 5,'#ffb566',.09)
    # fora da janela
    if win=='rain':
        sky('#55677a','#8fa2b2','#7e8d9c','#4d5a68',.38,.8,2.2); n=5000; x=r.uniform(-2.5,4,n); y=r.uniform(2.1,6,n); z=r.uniform(-.5,4,n); P=np.stack([np.c_[x,y,z],np.c_[x-.03,y,z-.22]],1); strands('rain',P,.0022,np.tile(srgb('#dce8f2'),(n,1)),mat('rn','#e6eef6',rough=.1,emit='#cfdde8',estr=.22))
        gl=mat('drop','#ffffff',rough=0,trans=1,ior=1.33)
        for i in range(0): s=r.uniform(.002,.0065); ball('dr',(r.uniform(W0,W1),Y+.03,r.uniform(Z0,Z1)),(s,s*.5,s*r.uniform(1,2.1)),gl,seg=12)
        area((.7,2.4,1.7),(.2,0,.6),1.5,55,'#a9c6e0')
    else:
        sky('#4f94d6','#d6ecf7','#ffffff','#b9c9d6',.50,1.3,1.7,seed=3); rainbow((1.6,14,-1.0),5.0,1.15,(0,-1,0),1.5,.8); sun((.95,.12,2.55),4.,'#ffe2b0',.03); area((.7,2.3,1.8),(.2,0,.6),1.5,70,'#dcebf5')
        hf=lambda x,y:-.2+y*.075+.5*noise2(x*.13+9,y*.13+9,2); ground(hf,(-8,10,2.6,40),'#6f9a3f','#8fae5a',80)
def sparkle(c,n,rad,seed=1,col='#ffd98a'):
    r=np.random.default_rng(seed); m=mat('spk',col,emit=col,estr=14)
    for i in range(n): d=r.normal(0,1,3); d/=np.linalg.norm(d); ball('sp',V(*c)+d*rad*r.random()**.5*V(1,.7,1.1),r.uniform(.0012,.0042),m,seg=8)
HF=lambda x,y:.5*noise2(x*.08+3,y*.08+3,3)*np.clip((y-3)/10,0,1)+.05*noise2(x*.5,y*.5,4)
def lumber(c,rot,seed=1):
    r=np.random.default_rng(seed); p=Planks(seed+20); d=V(math.cos(rot),math.sin(rot),0); e=V(-d[1],d[0],0)
    for k in range(4):
        for i in range(6-k): b=V(*c)+e*(i-(5-k)/2)*.34+V(0,0,.10+k*.13)+d*r.uniform(-.15,.15); p.beam(b-d*1.7,b+d*1.7,.30,.10)
    p.build('lum',woodmat('lw','#9a6a3a','#d6a468',.7),None,.006)
def go(cam,tgt,lens,spp=96,exp=0,dof=None): 
    pv='pv' in sys.argv; setup(*( (720,468) if pv else (1520,988)),(14 if pv else int(spp*.7)),(cam,tgt),lens,dof,exposure=exp); 
    if pv: render(sys.argv[2])
    else: save(sys.argv[2].replace('.png',''))
def s_cover():
    ark((3,46,-3.3),.42,1,door=False); ocean(80,1.1,12,1.15,rep=5,res=16,col='#0d4a5c'); sky('#3f7fbe','#ffd2a0','#ffeedb','#b98f94',.49,1.05,glow=((-.75,1,.16),'#ffae52',1.6)); sun((1.28,0,-.75),4.2,'#ffc78e'); rainbow((8,120,-8),52,10,(0,-1,0),.9,.62)
    dove((-4.15,-3.6,5.05),(0,-.18,-.42),1.5,.62); go((-3,-9,4.0),(1.6,40,6.6),33,110,.45)
def s_p1():
    room('rain'); boy((-.18,-.02,-.385),.12,'wow',look=(.10,-1,-.05),hl=((-.15,-.285,.60),None),hr=((.15,-.285,.60),None),headrot=(.13,0,.03),sit=True); openbook((-.13,-.35,.27),(-.42,0,.12),1.0,5); light((-.12,-.42,.55),7,'#ffb85e',.10); dog((.78,.12,.03),-2.35,.92,True,turn=.45); area((-1.8,-2.8,2.4),(0,0,.6),1.6,60,'#cfe0ff'); area((2.2,-2.2,1.6),(.8,0,.5),.9,22,'#ffd9a8'); go((.28,-3.25,1.12),(.16,.2,.80),36,110,.35)
def s_p2():
    ark((7,33,.1),-.30,1,unfinished=True); ground(HF,(-70,80,-6,130)); cam=(0,-3.4,1.25); grass(HF,cam,190000); tree((-8.5,13,0),1.25); tree((-13,24,0),1.5,seed=4); tree((21,14,0),1.1,seed=6); lumber((3.9,6.3,0),.25); lumber((-4.6,8.4,0),-.5,2)
    elder((-.62,.1,0),.52,look=(.45,-1,-.42),headrot=(.10,0,.12),hr=((.40,-.26,1.16),None),hl=((-.27,-.20,1.0),None)); boy((.52,-.12,0),-.55,'wow',look=(-.25,-1,.42),headrot=(-.14,0,-.12),hl=((-.34,-.12,.92),None),hr=((.25,-.12,.60),None))
    sky(); sun((.80,.30,.75),4.6); go((0,-4.0,1.35),(.1,3,1.27),32,96)
def s_p3():
    ark((-3,31,.1),.22,1,unfinished=True); ground(HF,(-70,80,-6,130)); cam=(.1,-3.3,1.22); grass(HF,cam,190000,seed=5); tree((12,16,0),1.25,seed=2); lumber((-4.4,7,0),.3)
    elder((-.50,.15,0),.35,robe='#5b3560',cloth='#9a3a2c',band='#d9a441',sash='#d9a441',beard='#2a190f',long=.12,belly=.055,look=(.35,-1,-.25),headrot=(-.10,.10,.05),hr=((.60,-.42,1.18),None),hl=((-.17,-.24,1.02),(-.34,-.02,1.02)),beardn=16000)
    boy((.62,-.05,0),-.38,'sad',look=(-.25,-1,.28),headrot=(.05,0,-.05),hl=((-.21,-.02,.60),None),hr=((.21,-.02,.60),None)); sky(seed=2.); sun((.85,.25,.35),4.6); go((.1,-4.0,1.33),(.1,3,1.24),33,96)
def s_pA():
    ark((9,33,.1),-.30,1,unfinished=True); ground(HF,(-70,80,-6,130)); cam=(0,-3.0,1.18); grass(HF,cam,190000,seed=6); tree((-9,15,0),1.3,seed=5)
    elder((.62,.12,0),-.62,robe='#5b3560',cloth='#9a3a2c',band='#d9a441',sash='#d9a441',beard='#2a190f',long=.12,belly=.055,mood='sad',look=(-.4,-1,-.35),headrot=(.12,0,-.05),hl=((-.10,-.27,1.22),None),hr=((.28,-.10,.95),None),beardn=16000)
    boy((-.50,-.10,0),.62,'smile',look=(.30,-1,.36),headrot=(-.12,0,.08),hr=((.26,-.30,.86),None),hl=((-.23,-.05,.60),None)); elder((-2.7,5.2,0),.5,look=(.3,-1,0),hl=((-.14,-.2,1.05),None),hr=((.14,-.2,1.05),None)); sky('#4a80bd','#ffe2bf','#fff4e4','#b7a7ad',.52,1,seed=5.); sun((1.15,.0,.75),4.3,'#ffd9a6'); go((0,-3.8,1.28),(.05,3,1.2),33,96)
def s_pB():
    ark((-9,33,.1),.32,1,unfinished=True); ground(HF,(-70,80,-6,130)); cam=(-.1,-3.3,1.22); grass(HF,cam,190000,seed=7,avoid=lambda x,y:np.abs(x-1.9-(y-3)*.25+.25*np.sin(y*.6))<.42); tree((10,18,0),1.3,seed=8)
    elder((-.05,.45,0),1.15,look=(.2,-1,.02),mood='smile',hr=((.30,-.52,1.42),None),hl=((-.10,-.50,1.30),None),headrot=(-.03,0,-.25)); elder((2.55,5.4,0),2.75,robe='#5b3560',cloth='#9a3a2c',band='#d9a441',sash='#d9a441',beard='#2a190f',long=.12,belly=.055,look=(-.6,-1,0),headrot=(0,0,-.7),beardn=8000)
    boy((-1.05,-.15,0),.45,'wow',look=(.45,-1,.18),hl=((-.10,-.27,.72),None),hr=((.10,-.27,.72),None)); p=Planks(4); p.beam((-1.75,-.58,.78),(-.22,-.02,.79),.16,.035); p.build('pl',woodmat('pw','#9a6a3a','#d6a468',.7),None,.004); sky('#4a80bd','#ffe2bf','#fff4e4','#b7a7ad',.52,1,seed=9.); sun((1.1,.0,-.75),4.3,'#ffd9a6'); go((-.1,-4.1,1.33),(.1,3,1.2),32,96)
def s_p4():
    ark((15,36,.1),-.52,1); hf=lambda x,y:HF(x,y)*.6; ground(hf,(-80,90,-8,150),'#5f7a36','#9a8355'); cam=(0,-5.5,2.0); grass(hf,cam,190000,30,seed=8); 
    e=elephant((-6.4,17,0),-.10); dup(e,(-1.2,20.5,0),.12,.90); g=giraffe((-11.5,23,0),-.05); dup(g,(-7.0,27,0),.10,.92); z=zebra((-3.6,11.2,0),-.22,1.05); dup(z,(-1.4,13.0,0),-.05,1.0); lion((-2.9,5.0,0),-.42,1.05); lion((-4.9,7.0,0),-.30,.98,True); s=sheep((2.3,9.6,0),.1); dup(s,(3.6,10.9,0),.25,.95); dup(s,(8.2,20,0),.9,1); dup(s,(7.2,18.7,0),.8,1)
    elder((3.05,2.2,0),-.62,staff=True,look=(-.2,-1,-.05),hr=((.36,-.16,1.12),None),hl=((-.40,-.32,1.30),None)); boy((1.75,1.2,0),-.55,'smile',look=(-.2,-1,.05),hl=((-.42,-.14,1.10),None),hr=((.20,-.24,.62),None)); dog((.75,.9,0),-2.2,1,True,turn=.2)
    r=np.random.default_rng(3); 
    for i in range(14): b=dove((r.uniform(-14,16),r.uniform(18,40),r.uniform(8,15)),(0,-.1,r.uniform(-.4,.4)),2.2,r.uniform(-.4,.8),False) if i==0 else dup(b,(r.uniform(-14,16),r.uniform(18,40),r.uniform(8,15)),r.uniform(-.4,.4),r.uniform(1.6,2.4))
    sky('#38475a','#d8b98c','#6d7785','#333d4a',.40,.95,1.5,seed=4.,glow=((-.8,1,.10),'#ffb45a',1.5)); sun((1.18,.0,-1.05),5.5,'#ffc684',.02); go(cam,(.3,12,2.75),29,96,.2)
def s_p5():
    w=woodmat('iw','#4a2c17','#8f5f38',.7); p=Planks(9); p.wall((-6,-4,0),(12,0,0),(0,11,0),(0,0,1),.34,.08,.012,3.5); p.wall((-6,6,0),(12,0,0),(0,0,5),(0,-1,0),.36,.08,.012,3.5); p.wall((-5.5,-4,0),(0,10,0),(0,0,5),(1,0,0),.36,.08); p.wall((5.5,-4,0),(0,10,0),(0,0,5),(-1,0,0),.36,.08); p.wall((-6,-4,4.6),(12,0,0),(0,11,0),(0,0,-1),.4,.08)
    for y in (1.6,4.4): p.beam((-5.6,y,4.2),(5.6,y,4.2),.30,.34); [p.beam((x,y,0),(x,y,4.2),.26,.26,(0,1,0)) for x in (-3.3,3.3)]
    for z in (.45,.85,1.2): p.beam((-5.5,2.2,z),(-1.35,2.2,z),.10,.12); p.beam((1.5,2.2,z),(5.5,2.2,z),.10,.12)
    for x in (-1.35,1.5): p.beam((x,2.2,0),(x,2.2,1.45),.16,.16,(0,1,0))
    p.build('int',w,None,.008); r=np.random.default_rng(7); n=60000; hx=np.r_[r.normal(-2.6,.9,n//2),r.uniform(-5,5,n//2)]; hy=np.r_[r.normal(1.4,.35,n//2),r.uniform(-1.5,5,n//2)]; pile=np.exp(-((hx+2.6)/.8)**2-((hy-1.4)/.45)**2)*.42; pz=pile*r.random(n)**.4+.01; d=r.normal(0,1,(n,3)); d[:,2]*=.35; d/=np.linalg.norm(d,axis=1)[:,None]; P=np.c_[hx,hy,pz][:,None]+d[:,None]*np.linspace(-1,1,3)[None,:,None]*.075; P[...,2]=np.maximum(P[...,2],.012); strands('hay',P,.0024,np.tile(srgb('#d9b45c'),(n,1))*r.uniform(.6,1.2,(n,1)),M['fur'])
    lion((2.75,3.0,0),-2.62,.98); giraffe((3.0,4.6,-1.55),-2.2,.86,90000,.35); zebra((-3.5,3.3,0),-.55,1.0,90000); elephant((.55,5.3,0),-1.72,.80,[(1.45,0,1.90),(1.80,0,1.60),(2.05,.05,1.30),(2.35,.10,1.50),(2.40,.10,1.85)])
    # barril com camaleao e roma
    a=np.linspace(0,2*np.pi,120,endpoint=False); b=Planks(12)
    for i in range(16): t0,t1=i/16*2*np.pi,(i+.96)/16*2*np.pi; Q=np.array([[(.72+math.cos(t)*(.235+.055*math.sin(z/.72*math.pi)),-.25+math.sin(t)*(.235+.055*math.sin(z/.72*math.pi)),z) for t in (t0,(t0+t1)/2,t1)] for z in np.linspace(.0,.72,9)]); N=Q-V(.72,-.25,0); N[...,2]=0; N/=np.linalg.norm(N,axis=-1,keepdims=True); b.strip(Q,N,.03)
    b.wall((.50,-.47,.70),(.44,0,0),(0,.44,0),(0,0,1),.11,.02); b.build('bar',woodmat('bw','#7a4a28','#b9824e',.5),None,.003)
    for z in (.12,.60): rr=.235+.055*math.sin(z/.72*math.pi)+.004; grid_mesh('hoop',np.array([[(.72+math.cos(t)*rr,-.25+math.sin(t)*rr,z+k) for k in (-.022,.022)] for t in a]),mat('hp','#4a4542',rough=.4,metal=1),None,True)
    chameleon((.76,-.28,.70),-2.72,1.55)
    rm=mat('pome','#b3202c',rough=.35,coat=.4,vcol=False); sd=mat('seed','#d0142c',rough=.1,coat=.8,sss=.4,trans=.2)
    H=empty('rom',(.21,-.42,.815),0,1.2); ph=np.linspace(0,2*np.pi,60,endpoint=False); th=np.linspace(.0,1.62,24); Rr=.072; T=np.array(Euler((1.05,.25,0)).to_matrix()); Q=np.array([[T@V(Rr*math.sin(t)*math.cos(f),Rr*math.sin(t)*math.sin(f),-Rr*math.cos(t)) for t in th] for f in ph]); grid_mesh('pm',Q,rm,H,True).modifiers.new('s','SOLIDIFY').thickness=.008; n=0
    for i in range(130): q=r.uniform(-1,1,2); 
    for i in range(150):
        q=r.uniform(-1,1,2)
        if q@q<.86: ball('sd',T@V(q[0]*Rr*.86,q[1]*Rr*.86,-.002+r.uniform(-.006,.008)),(.0088,.0078,.0095),sd,H,seg=10)
    boy((-.12,.0,0),.30,'wow',look=(.52,-1,-.38),headrot=(.12,0,.16),hr=((.20,-.41,.78),None),hl=((-.21,-.24,.74),None)); elder((-1.45,.75,0),.42,look=(.45,-1,-.2),hl=((-.18,-.28,1.02),None),hr=((.18,-.28,1.02),None)); 
    n=6000; hp=V(-1.32,.44,1.10)+np.c_[r.normal(0,.13,n),r.normal(0,.06,n),r.normal(0,.055,n)]; d=r.normal(0,1,(n,3))*V(1.6,.6,.5); d/=np.linalg.norm(d,axis=1)[:,None]; strands('hay2',hp[:,None]+d[:,None]*np.linspace(-1,1,3)[None,:,None]*.12,.0022,np.tile(srgb('#e0bb62'),(n,1))*r.uniform(.6,1.2,(n,1)),M['fur'])
    dog((1.55,.35,0),-2.55,.95,True,turn=.3)
    for x,y,z in ((-.75,1.5,2.55),(2.3,1.6,2.5)):
        fm=mat('lan','#2a2420',rough=.4,metal=1); tube('ch',[(x,y,z+.18),(x,y,4.1)],.008,fm); box('lt',(x,y,z+.16),(.09,.09,.02),fm); box('lb',(x,y,z-.14),(.09,.09,.02),fm)
        for i in (-1,1):
            for j in (-1,1): box('lp',(x+i*.08,y+j*.08,z),(.007,.007,.15),fm,0,.002)
        ball('fl',(x,y,z-.03),(.030,.030,.065),mat('fire','#ffb24a',emit='#ff9a3a',estr=16)); light((x,y-.05,z),420,'#ffa858',.07)
    world('#4a5a78',.25); area((-1.5,-3.6,2.8),(0,.3,1),1.8,170,'#ffdcae'); area((4.9,-1.5,3.4),(0,2,1),1.2,170,'#9cc0ee'); area((-4.6,1.0,3.6),(0,4,1.6),1.2,200,'#ffc07a'); area((1.6,2.6,3.9),(.6,5.2,1.4),1.,150,'#ffc98a'); go((.12,-3.65,1.34),(.10,1,1.10),35,120,.35)
def s_p6():
    w=woodmat('ow','#5f3d22','#ad7a4a',.65); p=Planks(14); W,Hh=1.75,1.0; z0=1.0; p.wall((-6,0,-1.5),(0,0,6.0),(12,0,0),(0,-1,0),.30,.10,.014,3.4,holes=[(z0+1.5,z0+1.5+Hh+.35,6-W/2-.15,6+W/2+.15)]); 
    for a,b in (((-W/2-.35,z0-.03),(W/2+.35,z0-.03)),((-W/2-.35,z0+Hh+.40),(W/2+.35,z0+Hh+.40))): p.beam((a[0],-.10,a[1]),(b[0],-.10,b[1]),.30,.16)
    for x in (-W/2-.18,W/2+.18): p.beam((x,-.10,z0),(x,-.10,z0+Hh+.4),.18,.20,(0,1,0))
    p.beam((-6,-.18,3.2),(6,-.18,3.2),.24,.26); p.beam((-6,-.18,.35),(6,-.18,.35),.24,.26); p.build('wl',w,None,.008); p=Planks(15); p.wall((-4,2.6,-1),(8,0,0),(0,0,6),(0,-1,0),.3,.06); [p.beam((x,2.2,-1),(x,2.2,5),.24,.24,(0,1,0)) for x in (-1.1,.9)]; p.build('ib',w,None,.006); light((-1.0,1.2,2.6),22,'#ffb068',.10); light((1.2,1.2,2.6),14,'#ffb068',.10); mesh('bk',[(-9,2.9,-3),(9,2.9,-3),(9,2.9,7),(-9,2.9,7)],[(0,1,2,3)],None,mat('dk','#120a05',rough=1))
    R=elder((-.47,.34,-.02),.40,look=(.55,-1,-.05),hr=((.36,-.52,1.24),None),hl=((-.20,-.34,1.12),None),headrot=(-.02,0,.18)); boy((.42,.26,.41),-.12,'smile',look=(-.10,-1,.22),hl=((-.30,-.45,1.02),None),hr=((.27,-.38,.98),None),legs=False,headrot=(-.06,0,-.05))
    dove((.36,-.95,1.90),(0,-.10,math.pi+.30),.70,.60); sky('#5b97cc','#ffe6c4','#fff5e6','#c9b0a8',.5,1.1,seed=2.); sun((.92,.0,-.62),4.2,'#ffd7a0',.03); area((0,1.7,2.2),(0,.3,1.6),.8,18,'#ffb060'); o=ocean(60,.5,8,1,rep=4,col='#0d4a5c'); o.location=(0,-40,-6); go((.18,-3.35,1.75),(.02,.4,1.70),42,96,.05)
def s_p7():
    room('sun'); boy((-.35,-.1,.03),.18,'smile',look=(.25,-1,.05),hr=((.28,-.30,1.02),None),hl=((-.24,-.06,.62),None)); dog((.62,.05,.03),-2.0,1.0,True,turn=-.05)
    R=empty('ol',(-.03,-.47,1.05),0,1.3); gm=mat('leaf','#6f9a45',rough=.4,coat=.3); u=np.linspace(0,1,14); v=np.linspace(-1,1,5)
    bp=curve([(0,0,-.06),(.01,0,.02),(.03,0,.10)],8); tube('st',bp,.0032,M['leather'],R)
    for i,(an,L) in enumerate(((.15,.13),(-.7,.10),(.95,.10),(-1.2,.085),(1.5,.08))): b=bp[min(7,7-i)]; d=V(math.sin(an),-.15,math.cos(an)); n=np.cross(d,V(0,1,0)); n/=np.linalg.norm(n); Q=np.array([[b+d*L*a+n*.018*math.sin(math.pi*min(a+.04,1))*k+V(0,-.012*(1-k*k),0) for k in v] for a in u]); grid_mesh('lf',Q,gm,R).modifiers.new('s','SOLIDIFY').thickness=.0015
    area((-1.8,-2.8,2.4),(0,0,.8),1.7,120,'#fff0da'); go((.28,-3.45,1.14),(.18,.2,.90),36,96,.2)
if __name__=='__main__':
    reset(); mats(); globals()['s_'+sys.argv[1]]()
