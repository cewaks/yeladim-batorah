from lib import *
M={}
def mats():
    M.clear()
    M['skin']=mat('skin',rough=.42,sss=.22,vcol=True,bump=(260,.06,.0015)); M['cloth']=mat('cloth',rough=.85,sheen=.35,vcol=True,bump=(420,.35,.002))
    M['hair']=hairmat('hair',.32); M['fur']=hairmat('fur',.5); M['black']=mat('black','#0a0a0e',rough=.18,coat=.6); M['glass']=mat('glass','#ffffff',rough=0,trans=1,ior=1.02)
    M['teeth']=mat('teeth','#f6f1e6',rough=.2,coat=.5,sss=.1); M['mouth']=mat('mouth','#5a1414',rough=.4,coat=.3); M['tongue']=mat('tongue','#d9606a',rough=.25,coat=.7,sss=.2)
    M['eyebr']=eyemat('eyebr','#5a3a1c'); M['eyedk']=eyemat('eyedk','#38210f',.42,.74); M['shoe']=mat('shoe','#e9e6df',rough=.5); M['nose']=mat('nose','#15100f',rough=.25,coat=.8,bump=(90,.3,.002))
    M['leather']=mat('leather','#6b3f22',rough=.55,bump=(60,.3,.003)); M['white']=mat('white','#f4f0e6',rough=.8,sheen=.3); M['metal']=mat('metal','#c9ccd4',rough=.2,metal=1)
SK='#eab08c'; SKR='#e0705c'
def hand(c, out, up, col, s=1., curl=.25):
    """mao aberta; out = direcao dos dedos, up = lado do polegar"""
    c=V(*c); o=V(*out)/np.linalg.norm(out); u=V(*up); u=u-(u@o)*o; u/=np.linalg.norm(u); n=np.cross(o,u); p=[C(c,c+o*.045*s,.026*s,.03*s,col,.015)]
    for i in range(4):
        a=(i-1.5)/1.5; b=c+o*.055*s+u*(-a*.026*s); d=o-u*a*.12; L=(.040,.050,.052,.044)[i]*s; m=b+d*L*.55; e=m+(d*(1-curl)+n*curl)*L*.6
        p+=[C(b,m,.0125*s,.0118*s,col,.008),C(m,e,.0118*s,.0098*s,col,.004)]
    b=c+o*.018*s+u*.02*s; p+=[C(b,b+(o*.5+u*.7)*.035*s,.015*s,.0125*s,col,.012),C(b+(o*.5+u*.7)*.035*s,b+(o*.9+u*.7)*.058*s,.0125*s,.0105*s,col,.004)]
    return p
def head(root, c, s=1, mood='smile', look=(0,-1,0), glasses='#10131f', iris='eyebr', skin=SK, eyes=1., seed=3, browcol='#5d3c22', noseS=1., age=0):
    """cabeca infantil estilizada; centro c, escala s (raio ~ .17). frente = -Y"""
    g=link(bpy.data.objects.new('head',None),root); g.location=c; g.scale=(s,)*3
    er=.037*eyes; ex=.062; ey=-.118; ez=.012
    P=[E((0,.012,.045),(.158,.165,.150),skin), E((0,-.028,-.055),(.114,.122,.105),skin,.07), E((0,-.085,-.125),(.05,.045,.04),skin,.06)]
    for q in (-1,1):
        P+=[E((q*.078,-.092,-.052),(.05,.045,.045),skin,.05), E((q*.160,.022,-.010),(.020,.034,.048),skin,.015,rot=(0,q*.15,q*-.45)), E((q*.172,.012,-.010),(.010,.018,.028),'#d98a72',.012,rot=(0,0,q*-.45),sub=True)]
        P+=[E((q*ex,ey,ez),(er*1.17,er*1.12,er*1.13),skin,.022)]
    P+=[C((0,-.140,.010),(0,-.166,-.030),.012*noseS,.0185*noseS,skin,.028),E((0,-.172,-.036),(.021*noseS,.019*noseS,.017*noseS),skin,.012)]
    for q in (-1,1): P+=[E((q*.017,-.160,-.041),(.0125,.0135,.0110),skin,.010),E((q*.0095,-.170,-.053),(.0052,.006,.005),'#9a4a3c',.004,sub=True)]
    for q in (-1,1):  # abertura das palpebras
        lid={'smile':(.92,.80),'sad':(.92,.66),'wow':(1.0,1.0),'sleepy':(.92,.4)}[mood]
        P+=[E((q*(ex+.004),ey-er*.95,ez-(.004 if mood!='sad' else .006)),(er*lid[0],er*1.0,er*lid[1]),skin,.005,rot=(0,q*(-.10 if mood!='sad' else .16),0),sub=True)]
    # boca
    if mood=='smile':
        X=np.linspace(-1,1,13); W=.055; yy=lambda x:-.150+(x*W)**2*9.5
        P+=[C((-.02,-.126,-.110),(.02,-.126,-.110),.024,.024,skin,.03)]
        up=[(x*W,yy(x)+.004,-.0895+.036*x*x) for x in X]; lo=[(x*W*.97,yy(x)+.004,-.1235+.067*x*x) for x in X]
        
        for dy in (0,.014,.026): P+=chain([(x*W*.95*(1-dy*4),yy(x)+dy,-.106+.050*x*x) for x in X],[.0150*math.sqrt(max(1-(x*.98)**2,.02))+.0008 for x in X],'#6a1a18',.004,sub=True)
        P+=chain(up,[.0052*(1-x*x*.75)+.0012 for x in X],'#c9695c',.007)+chain(lo,[.0072*(1-x*x*.8)+.0012 for x in X],'#d0736a',.008)
        for q in (-1,1): P+=[E((q*.0655,-.108,-.070),(.0045,.012,.011),skin,.012,rot=(0,q*.5,0),sub=True)]
    elif mood=='wow':
        P+=[E((0,-.140,-.098),(.021,.04,.026),'#6a1a18',.006,sub=True)]; a=np.linspace(0,2*np.pi,17); P+=chain([(np.cos(t)*.024,-.137+abs(np.cos(t))*.004,-.098+np.sin(t)*.029) for t in a],[.0058]*17,'#cf6e60',.008)
    else:
        m=1 if mood=='sad' else 0; zz=lambda x:-.094-x*x*6*m
        P+=chain([(x,-.151+x*x*7,zz(x)) for x in np.linspace(-.032,.032,7)],[.0032]*7,'#8a3a32',.004,sub=True); P+=chain([(x,-.139+x*x*6,zz(x)-.009) for x in np.linspace(-.024,.024,7)],[.004,.006,.0075,.008,.0075,.006,.004],'#cf6e60',.012)
    P+=[C((0,.02,-.10),(0,.03,-.24),.058,.062,skin,.04)]
    pt=[((q*.092,-.115,-.052),(.038,.05,.032),SKR,.42) for q in (-1,1)]+[((0,-.185,-.036),.022,SKR,.38)]+[((q*.165,.02,-.01),.035,SKR,.35) for q in (-1,1)]
    dsp=None
    if age: dsp=lambda X: .0016*age*np.sin(X[...,2]*420+np.cos(X[...,0]*22)*2.)*np.exp(-((X[...,2]-.105)/.035)**2)*(X[...,1]<-.05)
    h=sdf('face',P,.0034,M['skin'],pt,dsp,g)
    for q in (-1,1):
        eye('eye',(q*ex,ey,ez),er,V(*look)+V(-q*.03,0,0),M[iris],g)
        # pestanas e sobrancelha
        t=np.linspace(-.95,.95,34); a=np.c_[q*ex+q*.004+er*.95*t, ey-er*np.sqrt(np.clip(1.10-t**2*.85,0,1)), ez+er*{'smile':.76,'sad':.60,'wow':.95,'sleepy':.3}[mood]*(1-t**2*.80)]
        d=np.c_[t*.35,-np.ones(34)*.9,np.full(34,.55)]; T=np.linspace(0,1,5)[None,:,None]; strands('lash',a[:,None]+d[:,None]*T*.011+V(0,0,1)*T**2*.005,.0007,np.tile(srgb('#1d120b'),(34,1)),M['hair'],g)
        n=420; r=np.random.default_rng(seed+q); u=r.uniform(-1,1,n); bz={'smile':.074,'sad':.070,'wow':.088,'sleepy':.07}[mood]; tilt={'smile':-.004,'sad':.016,'wow':0,'sleepy':0}[mood]
        x=q*(ex+.002)+q*u*.036; z=bz-(u*.9)**2*.011-u*tilt+r.normal(0,.0028,n)*(1.1-abs(u)*.6); y=np.full(n,-.2); p=np.c_[x,y,z]
        me=h.data; from_=[me and h.ray_cast(Vector((p[i,0],-.4,p[i,2])),Vector((0,1,0))) for i in range(n)]; p=np.array([np.array(k[1]) if k[0] else p[i] for i,k in enumerate(from_)])
        d=np.c_[np.full(n,q*.9),np.full(n,-.22),.45-u*.8]; strands('brow',p[:,None]+d[:,None]*T*.013,.0007,np.clip(np.tile(srgb(browcol),(n,1))*r.uniform(.7,1.3,(n,1)),0,1),M['hair'],g)
    if mood=='smile':
        sdf('teeth',chain([(x*.044,-.1455+(x*.05)**2*9.5,-.0965+.032*x*x) for x in np.linspace(-1,1,9)],[.0078]*9,'#ffffff',.002),.0022,M['teeth'],parent=g); ball('tongue',(0,-.124,-.117),(.026,.016,.007),M['tongue'],g)
    if mood=='wow': ball('mouthin',(0,-.095,-.098),(.03,.02,.032),M['mouth'],g)
    if glasses:
        gm=mat('frame',glasses,rough=.18,coat=.8,trans=.0 if glasses=='#10131f' else .55); a=np.linspace(0,2*np.pi,48,endpoint=False); R=.049
        for q in (-1,1):
            f=lambda t:(q*.064+np.cos(t)*R, -.178+.10*max(0,abs(q*.064+np.cos(t)*R)-.03)**1.35*3.2, .006+np.sin(t)*R*.92); tube('rim',[f(t) for t in a],.0044,gm,g,True)
            tube('temple',[f(0 if q>0 else math.pi)+np.array([0,0,.012])*0,(q*.140,-.10,.018),(q*.166,.0,.020),(q*.170,.04,.004)],.0036,gm,g)
        tube('bridge',curve([(-.018,-.176,.014),(0,-.181,.021),(.018,-.176,.014)],8),.0038,gm,g)
    g['face']=h.name; return g,h
def hair_boy(g,h,col='#4a2d19',n=52000,kippah='#1f4fa8'):
    r=np.random.default_rng(5); C0=V(0,.012,.045); Rh=V(.160,.167,.152)
    def line(p):
        x,y,z=p.T; ax=np.abs(x); return np.where(y<-.055,.104-.9*np.clip(ax-.06,0,.1),np.where(y<.045,.104-.9*np.clip(ax-.06,0,.1)-(y+.055)*.75,.030-np.clip(y-.045,0,.12)*1.1))
    # couro cabeludo pintado
    me=h.data; v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); cc=np.empty(len(v)*4,np.float32); me.color_attributes['Col'].data.foreach_get('color',cc); cc=cc.reshape(-1,4)
    earz=(np.abs(v[:,0])>.150)&(v[:,2]<.045); w=np.clip((v[:,2]-line(v))/.012+.3,0,1)*(~earz); cc[:,:3]=cc[:,:3]*(1-w[:,None])+srgb(col)*w[:,None]; me.color_attributes['Col'].data.foreach_set('color',cc.ravel())
    p,N,_=surf(h,n,lambda p:((p[:,2]>line(p))&~((np.abs(p[:,0])>.150)&(p[:,2]<.045))).astype(float),5)
    crown=V(.02,.065,.19); aw=p-crown; aw[:,0]+=np.where(p[:,1]<-.02,-.06*np.clip((p[:,2]-.05)/.1,0,1),0); aw-=(aw*N).sum(1)[:,None]*N; aw/=np.linalg.norm(aw,axis=1)[:,None]+1e-9
    front=np.clip((-p[:,1]-.0)/.10,0,1)*np.clip((p[:,2]-.05)/.06,0,1); low=np.clip((.085-p[:,2])/.09,0,1)
    L=(.088-.030*front)*(1-.62*low)*r.uniform(.8,1.1,n); k=9; t=np.linspace(0,1,k)[None,:,None]
    m=n//110; ctr=r.choice(n,m,replace=False); _,ix=cKDTree(p[ctr]).query(p); cj=r.normal(0,.13,(m,3))[ix]; d=aw+cj+r.normal(0,.035,(n,3)); lf=(.42-.22*low)[:,None,None]
    P=p[:,None]+(d[:,None]*t*.92+N[:,None]*lf*(t-.55*t**2)+V(0,0,-1)*.30*t**2)*L[:,None,None]
    ct=P[ctr[ix]]+(p-p[ctr[ix]])[:,None]*.45; P=P*(1-.5*t**1.4)+ct*.5*t**1.4
    q=(P-C0)/Rh; rr=np.linalg.norm(q,axis=-1,keepdims=True); need=1.02+.05*t; P=np.where((rr<need)&(P[...,2:3]>-.05),C0+q/np.maximum(rr,1e-6)*need*Rh,P)
    c=np.tile(srgb(col),(n,1))*r.uniform(.7,1.35,(n,1))*(.8+.55*r.random((m,1))[ix]); strands('hair',P,.0011,np.clip(c,0,1),M['hair'],g)
    if kippah: 
        a=np.linspace(0,2*np.pi,60,endpoint=False); b=np.linspace(0,.60,16); A,Bb=np.meshgrid(a,b,indexing='ij'); R=.176
        Q=np.stack([np.sin(Bb)*np.cos(A)*R,np.sin(Bb)*np.sin(A)*R,np.cos(Bb)*R*1.0],-1)@np.array(Euler((-.50,0,0)).to_matrix()).T+V(0,.008,.040)
        c1,c2=srgb(kippah),srgb('#f3f1ea'); ring=((Bb>.47)&(Bb<.53))[...,None]; km=mat('kippah',rough=.9,sheen=.5,vcol=True,bump=(300,.6,.003)); grid_mesh('kippah',Q[:,::-1],km,g,True,(np.where(ring,c2,c1)*np.ones(3))[:,::-1]).modifiers.new('s','SOLIDIFY').thickness=.004
def stripemat(c1,c2):
    m=mat('stripes',rough=.85,sheen=.35,bump=(420,.35,.002)); nt=m.node_tree; a=nt.nodes.new('ShaderNodeAttribute'); a.attribute_name='ph'; f=nt.nodes.new('ShaderNodeMath'); f.operation='FRACT'; r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; e=r.color_ramp.elements; e[0].color=(*srgb(c1),1); e[1].position=.5; e[1].color=(*srgb(c2),1)
    nt.links.new(a.outputs['Fac'],f.inputs[0]); nt.links.new(f.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']); return m
def striped(v, z0, w=.028): return ((np.floor((v[:,2]-z0)/w)%2)==0)
def boy(loc, rotz=0, mood='smile', look=(0,-1,0), hl=((-.24,-.02,.62),None), hr=((.24,-.02,.62),None), headrot=(0,0,0), s=1, legs=True, bend=0, only_head=False, sit=False):
    """Haim: 1.28 m; hl/hr = posicao das maos (x<0 = direita dele)"""
    R=empty('haim',loc,rotz,s); g,h=head(R,(0,-.01,1.075),1.0,mood,look); g.rotation_euler=headrot; hair_boy(g,h)
    if only_head: return R
    blue,wh='#2f6fd0','#f4f3ee'; sh=[E((0,.01,.76),(.135,.095,.12),blue),E((0,.005,.62),(.140,.10,.13),blue,.08),C((-.10,.01,.835),(.10,.01,.835),.050,.050,blue,.05),C((0,.012,.84),(0,.014,.885),.064,.058,blue,.02)]
    el=[]
    for q,(hp,ep) in ((-1,hl),(1,hr)):
        S=V(q*.135,.01,.825); H=V(*hp); mid=(S+H)/2; ln=np.linalg.norm(H-S); bendv=V(q*.6,.55,-.25); e=V(*ep) if ep is not None else mid+bendv/np.linalg.norm(bendv)*math.sqrt(max(.17**2-(ln/2)**2,.0004))
        cut=S+(e-S)*.72; sh+=[C(S,cut,.054,.056,blue,.035)]; el.append((q,S,e,H,cut))
    fold=lambda X: .0035*np.sin(X[...,2]*55+X[...,0]*38+np.sin(X[...,0]*30)*1.5)*np.sin(X[...,0]*17+1.3)
    so=sdf('shirt',sh,.006,stripemat(blue,wh),(),fold,R); me=so.data; v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); st=v[:,2]/.056
    # listras acompanham a manga
    for q,S,e,H,cut in el:
        on=(np.abs(v[:,0])>.128)&(np.sign(v[:,0])==q); dv=(e-S)/np.linalg.norm(e-S); st=np.where(on,((v-S)@dv+.30)/.056,st)
    me.attributes.new('ph','FLOAT','POINT').data.foreach_set('value',st.astype(np.float32))
    for q,S,e,H,cut in el:
        d=(H-e)/np.linalg.norm(H-e); up=V(0,-1,.2) if abs(d[1])<.7 else V(-q,0,.3); sdf('arm',[C(S+(e-S)*.5,e,.036,.033,SK),C(e,H-d*.01,.033,.026,SK,.02)]+hand(H-d*.012,d,up,SK),.0048,M['skin'],parent=R)
    if sit:
        pc='#2c3550'; P=[E((0,.02,.50),(.140,.115,.085),pc)]
        for q in (-1,1): P+=[C((q*.07,.0,.475),(q*.27,-.17,.465),.070,.060,pc,.03),C((q*.27,-.17,.465),(q*-.02,-.30,.435),.058,.048,pc,.03)]
        sdf('pants',P,.007,M['cloth'],(),lambda X:.0035*np.sin(X[...,0]*60+X[...,1]*40),R)
        for q in (-1,1): sdf('shoe',[E((q*-.09,-.315,.425),(.085,.045,.042),'#2b5fb8',rot=(0,0,q*.25)),E((q*-.09,-.318,.395),(.092,.050,.016),'#f2f0ea',.004,rot=(0,0,q*.25))],.005,mat('sh',rough=.5,vcol=True),parent=R)
        return R
    if legs:
        pc='#2c3550'; P=[E((0,.01,.50),(.135,.10,.085),pc)]
        for q in (-1,1): P+=[C((q*.066,.01,.47),(q*.074,-.012,.27),.066,.054,pc,.03),C((q*.074,-.012,.27),(q*.076,.006,.085),.054,.050,pc,.02)]
        sdf('pants',P,.007,M['cloth'],(),lambda X:.004*np.sin(X[...,2]*70+X[...,0]*25)*np.exp(-((X[...,2]-.12)/.07)**2)+.003*np.sin(X[...,2]*60+X[...,1]*40)*np.exp(-((X[...,2]-.28)/.06)**2),R)
        for q in (-1,1):
            x=q*.078; sdf('shoe',[E((x,-.045,.040),(.047,.092,.040),'#2b5fb8'),E((x,.022,.055),(.043,.05,.050),'#2b5fb8',.03),B((x,-.036,.013),(.050,.100,.014),.012,'#f2f0ea',.004)],.005,mat('sh',rough=.5,vcol=True),parent=R)
            for j in range(3): tube('lace',[(x-.022,-.062-j*.018+.02,.083-j*.007),(x+.022,-.066-j*.018+.02,.083-j*.007)],.003,M['white'],R)
    r=np.random.default_rng(1)
    for q in (-1,1):  # tsitsit
        for j in range(4):
            x0=q*(.105+j*.006); pts=curve([(x0,-.07,.50),(x0+q*.012,-.085,.43),(x0+q*(.012+r.normal(0,.008)),-.09,.36),(x0+q*(.014+r.normal(0,.014)),-.088,.27)],12); tube('tz',pts,.0021,M['white'],R)
        for z in (.485,.47,.45,.43): ball('kn',(q*.118,-.080,z),(.0095,.0075,.006),M['white'],R,seg=16)
    return R
def fur_dir(joints):
    J=np.array([a for a,_ in joints],float); D=np.array([d for _,d in joints],float); t=cKDTree(J)
    def f(p): d,i=t.query(p,k=min(3,len(J))); w=1/(d+1e-3)**2; return (D[i]*w[...,None]).sum(1)/w.sum(1)[:,None]
    return f
def dog(loc, rotz=0, s=1, sit=False, turn=0., look=None, furn=260000):
    """Bella, labradora clara. corpo ao longo de X, cabeca em +X"""
    R=empty('bella',loc,rotz,s); c1,c2,g='#ecd2a0','#f6e8c8','#cf9650'
    if not sit:
        P=[E((.20,0,.44),(.19,.125,.155),c1),E((-.02,0,.45),(.22,.115,.125),c1,.08),E((-.24,0,.45),(.15,.115,.135),c1,.08),C((.30,0,.50),(.40,0,.64),.098,.080,c1,.07)]
        for q in (-1,1):
            P+=[E((.24,q*.085,.36),(.075,.055,.12),c1,.05),C((.25,q*.09,.32),(.245,q*.09,.17),.043,.031,c1,.03),C((.245,q*.09,.17),(.26,q*.09,.05),.031,.028,c1,.02),E((.285,q*.09,.028),(.052,.037,.030),c2,.02),
                E((-.27,q*.08,.37),(.10,.06,.13),c1,.05),C((-.27,q*.09,.28),(-.355,q*.09,.19),.050,.031,c1,.03),C((-.355,q*.09,.19),(-.335,q*.09,.05),.031,.028,c1,.02),E((-.305,q*.09,.028),(.052,.037,.030),c2,.02)]
        tail=curve([(-.36,0,.50),(-.46,.02,.56),(-.55,.05,.66),(-.60,.07,.78)],8); P+=chain(tail,np.linspace(.040,.018,8),c1,.03); H=V(.46,0,.74); Nk=V(.35,0,.575); nd=V(.55,0,.75)
    else:
        P=[E((.05,0,.40),(.13,.125,.20),c1,rot=(0,.38,0)),E((-.10,0,.24),(.19,.15,.17),c1,.10),E((.12,0,.46),(.11,.11,.13),c1,.06),C((.13,0,.55),(.18,0,.68),.098,.080,c1,.07)]
        for q in (-1,1): P+=[C((.15,q*.08,.42),(.18,q*.085,.20),.052,.034,c1,.04),C((.18,q*.085,.20),(.19,q*.085,.05),.034,.029,c1,.02),E((.22,q*.085,.028),(.055,.038,.03),c2,.02),E((-.07,q*.13,.16),(.14,.07,.12),c1,.05,rot=(0,-.4,0)),E((.09,q*.15,.03),(.095,.038,.030),c2,.03)]
        P+=chain(curve([(-.25,0,.10),(-.38,.05,.05),(-.50,.13,.05),(-.58,.24,.06)],8),np.linspace(.042,.020,8),c1,.03); H=V(.235,0,.80); Nk=V(.150,0,.615); nd=V(.35,0,.93)
    for q in (-1,1): 
        pass
    bd=sdf('dogbody',P,.0095,M['cloth'],parent=R); fur(bd,furn,.021,lambda p:np.c_[-np.ones(len(p))*np.where(p[:,2]>.30,1,.15),np.zeros(len(p)),np.where(p[:,2]>.30,-.35,-1)],M['fur'],rad=.0009,lift=.22,jit=.16,clump=.25,droop=.05)
    hd=link(bpy.data.objects.new('dhead',None),R); hd.location=H; hd.rotation_euler=(0,0,turn)
    F=[E((0,0,.010),(.098,.088,.086),c1),E((.045,0,-.008),(.07,.066,.058),c1,.04),C((.07,0,-.028),(.165,0,-.040),.054,.041,c2,.04),E((.170,0,-.028),(.034,.036,.030),c2,.02)]
    for q in (-1,1): F+=[E((.148,q*.022,-.052),(.046,.026,.026),c2,.02),E((.068,q*.043,.044),(.026,.024,.018),c1,.02),E((.085,q*.045,.026),(.018,.016,.016),'#5a4028',.012,sub=True),E((-.01,q*.07,-.03),(.05,.03,.05),c1,.04)]
    J=[C((.03,0,-.075),(.145,0,-.098),.036,.023,c2,.03),C((-.02,0,-.03),(.03,0,-.075),.05,.036,c1,.04)]
    fo=sdf('dogface',F+J,.0042,M['cloth'],[((.17,0,-.03),.04,'#f9efd9',.6),((.086,.048,.026),.022,'#a87a4a',.5),((.086,-.048,.026),.022,'#a87a4a',.5)],parent=hd)
    fur(fo,130000,lambda p:np.where(p[:,0]>.10,.007,.013),lambda p:np.c_[-np.ones(len(p)),p[:,1]*4,(p[:,2])*3],M['fur'],rad=.0006,lift=.2,jit=.14,clump=.15,droop=.02,seed=4,mask=lambda p:1-np.exp(-((p[:,0]-.092)**2+(np.abs(p[:,1])-.05)**2+(p[:,2]-.026)**2)/.015**2)*.98)
    for q in (-1,1):
        eye('deye',(.077,q*.0465,.024),.0165,(1,q*.35,.05),M['eyedk'],hd)
        ear=sdf('ear',[E((-.012,q*.096,.028),(.045,.018,.045),g),E((.006,q*.114,-.030),(.046,.016,.062),g,.03),E((.016,q*.116,-.072),(.030,.013,.036),g,.02)],.0042,M['cloth'],parent=hd); fur(ear,42000,.013,(0.1,0,-1),M['fur'],rad=.0006,lift=.18,jit=.14,clump=.2,droop=.02,seed=9)
    sdf('dnose',[E((.203,0,-.012),(.016,.022,.015),'#111111'),E((.216,.010,-.014),(.006,.0045,.0045),'#000000',.003,sub=True),E((.216,-.010,-.014),(.006,.0045,.0045),'#000000',.003,sub=True)],.0022,M['nose'],parent=hd)
    tg=curve([(.10,0,-.070),(.165,0,-.066),(.198,0,-.090),(.200,0,-.128)],14); w=np.linspace(-1,1,9); T=np.array([[p+V(0,a*.021*(1-.35*(i/13)**4),-.004*(1-a*a)*-1-.003*abs(a)) for a in w] for i,p in enumerate(tg)]); to=grid_mesh('tongue',T,M['tongue'],hd); so=to.modifiers.new('s','SOLIDIFY'); so.thickness=.007; to.modifiers.new('ss','SUBSURF').render_levels=1
    a=np.linspace(0,2*np.pi,40,endpoint=False); ax=(H-Nk)/np.linalg.norm(H-Nk); u=V(0,1,0); w=np.cross(ax,u); cc=Nk+ax*.02; col=mat('collar','#c2185b',rough=.5); 
    ring=[]
    for t in np.linspace(-1,1,5): ring.append([cc+ax*t*.014+(u*np.cos(b)*1.0+w*np.sin(b)*1.0)*(.104) for b in a])
    co=grid_mesh('collar',np.array(ring).transpose(1,0,2),col,R,True); co.modifiers.new('s','SOLIDIFY').thickness=.006
    fr=cc+(w if w[0]>0 else -w)*.112; ball('tag',fr+V(0,0,-.022),(.006,.018,.018),M['metal'],R)
    return R

# ---------- adultos ----------
def elder(loc, rotz=0, robe='#8a5a34', cloth='#e9dcc0', beard='#ece7dc', mood='smile', look=(0,-1,0), hl=((-.30,-.14,.98),None), hr=((.30,-.14,.98),None), headrot=(0,0,0), s=1, scarf=True, band='#6b2f22', sash='#b98a3c', skin='#d99e78', long=.24, belly=0, staff=None, beardn=26000, haircol=None):
    R=empty('elder',loc,rotz,s); g,h=head(R,(0,-.015,1.52),1.02,mood,look,None,'eyebr',skin,.82,browcol=beard,noseS=1.35,age=1); g.rotation_euler=headrot
    r=np.random.default_rng(11)
    # barba e bigode
    n=beardn; p,N,_=surf(h,n,lambda p:((p[:,1]<.02)&(p[:,2]<-.035-.55*np.clip(.115-np.abs(p[:,0]),0,.1)+.02)&(p[:,2]>-.17)&~((np.abs(p[:,0])<.050)&(p[:,2]>-.128)&(p[:,1]<-.08))).astype(float),6)
    k=11; t=np.linspace(0,1,k)[None,:,None]; m=n//160; ctr=r.choice(n,m,replace=False); _,ix=cKDTree(p[ctr]).query(p); cj=r.normal(0,.11,(m,3))[ix]; ph=r.uniform(0,6.28,m)[ix][:,None]
    dn=np.c_[-p[:,0]*1.6,np.full(n,-.30),np.full(n,-1.)]+cj; L=long*(1-1.8*np.clip(np.abs(p[:,0])-.04,0,.3))*r.uniform(.75,1.1,n); L=np.clip(L,.05,1)
    P=p[:,None]+(N[:,None]*(.55*t-.40*t**2)+dn[:,None]*(t**1.25)*.95)*L[:,None,None]; P[...,0]+=np.sin(t[...,0]*9+ph)*.007*t[...,0]; P[...,1]+=np.cos(t[...,0]*9+ph)*.005*t[...,0]
    P=P*(1-.6*t**1.2)+(P[ctr[ix]]+(p-p[ctr[ix]])[:,None]*.35)*.6*t**1.2; bc=lambda n:np.clip(np.tile(srgb(beard),(n,1))*r.uniform(.72,1.12,(n,1)),0,1)
    strands('beard',P,.0013,bc(n),M['hair'],g)
    n=5000; q=np.where(r.random(n)<.5,-1,1); u=r.random(n); x=q*(.004+.040*u); z=-.071-u*.006+r.normal(0,.0035,n)
    b=[h.ray_cast(Vector((x[i],-.4,z[i])),Vector((0,1,0))) for i in range(n)]; p=np.array([np.array(c[1]) if c[0] else (x[i],-.15,z[i]) for i,c in enumerate(b)]); d=np.c_[q*(.9+.3*u),-.55+.55*u,-.30-.55*u]+r.normal(0,.08,(n,3)); T=np.linspace(0,1,7)[None,:,None]
    strands('must',p[:,None]+(d[:,None]*T+V(0,.25,-.55)*T**2)*(.052*r.uniform(.7,1.1,n))[:,None,None],.0011,bc(n),M['hair'],g)
    # tunica com pregas
    a=np.linspace(0,2*np.pi,220,endpoint=False); zz=np.linspace(0,1,110); A,Z=np.meshgrid(a,zz,indexing='ij'); z=1.36-Z*1.345
    prof=np.interp(z,[0,.1,.45,.85,1.0,1.15,1.28,1.34,1.36],[.300,.285,.225,.180+belly,.180+belly,.200+belly*.5,.180,.105,.080]); dep=np.interp(z,[0,.45,.85,1.15,1.28,1.36],[.82,.78,.76+belly,.72,.70,.95])
    fd=np.interp(z,[0,.5,.95,1.05,1.36],[.040,.020,.005,.004,.002])*(np.sin(A*11+1.5*np.sin(A*3))+.5*np.sin(A*19+2)+.25*np.sin(Z*30+A*5)*.5); rad=prof+fd
    Q=np.stack([np.cos(A)*rad,np.sin(A)*rad*dep+.005,z],-1); cm=mat('robe',robe,rough=.9,sheen=.4,bump=(300,.5,.003)); grid_mesh('robe',Q[:,::-1],cm,R,True).modifiers.new('s','SOLIDIFY').thickness=.008
    zs=np.linspace(-1,1,7); S=np.stack([[ (math.cos(t)*(.196+belly+.006*math.sin(t*9)+.004*(1-q*q)),math.sin(t)*(.196+belly+.004*(1-q*q))*(.77+belly)+.005,1.0+q*.030+.008*math.sin(t*2+q)) for q in zs] for t in np.linspace(0,6.2832,120,endpoint=False)]); grid_mesh('sash',S,mat('sash',sash,rough=.8,sheen=.5,bump=(200,.6,.003)),R,True)
    for q,(hp,ep) in ((-1,hl),(1,hr)):
        S=V(q*.165,.0,1.27); H=V(*hp); ln=np.linalg.norm(H-S); bv=V(q*.55,.5,-.45); e=V(*ep) if ep is not None else (S+H)/2+bv/np.linalg.norm(bv)*math.sqrt(max(.25**2-(ln/2)**2,.0004)); d=(H-e)/np.linalg.norm(H-e); W=H-d*.055
        sdf('sleeve',[C(S-V(q*.03,0,0),e,.080,.078,robe,.02),C(e,W,.078,.100,robe,.03),C(W-d*.03,W+d*.08,.082,.090,robe,.004,sub=True)],.0085,M['cloth'],(),lambda X:.005*np.sin(X[...,0]*42+X[...,2]*31)*np.sin(X[...,2]*23+X[...,1]*37),R)
        up=V(0,-1,.2) if abs(d[1])<.7 else V(-q,0,.3); sdf('hand',[C(e,H-d*.01,.036,.030,skin,.02)]+hand(H-d*.012,d,up,skin,1.12,.45 if (staff and q==1) else .22),.0052,M['skin'],parent=R)
    if staff: x,y=hr[0][0]+.03,hr[0][1]-.02; tube('staff',curve([(x,y,0),(x+.01,y,.7),(x-.01,y,1.3),(x+.02,y,1.78),(x+.07,y,1.86)],30),.017,M['leather'],R)
    for q in (-1,1): sdf('foot',[E((q*.10,-.215,.035),(.05,.095,.034),skin),E((q*.10,-.215,.012),(.056,.105,.012),'#6b3f22',.004)],.007,M['skin'],parent=R)
    if scarf:
        cm=mat('scarf',cloth,rough=.92,sheen=.4,bump=(320,.5,.003)); a=np.linspace(0,2*np.pi,140,endpoint=False); b=np.linspace(0,1,24); A,Bb=np.meshgrid(a,b,indexing='ij'); th=Bb*1.27; w=1.05+.012*np.sin(A*9)*Bb
        D=np.stack([np.sin(th)*np.cos(A)*.166*w,np.sin(th)*np.sin(A)*.175*w+.012,np.cos(th)*.165*w+.050],-1); grid_mesh('dome',D[:,::-1],cm,g,True).modifiers.new('s','SOLIDIFY').thickness=.006
        a=np.linspace(-2.02,2.02,150); b=np.linspace(0,1,44); A,Bb=np.meshgrid(a,b,indexing='ij'); zz=.104-Bb*.40; fl=1.045+.10*Bb**1.5+(.030*Bb)*np.sin(A*10+1)+.015*Bb*np.sin(A*17); bk=.045*Bb
        D=np.stack([np.sin(A)*(.166*fl+.030*Bb),np.cos(A)*(.175*fl)+.012+bk*.4,zz-.03*Bb*np.cos(A*.5)],-1); grid_mesh('drape',D,cm,g).modifiers.new('s','SOLIDIFY').thickness=.006
        a=np.linspace(0,2*np.pi,90,endpoint=False)
        for dz in (0,.013): tube('band',[(np.cos(t)*.1725,np.sin(t)*.1815+.012,.100+dz+.004*np.sin(t*2)) for t in a],.0072,mat('band',band,rough=.9),g,True)
    else: hair_boy(g,h,haircol or beard,kippah=None)
    return R
# ---------- animais ----------
def quad(name,P,res,R,furs,skin='cloth',disp=None):
    o=sdf(name,P,res,M[skin],disp=disp,parent=R)
    if furs: fur(o,**furs)
    return o
BACK=lambda p:np.c_[-np.ones(len(p)),np.zeros(len(p)),np.full(len(p),-.45)]
def lion(loc,rotz=0,s=1,female=False,n=200000):
    R=empty('lion',loc,rotz,s); c,l='#c9914c','#ecd2a4'
    P=[E((.38,0,.72),(.27,.20,.26),c),E((-.05,0,.72),(.40,.18,.20),c,.12),E((-.45,0,.74),(.25,.19,.22),c,.12),C((.52,0,.82),(.66,0,.98),.17,.14,c,.10)]
    for q in (-1,1): P+=[C((.42,q*.13,.60),(.42,q*.13,.30),.085,.058,c,.05),C((.42,q*.13,.30),(.45,q*.13,.07),.058,.050,c,.03),E((.50,q*.13,.050),(.095,.070,.052),l,.03),E((-.48,q*.12,.58),(.17,.10,.20),c,.07),C((-.48,q*.13,.45),(-.62,q*.13,.30),.08,.052,c,.05),C((-.62,q*.13,.30),(-.58,q*.13,.07),.052,.048,c,.03),E((-.53,q*.13,.050),(.095,.07,.052),l,.03)]
    t=curve([(-.66,0,.80),(-.85,.05,.72),(-.95,.12,.50),(-1.05,.18,.42)],9); P+=chain(t,np.linspace(.04,.022,9),c,.04); quad('lbody',P,.017,R,dict(n=n,length=.030,comb=BACK,mat=M['fur'],rad=.0013,lift=.2,jit=.15,clump=.2,droop=.05))
    m=1800; rr=np.random.default_rng(2); strands('tuft',(t[-1]+rr.normal(0,.016,(m,3)))[:,None]+(V(-.25,.1,-1)+rr.normal(0,.22,(m,3)))[:,None]*np.linspace(0,1,6)[None,:,None]*.16,.0022,np.tile(srgb('#5a3418'),(m,1)),M['fur'],R)
    h=link(bpy.data.objects.new('lh',None),R); h.location=(.74,0,1.08)
    F=[E((0,0,.02),(.165,.155,.160),c),E((.10,0,-.01),(.11,.085,.085),c,.05),E((.185,0,-.045),(.060,.072,.052),l,.03),E((.12,0,-.105),(.085,.060,.042),l,.04)]
    for q in (-1,1): F+=[E((.200,q*.034,-.052),(.045,.042,.036),l,.02),E((.10,q*.075,.065),(.045,.045,.028),c,.03),E((.135,q*.076,.036),(.028,.028,.022),'#3a2414',.012,sub=True),E((-.02,q*.140,.135),(.035,.055,.060),c,.03),E((.015,q*.145,.140),(.020,.034,.040),'#6a4326',.01,sub=True)]
    f=sdf('lface',F,.0065,M['cloth'],[((.12,.1,.03),.05,l,.5),((.12,-.1,.03),.05,l,.5)],parent=h); fur(f,90000,.018,lambda p:np.c_[-np.ones(len(p)),p[:,1]*4,p[:,2]*3],M['fur'],rad=.0009,lift=.2,jit=.14,clump=.15,droop=.02,mask=lambda p:1-np.exp(-((p[:,0]-.14)**2+(np.abs(p[:,1])-.078)**2+(p[:,2]-.036)**2)/.026**2)*.98)
    for q in (-1,1): eye('le',(.118,q*.074,.036),.027,(1,q*.25,0),M['eyelion'],h)
    sdf('lnose',[E((.247,0,-.018),(.020,.036,.022),'#5a2a22'),C((.246,0,-.035),(.244,0,-.066),.006,.004,'#3a1a16',.01)],.004,mat('ln',rough=.35,coat=.5,vcol=True),parent=h)
    if not female:
        r=np.random.default_rng(3); n=95000; x0=r.uniform(-.34,.03,n); ph=r.uniform(-np.pi,np.pi,n); rb=np.interp(x0,[-.34,-.1,.03],[.20,.17,.150]); cz=np.interp(x0,[-.34,0.,.03],[-.17,.0,.02]); p=np.c_[x0,rb*np.sin(ph),cz+rb*1.06*np.cos(ph)]
        m=n//150; ct=r.choice(n,m,replace=False); _,ix=cKDTree(p[ct]).query(p); dr=np.c_[np.full(n,-.42),np.sin(ph),np.cos(ph)*.95]+r.normal(0,.16,(m,3))[ix]+r.normal(0,.05,(n,3)); dr/=np.linalg.norm(dr,axis=1)[:,None]
        L=(.21+.13*np.clip(-np.cos(ph),0,1)+.05*np.clip(-x0*3,0,1))*r.uniform(.75,1.1,n); k=9; t=np.linspace(0,1,k)[None,:,None]; P=p[:,None]+(dr[:,None]*t+V(-.35,0,-.55)*t**2*.8)*L[:,None,None]; P=P*(1-.55*t**1.2)+(P[ct[ix]]+(p-p[ct[ix]])[:,None]*.4)*.55*t**1.2
        w=np.clip((-x0-.02)/.20+.25*np.clip(-np.cos(ph),0,1)+r.normal(0,.12,n),0,1)[:,None]; c=(srgb('#b06a28')*(1-w)+srgb('#44210f')*w)*r.uniform(.7,1.25,(n,1)); strands('manel',P,.0021,np.clip(c,0,1),M['hair'],h)
    return R
def elephant(loc,rotz=0,s=1,trunk=None,baby=False):
    R=empty('eleph',loc,rotz,s); c,d='#8b8780','#7a756e'
    P=[E((0,0,1.55),(1.0,.62,.68),c),E((.62,0,1.62),(.55,.52,.60),c,.25),E((-.62,0,1.5),(.55,.55,.66),c,.25)]
    for q in (-1,1): P+=[C((.68,q*.34,1.25),(.70,q*.36,.12),.23,.20,c,.12),E((.73,q*.36,.10),(.25,.225,.10),d,.05),C((-.72,q*.34,1.2),(-.76,q*.36,.12),.27,.20,c,.12),E((-.73,q*.36,.10),(.25,.225,.10),d,.05)]
    P+=[E((1.18,0,2.0),(.42,.38,.46),c,.22),E((1.08,0,2.32),(.30,.30,.18),c,.12)]
    tr=curve(trunk or [(1.45,0,1.90),(1.72,0,1.55),(1.78,0,1.05),(1.80,.02,.60),(2.0,.04,.38)],22); P+=chain(tr,np.linspace(.225,.075,22),c,.07); P+=chain(curve([(-1.05,0,1.75),(-1.22,.04,1.4),(-1.2,.08,1.0)],8),np.linspace(.06,.03,8),c,.05)
    wr=lambda X:.010*np.sin(X[...,2]*48+np.sin(X[...,0]*9+X[...,1]*7)*2.2)*np.clip(np.sin(X[...,0]*5.1+X[...,1]*6.3)+.4,0,1)
    for q in (-1,1): P+=[E((1.36,q*.32,2.02),(.075,.065,.060),d,.05)]
    o=sdf('ebody',P,.032,M['eskin'],disp=wr,parent=R)
    for q in (-1,1):
        a=np.linspace(0,1,30); b=np.linspace(0,1,40); A,Bb=np.meshgrid(a,b,indexing='ij'); an=-1.9+Bb*3.3; rr=(.70+.10*np.sin(an*2+1)-.12*np.cos(an))*A; Q=np.stack([1.0-.62*np.cos(an*.0)*0-.28*A-rr*np.cos(an)*.62,q*(.30+.42*A**.8+.045*np.sin(A*6+Bb*7)*A),2.16+rr*np.where(np.sin(an)>0,np.sin(an)*.55,np.sin(an)*1.05)-.12*A],-1)
        eo=grid_mesh('ear',Q if q>0 else Q[::-1],M['eskin'],R,col=np.tile(srgb('#8f8a83'),(30,40,1))); eo.modifiers.new('s','SOLIDIFY').thickness=.035; ss=eo.modifiers.new('ss','SUBSURF'); ss.levels=ss.render_levels=1
        eye('ee',(1.385,q*.345,2.02),.048,(.55,q*1,0),M['eyedk'],R)
        if not baby: tk=curve([(1.42,q*.20,1.66),(1.66,q*.26,1.42),(1.95,q*.27,1.42),(2.12,q*.24,1.58)],16); tube('tusk',tk,np.linspace(.062,.012,16),mat('ivory','#f0e6cf',rough=.3,coat=.4,sss=.1),R)
    return R
def giraffe(loc,rotz=0,s=1,n=150000,turn=0):
    R=empty('gir',loc,rotz,s); c='#dcae6a'; P=[E((0,0,2.05),(.62,.33,.38),c),E((.42,0,2.15),(.34,.30,.42),c,.18),E((-.45,0,2.0),(.34,.31,.38),c,.18)]
    nk=curve([(.55,0,2.35),(.85,0,2.95),(1.05,0,3.55),(1.18,0,4.10)],10); P+=chain(nk,np.linspace(.27,.115,10),c,.10)
    for q in (-1,1): P+=[C((.45,q*.17,1.85),(.46,q*.18,1.0),.13,.072,c,.08),C((.46,q*.18,1.0),(.48,q*.18,.10),.072,.052,'#ead2a4',.04),E((.51,q*.18,.05),(.085,.065,.055),'#4a3524',.02),E((-.46,q*.18,1.75),(.20,.13,.28),c,.08),C((-.48,q*.18,1.6),(-.56,q*.18,1.0),.12,.072,c,.05),C((-.56,q*.18,1.0),(-.52,q*.18,.10),.072,.052,'#ead2a4',.04),E((-.49,q*.18,.05),(.085,.065,.055),'#4a3524',.02)]
    P+=chain(curve([(-.76,0,2.1),(-.86,0,1.7),(-.84,0,1.3)],6),[.045,.035,.03,.025,.022,.02],c,.03)
    r=np.random.default_rng(8); pt=np.c_[r.uniform(-1.1,1.5,2600),r.uniform(-.5,.5,2600),r.uniform(.6,4.3,2600)]; keep=[]
    for x in pt:
        if all(np.linalg.norm((x-y))>.26*(1 if x[2]<2.6 else .72) for y in keep): keep.append(x)
    T=cKDTree(np.array(keep))
    def cf(p,c0): d,_=T.query(p,k=2); w=np.clip((d[:,1]-d[:,0]-.045)/.012,0,1)*np.clip((p[:,2]-.85)/.25,0,1); w=w[:,None]; return srgb('#ecd3a0')*(1-w)+srgb('#8a4a1e')*w
    b=sdf('gbody',P,.026,M['cloth'],parent=R); fur(b,n,.030,(-.3,0,-1),M['fur'],rad=.0022,lift=.15,jit=.12,clump=.1,droop=.02,colf=cf,tint=.08)
    m=6000; u=r.random(m)*9; i=u.astype(int); f=(u-i)[:,None]; q=nk[i]*(1-f)+nk[np.minimum(i+1,9)]*f; rd=np.interp(u,[0,9],[.27,.115]); p=q+np.c_[-rd*.93,r.normal(0,.012,m),rd*.35]; tt=np.linspace(0,1,5)[None,:,None]; strands('mane',p[:,None]+V(-.85,0,.5)*tt*.10,.003,np.tile(srgb('#6b3a1a'),(m,1))*r.uniform(.6,1.2,(m,1)),M['fur'],R)
    h=link(bpy.data.objects.new('gh',None),R); h.location=(1.22,0,4.22); h.rotation_euler=(0,0,turn); F=[E((0,0,0),(.17,.115,.125),c),C((.08,0,-.02),(.36,0,-.11),.085,.062,'#e2c08c',.06),E((.40,0,-.12),(.070,.072,.055),'#cfae86',.04)]
    for q in (-1,1): F+=[C((-.02,q*.045,.09),(-.05,q*.06,.24),.024,.020,c,.02),E((-.05,q*.06,.25),(.032,.032,.028),'#3a2414',.01),E((.445,q*.030,-.105),(.012,.009,.012),'#2a1a10',.006,sub=True),E((-.10,q*.16,.04),(.045,.085,.030),c,.02,rot=(q*.3,0,q*-.4)),E((.05,q*.095,.035),(.040,.030,.034),c,.02)]
    fo=sdf('gface',F,.0085,M['cloth'],parent=h); fur(fo,36000,.014,(-1,0,-.2),M['fur'],rad=.0012,lift=.15,jit=.12,clump=.1,droop=.02,mask=lambda p:1-np.exp(-((p[:,0]-.055)**2+(np.abs(p[:,1])-.115)**2+(p[:,2]-.035)**2)/.03**2)*.98)
    for q in (-1,1):
        eye('ge',(.052,q*.100,.036),.031,(.5,q*1,0),M['eyedk'],h); L=60; a=np.linspace(-1,1,L); strands('gl',(np.c_[.052+a*.03,np.full(L,q*.126),.052-a*a*.012])[:,None]+V(.1,q*.9,.35)*np.linspace(0,1,4)[None,:,None]*.030,.0012,np.tile(srgb('#1a100a'),(L,1)),M['hair'],h)
    return R
def zebra(loc,rotz=0,s=1,n=150000):
    R=empty('zeb',loc,rotz,s); c='#f1ece2'; P=[E((0,0,1.02),(.50,.25,.28),c),E((.36,0,1.06),(.24,.21,.29),c,.12),E((-.36,0,1.04),(.27,.25,.29),c,.12)]; P+=chain(curve([(.44,0,1.20),(.60,0,1.42),(.72,0,1.60)],6),np.linspace(.20,.125,6),c,.08)
    for q in (-1,1): P+=[C((.38,q*.13,.88),(.39,q*.13,.50),.095,.050,c,.05),C((.39,q*.13,.50),(.40,q*.13,.09),.050,.040,c,.03),E((.42,q*.13,.045),(.060,.048,.050),'#2a2420',.015),E((-.38,q*.14,.86),(.16,.10,.20),c,.06),C((-.40,q*.14,.72),(-.49,q*.14,.50),.085,.050,c,.04),C((-.49,q*.14,.50),(-.44,q*.14,.09),.050,.040,c,.03),E((-.42,q*.14,.045),(.060,.048,.050),'#2a2420',.015)]
    def cf(p,c0): x,y,z=p.T; fr=np.clip((x-.36)/.14,0,1); ph=np.where(z>.72,(x*36)*(1-fr)+fr*(13+z*34)+np.sin(z*9+x*3)*1.6-np.clip(z-1.2,0,1)*22*(1-fr),z*62+x*10); w=np.clip(np.sin(ph)*3.5+.4,0,1)[:,None]*np.clip((z-.10)/.05,0,1)[:,None]; return srgb('#f4efe6')*(1-w)+srgb('#17120f')*w
    b=sdf('zbody',P,.017,M['cloth'],parent=R); fur(b,n,.018,(-.6,0,-1),M['fur'],rad=.0014,lift=.12,jit=.1,clump=.05,droop=.02,colf=cf,tint=.05); r=np.random.default_rng(2)
    m=9000; u=r.random(m); nk=curve([(.36,0,1.34),(.50,0,1.55),(.66,0,1.74),(.80,0,1.80)],20); i=np.minimum((u*19).astype(int),18); f=(u*19-i)[:,None]; q=nk[i]*(1-f)+nk[i+1]*f+np.c_[np.zeros(m),r.normal(0,.012,m),np.zeros(m)-.02]; strands('zm',q[:,None]+(V(-.55,0,.85)+r.normal(0,.06,(m,3)))[:,None]*np.linspace(0,1,5)[None,:,None]*.12,.002,np.where((np.sin(u*46)>0)[:,None],srgb('#17120f'),srgb('#f4efe6')),M['fur'],R)
    m=2500; strands('zt',(V(-.62,0,1.15)+r.normal(0,.012,(m,3)))[:,None]+(V(-.22,0,-.62)+r.normal(0,.05,(m,3)))[:,None]*np.linspace(0,1,7)[None,:,None]**1.1,.0022,np.tile(srgb('#1d1714'),(m,1)),M['fur'],R)
    h=link(bpy.data.objects.new('zh',None),R); h.location=(.80,0,1.66); F=[E((0,0,0),(.125,.095,.115),c),C((.04,0,-.02),(.27,0,-.16),.085,.060,c,.05),E((.29,0,-.175),(.062,.060,.055),'#2a2422',.04)]
    for q in (-1,1): F+=[E((-.045,q*.060,.135),(.026,.024,.075),c,.02,rot=(q*-.25,0,0)),E((.055,q*.076,.020),(.034,.024,.028),c,.02),E((.325,q*.028,-.160),(.012,.009,.012),'#0a0808',.006,sub=True)]
    def cf2(p,c0): w=np.clip(np.sin(p[:,0]*52+p[:,2]*30+np.abs(p[:,1])*38)*3.5+.2,0,1)[:,None]*np.clip((.22-p[:,0])/.05,0,1)[:,None]; m=np.clip((p[:,0]-.20)/.05,0,1)[:,None]; k=srgb('#f4efe6')*(1-w)+srgb('#17120f')*w; return k*(1-m)+srgb('#2a2422')*m
    fo=sdf('zface',F,.0065,M['cloth'],parent=h); fur(fo,45000,.011,(-1,0,.4),M['fur'],rad=.0010,lift=.12,jit=.1,colf=cf2,tint=.05,droop=.01,mask=lambda p:1-np.exp(-((p[:,0]-.06)**2+(np.abs(p[:,1])-.09)**2+(p[:,2]-.022)**2)/.022**2)*.98)
    for q in (-1,1): eye('ze',(.058,q*.079,.022),.024,(.5,q,0),M['eyedk'],h)
    return R
def sheep(loc,rotz=0,s=1,col='#efe8da',n=70000):
    R=empty('sheep',loc,rotz,s); f='#4a3f38'; bd=sdf('sb',[E((0,0,.56),(.34,.24,.25),col),E((.26,0,.62),(.17,.17,.18),col,.1)],.02,M['cloth'],disp=lambda X:.022*np.sin(X[...,0]*38)*np.sin(X[...,1]*41)*np.sin(X[...,2]*36),parent=R)
    r=np.random.default_rng(4); p,N,_=surf(bd,n,None,4); m=n//45; ct=r.choice(n,m,replace=False); _,ix=cKDTree(p[ct]).query(p); ph=r.uniform(0,6.28,m)[ix][:,None]; t=np.linspace(0,1,9)[None,:]; a=np.cross(N,V(.3,.5,.8)); a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(N,a); L=.060
    P=p[:,None]+N[:,None]*t[...,None]*L+(a[:,None]*np.cos(t*9+ph)[...,None]+b[:,None]*np.sin(t*9+ph)[...,None])*.012; P=P*(1-.6*t[...,None])+(P[ct[ix]])*.6*t[...,None]; strands('wool',P,.0016,np.tile(srgb(col),(n,1))*r.uniform(.8,1.1,(n,1)),M['fur'],R)
    F=[E((.44,0,.78),(.105,.075,.085),f),C((.46,0,.77),(.58,0,.70),.066,.045,f,.04)]
    for q in (-1,1): F+=[E((.40,q*.115,.80),(.030,.065,.020),f,.02,rot=(q*-.35,0,0)),C((.18,q*.12,.40),(.19,q*.12,.05),.040,.032,f),C((-.18,q*.12,.40),(-.19,q*.12,.05),.040,.032,f)]
    fo=sdf('sf',F,.009,M['cloth'],parent=R); fur(fo,30000,.010,(-.5,0,-.8),M['fur'],rad=.0010,lift=.15,jit=.12)
    for q in (-1,1): eye('se',(.485,q*.058,.80),.019,(.6,q,0),M['eyedk'],R)
    return R
def dove(loc,rot=(0,0,0),s=1,flap=.5,branch=True):
    """pomba voando para +X"""
    R=empty('dove',loc,0,s); R.rotation_euler=rot; w=mat('dove',rough=.7,sheen=.4,vcol=True,sss=.15); c='#f7f5f0'
    sdf('db',[E((0,0,0),(.155,.068,.066),c,rot=(0,-.12,0)),E((.125,0,.045),(.065,.052,.055),c,.05),E((.175,0,.072),(.044,.036,.038),c,.03),C((.21,0,.072),(.238,0,.063),.011,.004,'#d98a5a',.006),E((-.15,0,-.02),(.10,.045,.025),c,.05)],.0045,w,parent=R)
    for q in (-1,1): ball('dey',(.188,q*.031,.080),.0065,M['black'],R,seg=16)
    fm=mat('feath','#faf8f4',rough=.65,sss=.25,sheen=.3)
    def feather(root,d,n,L,W,cv=.10):
        d=V(*d)/np.linalg.norm(d); n=V(*n); n=n-(n@d)*d; n/=np.linalg.norm(n); b=np.cross(n,d); u=np.linspace(0,1,14); v=np.linspace(-1,1,7); wd=W*np.sin(np.clip(u*1.02+.06,0,1)*np.pi)**.45*(1-.15*u); Q=np.array([[V(*root)+d*L*a+b*wd[i]*k-n*(cv*L*a*a+.10*W*k*k) for k in v] for i,a in enumerate(u)]); grid_mesh('f',Q,fm,R)
    for q in (-1,1):
        up=math.sin(flap); co=math.cos(flap)
        for row,(cnt,L0,L1,W,sp0,sp1,z) in enumerate([(17,.14,.30,.026,.06,.40,0),(13,.09,.15,.024,.05,.36,.006),(11,.06,.09,.022,.04,.30,.011)]):
            for i in range(cnt):
                f=i/(cnt-1); y=sp0+(sp1-sp0)*f; rt=V(.075-.03*f+.05*math.sin(f*3.1)-row*-.012, q*y*co, y*up+.03+z); an=.12+1.25*f**1.7; d=V(-math.cos(an),q*math.sin(an)*co,math.sin(an)*up); feather(rt,d,(0,-q*up,co),L0+(L1-L0)*(1-(1-f)**1.4) if row==0 else L0+(L1-L0)*f,W)
        sdf('wa',[C((.06,q*.03,.02),(.085,q*.20*co,.20*up+.03),.034,.022,c),C((.085,q*.20*co,.20*up+.03),(.055,q*.40*co,.40*up+.03),.022,.010,c,.02)],.006,w,parent=R)
    for i in range(9): f=(i-4)/4; feather((-.17,f*.018,-.022),(-1,f*.42,-.05),(0,0,1),.17-.02*abs(f),.024,.05)
    if branch:
        gm=mat('leaf','#6f8f4a',rough=.45,coat=.2,sss=.1); bp=curve([(.222,-.10,.045),(.226,0,.060),(.235,.10,.040),(.225,.17,.0)],14); tube('br',bp,.0035,M['leather'],R)
        r=np.random.default_rng(5)
        for i in range(13):
            for q in (-1,1): d=V(q*.8+r.normal(0,.2),.55*np.sign(bp[i][1]+.01),r.normal(.1,.35)); d/=np.linalg.norm(d); L=.055; u=np.linspace(0,1,9); v=np.linspace(-1,1,5); n=np.cross(d,(0,0,1)); n/=np.linalg.norm(n)+1e-6; Q=np.array([[bp[i]+d*L*a+n*.010*math.sin(math.pi*min(a+.05,1))*k+V(0,0,-.25)*L*a*a*.6 for k in v] for a in u]); grid_mesh('lf',Q,gm,R)
    return R
def chameleon(loc,rotz=0,s=1):
    R=empty('cham',loc,rotz,s); a,b='#5fa83a','#c9d95a'; P=[E((0,0,.10),(.135,.040,.062),a),E((.13,0,.125),(.060,.040,.045),a,.03),C((.15,0,.115),(.215,0,.105),.032,.017,b,.02),E((.095,0,.160),(.050,.012,.034),a,.03)]
    th=np.linspace(0,4.6*np.pi/2*1.9,40); sp=[(-.10,0,.10)]+[(-.215+(.085-.070*i/39)*np.cos(t+.3),0,.095-(.085-.070*i/39)*np.sin(t+.3)*-1) for i,t in enumerate(np.linspace(0,3.5*np.pi,40))]; P+=chain(sp,np.linspace(.026,.0055,len(sp)),a,.004)
    for q in (-1,1): P+=[E((.150,q*.032,.137),(.022,.018,.022),b,.008)]+[C((x,q*.03,.075),(x+.02,q*.075,.050),.013,.010,a,.012) for x in (.075,-.075)]+[C((x+.02,q*.075,.050),(x+.012,q*.050,.006),.010,.009,a,.008) for x in (.075,-.075)]
    o=sdf('cb',P,.0035,mat('chs',rough=.45,coat=.25,vcol=True,bump=(420,.8,.004)),[((x,y,.11),(.018,.06,.04),b,.8) for x in (-.08,-.03,.02,.065) for y in (-.03,.03)],lambda X:.0012*np.sin(X[...,0]*420)*np.sin(X[...,2]*400),R)
    for q in (-1,1): ball('ce',(.156,q*.050,.140),.0075,M['black'],R,seg=16)
    return R
_m0=mats
def mats():
    _m0(); M['eyelion']=eyemat('eyelion','#a86a1c',.3,.68); e=mat('eskin',rough=.75,vcol=True); nt=e.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); v=nt.nodes.new('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=16; n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=9; n.inputs['Detail'].default_value=8; mr=nt.nodes.new('ShaderNodeMath'); mr.operation='MULTIPLY_ADD'; mr.inputs[1].default_value=1.2; b=nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.55; b.inputs['Distance'].default_value=.03; L=nt.links.new
    L(tc.outputs['Object'],v.inputs['Vector']); L(tc.outputs['Object'],n.inputs['Vector']); L(v.outputs['Distance'],mr.inputs[0]); L(n.outputs[0],mr.inputs[2]); L(mr.outputs[0],b.inputs['Height']); L(b.outputs[0],nt.nodes['Principled BSDF'].inputs['Normal']); M['eskin']=e
def dup(R,loc,rotz=0,s=1):
    """copia instanciada (mesma malha, pouca memoria)"""
    mp={}
    for o in [R]+list(R.children_recursive): c=o.copy(); link(c); mp[o]=c
    for o,c in mp.items():
        if o.parent in mp: c.parent=mp[o.parent]
    c=mp[R]; c.location=loc; c.rotation_euler=(0,0,rotz); c.scale=(s,)*3; return c
