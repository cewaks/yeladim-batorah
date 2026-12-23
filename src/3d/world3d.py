from chars import *
def noise2(x,y,seed=0,oct=5):
    r=np.random.default_rng(seed); o=np.zeros_like(x); a=1.; f=1.
    for _ in range(oct):
        g=r.random((64,64)); X=x*f; Y=y*f; i=np.floor(X).astype(int); j=np.floor(Y).astype(int); u=X-i; v=Y-j; u=u*u*(3-2*u); v=v*v*(3-2*v); G=lambda p,q:g[p%64,q%64]
        o+=a*((G(i,j)*(1-u)+G(i+1,j)*u)*(1-v)+(G(i,j+1)*(1-u)+G(i+1,j+1)*u)*v-.5); a*=.5; f*=2.
    return o
def woodmat(name='wood',c1='#6a4224',c2='#b07a48',rough=.62,wet=0,sc=1):
    m=mat(name,rough=rough,coat=wet); nt=m.node_tree; N=nt.nodes.new; L=nt.links.new; b=nt.nodes['Principled BSDF']; a=N('ShaderNodeAttribute'); a.attribute_name='grain'; c=N('ShaderNodeAttribute'); c.attribute_name='Col'
    mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.9*sc,16*sc,1); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.; n.inputs['Detail'].default_value=9; n.inputs['Roughness'].default_value=.62; n.inputs['Distortion'].default_value=.9
    r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.32; e[0].color=(*srgb(c1),1); e[1].position=.70; e[1].color=(*srgb(c2),1); mx=N('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1
    bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.45; bp.inputs['Distance'].default_value=.02
    L(a.outputs['Vector'],mp.inputs[0]); L(mp.outputs[0],n.inputs['Vector']); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],mx.inputs[6]); L(c.outputs['Color'],mx.inputs[7]); L(mx.outputs[2],b.inputs['Base Color']); L(n.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
class Planks:
    def __init__(s,seed=1): s.v=[];s.f=[];s.g=[];s.c=[];s.n=0;s.r=np.random.default_rng(seed)
    def strip(s,Pin,N,th):
        """Pin (nu,nv,3) face externa; N normal para fora (mesma forma); vira tabua com espessura"""
        nu,nv=Pin.shape[:2]; tint=s.r.uniform(.68,1.18)*np.array([1,s.r.uniform(.95,1.03),s.r.uniform(.88,1.05)]); o=s.r.uniform(0,40); ln=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Pin[:,0],axis=0),axis=1))]; wd=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Pin[nu//2],axis=0),axis=1))]
        gr=np.stack([np.broadcast_to((ln+o)[:,None],(nu,nv)),np.broadcast_to((wd+o*3)[None],(nu,nv)),np.full((nu,nv),o)],-1)
        A=Pin; Bk=Pin-N*th; base=s.n
        for X in (A,Bk): s.v.append(X.reshape(-1,3)); s.g.append(gr.reshape(-1,3)); s.c.append(np.tile(tint,(nu*nv,1)))
        q=lambda i,j,k:base+k*nu*nv+i*nv+j
        for i in range(nu-1):
            for j in range(nv-1): s.f+= [(q(i,j,0),q(i+1,j,0),q(i+1,j+1,0),q(i,j+1,0)),(q(i,j,1),q(i,j+1,1),q(i+1,j+1,1),q(i+1,j,1))]
            s.f+=[(q(i,0,0),q(i,0,1),q(i+1,0,1),q(i+1,0,0)),(q(i,nv-1,0),q(i+1,nv-1,0),q(i+1,nv-1,1),q(i,nv-1,1))]
        for j in range(nv-1): s.f+=[(q(0,j,0),q(0,j+1,0),q(0,j+1,1),q(0,j,1)),(q(nu-1,j,0),q(nu-1,j,1),q(nu-1,j+1,1),q(nu-1,j+1,0))]
        s.n+=2*nu*nv
    def beam(s,a,b,w,h,up=(0,0,1)):
        a,b=V(*a),V(*b); d=(b-a)/np.linalg.norm(b-a); u=V(*up); x=np.cross(d,u); x/=np.linalg.norm(x); n=np.cross(x,d)
        P=np.array([[p-x*w/2+n*h/2,p+x*w/2+n*h/2] for p in (a,(a+b)/2,b)]); s.strip(P,np.broadcast_to(n,P.shape),h)
    def wall(s,o,u,v,n,wd=.3,th=.06,gap=.012,L=5.,holes=()):
        """painel: o origem, u direcao das tabuas (comprimento total), v direcao transversal, n normal"""
        o,u,v,n=(V(*k) for k in (o,u,v,n)); lu,lv=np.linalg.norm(u),np.linalg.norm(v); u/=lu; v/=lv; k=max(int(round(lv/wd)),1); w=lv/k
        for i in range(k):
            x=0.; cuts=[]
            for (a0,a1,b0,b1) in holes:
                if b0<(i+.5)*w<b1: cuts.append((a0,a1))
            segs=[]; cur=0
            for a0,a1 in sorted(cuts): segs.append((cur,a0)); cur=a1
            segs.append((cur,lu))
            for sa,sb in segs:
                x=sa
                first=True
                while x<sb-.05:
                    l=L*s.r.uniform(.6,1.1) if not first else L*s.r.uniform(.3,1); first=False; e=min(x+l,sb); 
                    if sb-e<.4: e=sb
                    of=s.r.uniform(-.25,.25)*th; P=np.array([[o+u*t+v*(i*w+gap/2)+n*of,o+u*t+v*((i+1)*w-gap/2)+n*of] for t in np.linspace(x+gap/2,e-gap/2,3)]); s.strip(P,np.broadcast_to(n,P.shape),th); x=e
    def build(s,name,m,parent=None,bevel=.006):
        o=mesh(name,np.concatenate(s.v),s.f,np.concatenate(s.c),m,parent,False); at=o.data.attributes.new('grain','FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',np.concatenate(s.g).astype(np.float32).ravel())
        if bevel: b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=2; b.limit_method='ANGLE'
        return o
def hullf(L=50.,W=4.6,H=6.6):
    def f(sx,t):
        a=np.abs(sx); hw=W*np.clip(1-a**2.8,0,1)**.55+.05; zk=4.2*a**7; zt=H+1.7*a**3.2; return np.stack([sx*L/2*(1+.045*t),hw*np.clip(t,0,1)**.42,zk+(zt-zk)*t],-1)
    return f
def ark(loc=(0,0,0),rotz=0,s=1,door=True,wood=None,unfinished=False,ramp=True,L=50.):
    """arca de tabuas; casco ao longo de X; porta no lado -Y"""
    R=empty('ark',loc,rotz,s); w=wood or woodmat(); dk=mat('dark','#0d0805',rough=1); f=hullf(L); p=Planks(3); rows=17; ts=np.linspace(0.02,1,rows+1)
    dx0,dx1=-2.0,2.0
    for sd in (-1,1):
        for i in range(rows):
            x=-1.
            while x<.999:
                e=min(x+p.r.uniform(.12,.24),1.); e=1. if 1-e<.06 else e
                segs=[(x,e)]
                zc=f(np.array([(x+e)/2]),np.array([(ts[i]+ts[i+1])/2]))[0,2]
                if door and sd==-1 and 1.5<zc<5.4:
                    a,b=dx0/(L/2),dx1/(L/2); segs=[(max(x,b),e)] if x<b and e>b and x>=a else [(x,min(e,a))] if x<a and e>a and e<=b else [(x,a),(b,e)] if x<a and e>b else [] if x>=a and e<=b else [(x,e)]
                for sa,sb in segs:
                    if sb-sa<.004: continue
                    U=np.linspace(sa+.0004,sb-.0004,8); T=np.linspace(ts[i]-.012,ts[i+1]-.002,4); A,Bq=np.meshgrid(U,T,indexing='ij'); P=f(A,Bq); d1=f(A+1e-3,Bq)-P; d2=f(A,Bq+1e-3)-P; N=np.cross(d2,d1); N/=np.linalg.norm(N,axis=-1,keepdims=True); N*=np.where(N[...,1:2]<0,-1,1)
                    P=P+N*(.10*(1-(Bq-ts[i])/(ts[i+1]-ts[i]))[...,None]+p.r.uniform(-.015,.015)); P[...,1]*=sd; N=N.copy(); N[...,1]*=sd; 
                    if sd==-1: P=P[::-1]; N=N[::-1]
                    p.strip(P,N,.12)
                x=e
    # fundo escuro interno para nao vazar luz
    U=np.linspace(-.985,.985,60); T=np.linspace(0.02,.99,24); A,Bq=np.meshgrid(U,T,indexing='ij')
    for sd in (-1,1): P=f(A,Bq); P[...,1]=(P[...,1]-.30).clip(0)*sd; grid_mesh('in',P,dk,R)
    # nervuras e amurada
    for x in np.linspace(-.9,.9,19):
        if door and abs(x*L/2)<2.6: continue
        for sd in (-1,1):
            P=f(np.full(12,x),np.linspace(.03,1.05,12)); d=f(np.full(12,x),np.linspace(.03,1.05,12)+1e-3)-P; N=np.stack([np.zeros(12),d[:,2],-d[:,1]],-1); N/=np.linalg.norm(N,axis=1)[:,None]; P=P+N*.24; P[:,1]*=sd; N[:,1]*=sd; Q=np.stack([P-V(.14,0,0),P+V(.14,0,0)],1); Nn=np.repeat(N[:,None],2,1); p.strip(Q if sd>0 else Q[:,::-1],Nn,.20)
    for sd in (-1,1):
        U=np.linspace(-1,1,60); P=f(U,np.full(60,1.0)); P[:,1]*=sd; 
        for a,b in zip(range(0,59,6),range(6,60,6)): 
            q=P[a:b+1]; Q=np.stack([q+V(0,-.28,.10),q+V(0,.28,.10)],1); p.strip(Q,np.broadcast_to(V(0,0,1),Q.shape),.22)
    p.wall((-L*.37,-3.9,6.35),(L*.74,0,0),(0,7.8,0),(0,0,1),.4,.12); p.wall((-L*.47,-1.2,6.75),(L*.94,0,0),(0,2.4,0),(0,0,1),.4,.12)
    # cabines em dois andares
    def cabin(x0,x1,y,z0,z1,nw):
        W=(x1-x0); wh=1.0; hs=[(z1-z0-1.75,z1-z0-.70,i*W/nw+W/nw/2-.45,i*W/nw+W/nw/2+.45) for i in range(nw)]
        for sd in (-1,1): p.wall((x0,sd*y,z0),(0,0,z1-z0),(W,0,0),(0,sd,0),.32,.10,holes=hs)
        for sd,x in ((-1,x0),(1,x1)): p.wall((x,-y,z0),(0,0,z1-z0),(0,2*y,0),(sd,0,0),.32,.10)
        mesh('cb',[(x0+.15,-y+.2,z0),(x1-.15,-y+.2,z0),(x1-.15,y-.2,z0),(x0+.15,y-.2,z0),(x0+.15,-y+.2,z1),(x1-.15,-y+.2,z1),(x1-.15,y-.2,z1),(x0+.15,y-.2,z1)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],None,dk,R,False)
        for sd in (-1,1):
            for i in range(nw):
                c=x0+i*W/nw+W/nw/2
                for a,b in (((c-.55,z1-.65),(c+.55,z1-.65)),((c-.55,z1-1.80),(c+.55,z1-1.80))): p.beam((a[0],sd*(y+.06),a[1]),(b[0],sd*(y+.06),b[1]),.14,.14)
                for x in (c-.5,c+.5): p.beam((x,sd*(y+.06),z1-1.8),(x,sd*(y+.06),z1-.62),.14,.14,(0,1,0))
    def roof(x0,x1,y,z,h,ov=.7):
        n=11; sl=math.hypot(y+ov,h); 
        for sd in (-1,1):
            for i in range(n):
                f0,f1=i/n,(i+1.25)/n; x=x0-ov
                while x<x1+ov-.05:
                    e=min(x+p.r.uniform(.35,.6),x1+ov); a=V(x+.01,sd*(y+ov)*(1-f0),z+h*f0-.25*(1-f0)); P=lambda xx,ff:V(xx,sd*(y+ov)*(1-ff),z-.25+(h+.25)*ff); nn=V(0,sd*h,y+ov); nn/=np.linalg.norm(nn); up=.10
                    Q=np.array([[P(xx,f0)+nn*(up+.05),P(xx,min(f1,1))+nn*.05] for xx in np.linspace(x+.01,e-.01,3)]); Q=Q if sd<0 else Q[::-1]; p.strip(Q,np.broadcast_to(nn,Q.shape),.06); x=e
        p.beam((x0-ov-.1,0,z+h+.12),(x1+ov+.1,0,z+h+.12),.35,.25)
        for x in (x0,x1): mesh('gb',[(x,-y,z-.05),(x,y,z-.05),(x,0,z+h)],[(0,1,2)],None,w2,R,False)
    w2=mat('gable','#6f4828',rough=.8)
    if not unfinished: cabin(-17,17,3.5,6.4,10.2,10); roof(-17,17,3.5,10.2,2.0); cabin(-5.5,5.5,2.0,11.3,13.6,4); roof(-5.5,5.5,2.0,13.6,1.4,.5)
    else:
        cabin(-17,4,3.5,6.4,10.2,6); roof(-17,3.4,3.5,10.2,2.0)
        for x in np.linspace(5.6,17,6):
            for sd in (-1,1): p.beam((x,sd*3.5,6.4),(x,sd*3.5,10.4),.26,.26,(0,1,0)); p.beam((x,sd*4.1,10.1),(x,0,12.3),.22,.22,(1,0,0))
        for sd in (-1,1): p.beam((4,sd*3.5,10.4),(17.4,sd*3.5,10.4),.26,.26)
        p.beam((4,0,12.3),(17.6,0,12.3),.26,.26)
    if door:
        yd=-4.62
        for x in (dx0-.1,dx1+.1): p.beam((x,yd-.05,1.2),(x,yd-.20,5.75),.36,.40,(0,1,0))
        p.beam((dx0-.5,yd-.15,5.65),(dx1+.5,yd-.15,5.65),.42,.42); 
        if ramp:
            a=V(0,yd+.4,1.55); b=V(0,yd-8.2,.12); d=b-a; n=np.cross(d,V(1,0,0)); n/=np.linalg.norm(n); n=n if n[2]>0 else -n; p.wall(a+V(-1.9,0,0),(3.8,0,0),d,n,.34,.12,L=9); 
            for x in (-1.7,1.7): p.beam(a+V(x,0,-.2),b+V(x,0,-.2),.25,.3)
            for i in range(1,18): c=a+d*i/18+n*.05; p.beam(c+V(-1.8,0,0),c+V(1.8,0,0),.09,.07,n)
    p.build('arkw',w,R,.012); return R
def ground(hf,ext,col1='#6f8f3f',col2='#a98d55',res=260,seed=1):
    x0,x1,y0,y1=ext; a=np.linspace(0,1,res); X,Y=np.meshgrid(x0+(x1-x0)*a,y0+(y1-y0)*a**1.6,indexing='ij'); Z=hf(X,Y); k=np.clip(noise2(X*.25,Y*.25,seed+5)+.5+.4*noise2(X*2.1,Y*2.1,seed+9),0,1)[...,None]; o=grid_mesh('ground',np.stack([X,Y,Z],-1),mat('soil',rough=.95,vcol=True,bump=(9,.7,.06)),col=srgb(col1)*k*.55+srgb(col2)*(1-k)); return o
def grass(hf,cam,n=160000,far=26,fov=.75,col=('#5f8a2f','#9bb04a','#c7b15e'),h=.16,seed=2,avoid=None,dirv=(0,1)):
    r=np.random.default_rng(seed); d=1.0+far*r.random(n)**1.7; a=r.uniform(-fov,fov,n); D=V(*dirv); D/=np.linalg.norm(D); x=cam[0]+d*(D[0]*np.cos(a)-D[1]*np.sin(a)); y=cam[1]+d*(D[1]*np.cos(a)+D[0]*np.sin(a)); dn=noise2(x*.5,y*.5,seed)+.5; k=dn>r.uniform(.05,.75,n)
    if avoid is not None: k&=~avoid(x,y)
    x,y,d,dn=x[k],y[k],d[k],dn[k]; m=len(x); z=hf(x,y); H=h*r.uniform(.45,1.35,m)*(.6+dn); t=np.linspace(0,1,5)[None,:,None]; ln=r.normal(0,.35,(m,3))+V(.18,0,0); ln[:,2]=0; P=np.c_[x,y,z][:,None]+(V(0,0,1)*t+ln[:,None]*t**2)*H[:,None,None]; c=np.array([srgb(q) for q in col]); w=r.random((m,1)); C=c[0]*(1-w)+c[1]*w; C=np.where(r.random((m,1))<.16,c[2],C)*r.uniform(.6,1.25,(m,1))
    g=mat('grass',rough=.55,vcol=True,trans=0); strands('grass',P,.0022+.00028*d,C,g)
    fl=r.random(m)<.004
    if fl.sum(): 
        for cc,fm in (('#e8483a',.0),('#f4d13a',.33),('#f2efe6',.66)):
            s=fl&(np.abs((x*7.3)%1-fm-.16)<.17)
            if s.sum(): Q=P[s,-1]; v=[];f=[]
            else: continue
            for q in Q:
                b=len(v); 
                for i in range(6): an=i*math.pi/3; v+= [q+V(math.cos(an)*.018,math.sin(an)*.018,.006),]
                v+=[q]; f+=[(b+i,b+(i+1)%6,b+6) for i in range(6)]
            mesh('fl',v,f,None,mat('flw',cc,rough=.6,sss=.2))
def tree(loc,s=1,kind='olive',seed=1,n=9000):
    r=np.random.default_rng(seed); R=empty('tree',loc,r.uniform(0,6),s); bm=mat('bark','#5d4a38',rough=.95,bump=(14,1,.05)); tip=[]
    tr=curve([(0,0,-.1),(.10,.05,.9),(-.05,.1,1.7),(.05,.0,2.3)],10); tube('tr',tr,np.linspace(.26,.12,10),bm,R)
    if kind=='olive':
        for i in range(9): a=i*2.4; e=V(math.cos(a)*r.uniform(.8,1.5),math.sin(a)*r.uniform(.8,1.5),r.uniform(2.6,3.7)); tube('br',curve([tr[-2-i%3],(tr[-1]+e)/2+r.normal(0,.12,3),e],8),np.linspace(.09,.02,8),bm,R); tip.append((e,r.uniform(.6,.95)))
        cl=('#5f7a3a','#8fa65e')
    else: tip=[(V(0,0,1.0+i*.55),.62*(1-i/11)) for i in range(10)]; cl=('#2f5a2a','#4c7a35')
    c=np.array([t[0] for t in tip]); q=np.array([t[1] for t in tip]); i=r.integers(0,len(tip),n); d=r.normal(0,1,(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; p=c[i]+d*(q[i]*r.random(n)**.38)[:,None]*V(1,1,.75); u=r.normal(0,1,(n,3)); u/=np.linalg.norm(u,axis=1)[:,None]; w=np.cross(u,d); w/=np.linalg.norm(w,axis=1)[:,None]+1e-9; l=r.uniform(.05,.11,n)[:,None]; v=np.stack([p-u*l,p+w*l*.32,p+u*l,p-w*l*.32],1).reshape(-1,3); f=np.arange(4*n).reshape(-1,4).tolist(); k=r.random((n,1)); col=np.repeat((srgb(cl[0])*(1-k)+srgb(cl[1])*k)*r.uniform(.6,1.2,(n,1)),4,0); mesh('lv',v,f,col,mat('leaf',rough=.5,vcol=True,sss=.0),R,False); return R
def sky(zen='#3f7fc4',hor='#cfe3f2',cloud='#ffffff',shade='#8fa3b8',amt=.52,st=1.,scale=1.6,seed=0.,glow=None,soft=.16):
    """glow=(direcao, cor, forca)"""
    w=bpy.data.worlds.new('sky'); bpy.context.scene.world=w; w.use_nodes=True; nt=w.node_tree; N=nt.nodes.new; L=nt.links.new; bg=nt.nodes['Background']; tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Generated'],sp.inputs[0])
    r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=0; e[0].color=(*srgb(hor),1); e[1].position=.62; e[1].color=(*srgb(zen),1); L(sp.outputs[2],r.inputs[0])
    ad=N('ShaderNodeMath'); ad.operation='ADD'; ad.inputs[1].default_value=.16; ab=N('ShaderNodeMath'); ab.operation='ABSOLUTE'; L(sp.outputs[2],ab.inputs[0]); L(ab.outputs[0],ad.inputs[0]); dv=N('ShaderNodeVectorMath'); dv.operation='DIVIDE'; cb=N('ShaderNodeCombineXYZ'); 
    for i in range(3): L(ad.outputs[0],cb.inputs[i])
    L(tc.outputs['Generated'],dv.inputs[0]); L(cb.outputs[0],dv.inputs[1])
    def cl(off):
        a=N('ShaderNodeVectorMath'); a.operation='ADD'; a.inputs[1].default_value=(seed+off,seed*1.7+off*.6,seed); L(dv.outputs[0],a.inputs[0]); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=12; n.inputs['Roughness'].default_value=.56; L(a.outputs[0],n.inputs['Vector']); return n.outputs[0]
    n1,n2=cl(0),cl(.10); m=N('ShaderNodeMapRange'); m.inputs[1].default_value=amt; m.inputs[2].default_value=amt+soft; m.interpolation_type='SMOOTHSTEP'; L(n1,m.inputs[0]); fz=N('ShaderNodeMapRange'); fz.inputs[1].default_value=.0; fz.inputs[2].default_value=.10; L(sp.outputs[2],fz.inputs[0]); mu=N('ShaderNodeMath'); mu.operation='MULTIPLY'; L(m.outputs[0],mu.inputs[0]); L(fz.outputs[0],mu.inputs[1])
    s2=N('ShaderNodeMapRange'); s2.inputs[1].default_value=amt-.06; s2.inputs[2].default_value=amt+.24; L(n2,s2.inputs[0]); cc=N('ShaderNodeMix'); cc.data_type='RGBA'; cc.inputs[6].default_value=(*srgb(cloud),1); cc.inputs[7].default_value=(*srgb(shade),1); L(s2.outputs[0],cc.inputs[0])
    mx=N('ShaderNodeMix'); mx.data_type='RGBA'; L(mu.outputs[0],mx.inputs[0]); L(r.outputs[0],mx.inputs[6]); L(cc.outputs[2],mx.inputs[7]); out=mx.outputs[2]
    if glow:
        d,c,f=glow; dt=N('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; q=Vector(d).normalized(); dt.inputs[1].default_value=q; L(tc.outputs['Generated'],dt.inputs[0]); pw=N('ShaderNodeMath'); pw.operation='POWER'; mxx=N('ShaderNodeMath'); mxx.operation='MAXIMUM'; mxx.inputs[1].default_value=0; L(dt.outputs['Value'],mxx.inputs[0]); L(mxx.outputs[0],pw.inputs[0]); pw.inputs[1].default_value=14; g=N('ShaderNodeMix'); g.data_type='RGBA'; g.blend_type='ADD'; ml=N('ShaderNodeMath'); ml.operation='MULTIPLY'; ml.inputs[1].default_value=f; L(pw.outputs[0],ml.inputs[0]); L(ml.outputs[0],g.inputs[0]); L(out,g.inputs[6]); g.inputs[7].default_value=(*srgb(c),1); g.clamp_factor=False; out=g.outputs[2]
    L(out,bg.inputs[0]); bg.inputs[1].default_value=st; return w
def rainbow(c,R,w,face,st=.55,al=.42):
    """arco no plano perpendicular a 'face'"""
    a=np.linspace(-.12,np.pi+.12,160); b=np.linspace(0,1,40); f=V(*face)/np.linalg.norm(face); x=np.cross(V(0,0,1),f); x/=np.linalg.norm(x); A,Bb=np.meshgrid(a,b,indexing='ij'); P=V(*c)+(x*np.cos(A)[...,None]+V(0,0,1)*np.sin(A)[...,None])*(R+w*Bb)[...,None]
    cs=np.array([srgb(k) for k in ('#7a3fd0','#3b50e0','#2f9be8','#35c060','#f5e23a','#ff9a2a','#ff3a2f')]); t=np.clip((Bb-.12)/.76,0,1)*6; i=np.minimum(t.astype(int),5); fr=(t-i)[...,None]; C=cs[i]*(1-fr)+cs[i+1]*fr; al_=np.clip(Bb/.2,0,1)*np.clip((1-Bb)/.2,0,1)*al
    o=grid_mesh('rb',P,None,None,col=C); at=o.data.attributes.new('al','FLOAT','POINT'); at.data.foreach_set('value',al_.astype(np.float32).ravel()); m=bpy.data.materials.new('rb'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new; e=N('ShaderNodeEmission'); e.inputs[1].default_value=st; k=N('ShaderNodeAttribute'); k.attribute_name='Col'; h=N('ShaderNodeAttribute'); h.attribute_name='al'; tr=N('ShaderNodeBsdfTransparent'); mx=N('ShaderNodeMixShader'); ot=N('ShaderNodeOutputMaterial'); L(k.outputs['Color'],e.inputs[0]); L(h.outputs['Fac'],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(e.outputs[0],mx.inputs[2]); L(mx.outputs[0],ot.inputs[0]); o.data.materials.append(m); o.visible_shadow=False; o.visible_diffuse=False; return o
def ocean(size=120,amp=.8,wind=14,chop=1.1,seed=3,res=14,col='#0b3a4a',rep=3,foam=0.,rough=.06,t=1.):
    bpy.ops.mesh.primitive_plane_add(size=1); o=bpy.context.object; m=o.modifiers.new('oc','OCEAN'); m.geometry_mode='GENERATE'; m.repeat_x=m.repeat_y=rep; m.spatial_size=size; m.resolution=res; m.viewport_resolution=res; m.wave_scale=amp; m.wind_velocity=wind; m.choppiness=chop; m.random_seed=seed; m.time=t; m.wave_scale_min=.01
    w=mat('water',col,rough=rough,trans=0,ior=1.333); nt=w.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Specular IOR Level'].default_value=.6
    n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.2; n.inputs['Detail'].default_value=8; tc=nt.nodes.new('ShaderNodeTexCoord'); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.25; bp.inputs['Distance'].default_value=.15; nt.links.new(tc.outputs['Object'],n.inputs['Vector']); nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    if foam:
        m.use_foam=True; m.foam_coverage=foam; m.foam_layer_name='foam'; a=nt.nodes.new('ShaderNodeAttribute'); a.attribute_name='foam'; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(*srgb(col),1); mx.inputs[7].default_value=(.8,.86,.88,1); ml=nt.nodes.new('ShaderNodeMath'); ml.operation='MULTIPLY'; ml.use_clamp=True; n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=3; n2.inputs['Detail'].default_value=8; nt.links.new(tc.outputs['Object'],n2.inputs['Vector']); r=nt.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=.42; r.inputs[2].default_value=.62; nt.links.new(n2.outputs[0],r.inputs[0]); nt.links.new(a.outputs['Fac'],ml.inputs[0]); nt.links.new(r.outputs[0],ml.inputs[1]); nt.links.new(ml.outputs[0],mx.inputs[0]); nt.links.new(mx.outputs[2],b.inputs['Base Color'])
    o.data.materials.append(w); m.geometry_mode='GENERATE'; return o
def save(path):
    """imagem final + mapa de profundidade"""
    s=bpy.context.scene; bpy.context.view_layer.use_pass_z=True; s.render.filepath=path+'_tmp.exr'; im=s.render.image_settings
    if hasattr(im,'media_type'): im.media_type='MULTI_LAYER_IMAGE'
    im.file_format='OPEN_EXR_MULTILAYER'; im.color_depth='16'; bpy.ops.render.render(write_still=True)
    if hasattr(im,'media_type'): im.media_type='IMAGE'
    im.file_format='PNG'; im.color_depth='8'; bpy.data.images['Render Result'].save_render(path+'.png',scene=s)
