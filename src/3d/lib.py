"""Modelagem por campos de distancia (SDF) + fios de cabelo/pelo, para renderizar no Cycles."""
import bpy, math, numpy as np
from mathutils import Vector, Matrix, Euler
from skimage.measure import marching_cubes
from scipy.ndimage import map_coordinates
from scipy.spatial import cKDTree
rng = np.random.default_rng(7)
V = lambda *a: np.array(a, float)
def srgb(h):
    if not isinstance(h, str): return np.array(h, float)
    h = h.lstrip('#'); c = np.array([int(h[i:i+2], 16) for i in (0, 2, 4)]) / 255.
    return np.where(c <= .04045, c/12.92, ((c+.055)/1.055)**2.4)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def link(o, parent=None):
    bpy.context.scene.collection.objects.link(o)
    if parent: o.parent = parent
    return o
def empty(name, loc=(0,0,0), rotz=0, s=1):
    e = link(bpy.data.objects.new(name, None)); e.location = loc; e.rotation_euler = (0,0,rotz); e.scale = (s,)*3; return e

# ---------- SDF ----------
def rotm(r): return np.array(Euler(r).to_matrix()) if r is not None else np.eye(3)
class E:  # elipsoide
    def __init__(s, c, r, col, k=.03, rot=None, sub=False): s.c=V(*c); s.r=V(*(r if hasattr(r,'__len__') else (r,)*3)); s.col=srgb(col); s.k=k; s.R=rotm(rot); s.sub=sub
    def d(s, P):
        q = (P - s.c) @ s.R
        k0 = np.linalg.norm(q/s.r, axis=-1); k1 = np.linalg.norm(q/(s.r**2), axis=-1)
        return k0*(k0-1)/np.maximum(k1, 1e-9)
    def bb(s): m=s.r.max(); return s.c-m, s.c+m
class C:  # capsula conica
    def __init__(s, a, b, ra, rb, col, k=.03, sub=False): s.a=V(*a); s.b=V(*b); s.ra=ra; s.rb=rb; s.col=srgb(col); s.k=k; s.sub=sub
    def d(s, P):
        ba = s.b-s.a; pa = P-s.a; h = np.clip(pa@ba/max(ba@ba,1e-12),0,1)
        return np.linalg.norm(pa-h[...,None]*ba, axis=-1)-(s.ra+(s.rb-s.ra)*h)
    def bb(s): m=max(s.ra,s.rb); return np.minimum(s.a,s.b)-m, np.maximum(s.a,s.b)+m
class B:  # caixa arredondada
    def __init__(s, c, h, r, col, k=.02, rot=None, sub=False): s.c=V(*c); s.h=V(*h); s.r=r; s.col=srgb(col); s.k=k; s.R=rotm(rot); s.sub=sub
    def d(s, P):
        q=np.abs((P-s.c)@s.R)-s.h+s.r
        return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-s.r
    def bb(s): m=np.linalg.norm(s.h); return s.c-m, s.c+m
def chain(pts, rs, col, k=.03, sub=False):
    return [C(pts[i], pts[i+1], rs[i], rs[i+1], col, k, sub) for i in range(len(pts)-1)]
def curve(pts, n=10):
    pts=np.array(pts,float); t=np.linspace(0,len(pts)-1,n); out=[]
    P=np.vstack([2*pts[0]-pts[1],pts,2*pts[-1]-pts[-2]])
    for u in t:
        i=min(int(u),len(pts)-2); f=u-i; a,b,c,d=P[i:i+4]
        out.append(.5*((2*b)+(-a+c)*f+(2*a-5*b+4*c-d)*f*f+(-a+3*b-3*c+d)*f**3))
    return np.array(out)
def field(parts, P):
    D=None
    for p in parts:
        d=p.d(P)
        if D is None: D=d; Cc=np.broadcast_to(p.col,P.shape).copy(); continue
        k=max(p.k,1e-5)
        if p.sub:
            h=np.clip(.5-.5*(D+d)/k,0,1); D=D*(1-h)+(-d)*h+k*h*(1-h); w=h
        else:
            h=np.clip(.5+.5*(d-D)/k,0,1); D=d*(1-h)+D*h-k*h*(1-h); w=1-h
        Cc=Cc*(1-w[...,None])+p.col*w[...,None]
    return D,Cc
def sdf(name, parts, res=.01, mat=None, paint=(), disp=None, parent=None, pad=.03):
    parts=[q for p in parts for q in (p if isinstance(p,list) else [p])]
    bbs=[p.bb() for p in parts if not p.sub]; lo=np.min([b[0] for b in bbs],0)-pad; hi=np.max([b[1] for b in bbs],0)+pad
    n=np.ceil((hi-lo)/res).astype(int)+1
    ax=[lo[i]+np.arange(n[i])*res for i in range(3)]
    D=np.empty(n,np.float32)
    for i0 in range(0,n[0],24):
        P=np.stack(np.meshgrid(ax[0][i0:i0+24],ax[1],ax[2],indexing='ij'),-1)
        d=field(parts,P)[0]
        if disp is not None: d=d+disp(P)
        D[i0:i0+24]=d
    v,f,_,_=marching_cubes(D,0,spacing=(res,)*3); v=v+lo
    _,col=field(parts,v)
    for c,r,cc,st in paint:
        w=np.exp(-(np.linalg.norm((v-V(*c))/V(*(r if hasattr(r,'__len__') else (r,)*3)),axis=-1)**2))*st
        col=col*(1-w[:,None])+srgb(cc)*w[:,None]
    o=mesh(name,v,f[:,::-1],col,mat,parent); return o
def mesh(name, v, f, col=None, mat=None, parent=None, smooth=True, uv=None):
    m=bpy.data.meshes.new(name); m.from_pydata(np.asarray(v).tolist(),[],np.asarray(f).tolist() if not isinstance(f,list) else f); 
    if smooth: m.polygons.foreach_set('use_smooth',[True]*len(m.polygons))
    if col is not None:
        a=m.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[col,np.ones(len(col))].astype(np.float32).ravel())
    m.validate(); m.update(); o=link(bpy.data.objects.new(name,m),parent)
    if mat: m.materials.append(mat)
    return o
def grid_mesh(name, P, mat=None, parent=None, close_u=False, col=None, smooth=True):
    nu,nv=P.shape[:2]; v=P.reshape(-1,3); f=[]
    for i in range(nu if close_u else nu-1):
        for j in range(nv-1):
            a=i*nv+j; b=((i+1)%nu)*nv+j; f.append((a,b,b+1,a+1))
    return mesh(name,v,f,None if col is None else col.reshape(-1,3),mat,parent,smooth)
def tube(name, pts, r, mat, parent=None, cyc=False, res=6):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=1; c.bevel_resolution=res; s=c.splines.new('POLY'); s.points.add(len(pts)-1)
    for i,p in enumerate(pts): s.points[i].co=(*p,1); s.points[i].radius=r[i] if hasattr(r,'__len__') else r
    s.use_cyclic_u=cyc; s.use_smooth=True; c.use_fill_caps=True; c.materials.append(mat); return link(bpy.data.objects.new(name,c),parent)
def ball(name, c, r, mat, parent=None, rot=(0,0,0), seg=48):
    import bmesh
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2,radius=1); m=bpy.data.meshes.new(name); bm.to_mesh(m); bm.free()
    m.polygons.foreach_set('use_smooth',[True]*len(m.polygons)); m.materials.append(mat); o=link(bpy.data.objects.new(name,m),parent); o.location=c; o.scale=r if hasattr(r,'__len__') else (r,)*3; o.rotation_euler=rot; return o

# ---------- fios ----------
def surf(o, n, mask=None, seed=0):
    r=np.random.default_rng(seed); m=o.data; m.calc_loop_triangles()
    v=np.empty(len(m.vertices)*3); m.vertices.foreach_get('co',v); v=v.reshape(-1,3)
    nn=np.empty(len(m.vertices)*3); m.vertices.foreach_get('normal',nn); nn=nn.reshape(-1,3)
    t=np.empty(len(m.loop_triangles)*3,int); m.loop_triangles.foreach_get('vertices',t); t=t.reshape(-1,3)
    c=np.ones((len(v),4))
    if 'Col' in m.color_attributes: x=np.empty(len(v)*4,np.float32); m.color_attributes['Col'].data.foreach_get('color',x); c=x.reshape(-1,4)
    a=np.linalg.norm(np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]),axis=1)
    if mask is not None: a=a*mask(v[t].mean(1))
    i=r.choice(len(t),n,p=a/a.sum()); u=r.random((n,2)); s=u.sum(1)>1; u[s]=1-u[s]; w=np.c_[1-u.sum(1),u]
    N=(nn[t[i]]*w[...,None]).sum(1); N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
    return (v[t[i]]*w[...,None]).sum(1), N, (c[t[i]]*w[...,None]).sum(1)[:,:3]
def strands(name, P, rad, col, mat, parent=None):
    """P: (n,k,3) pontos; rad: raio na raiz; col: (n,3)"""
    n,k=P.shape[:2]; h=bpy.data.hair_curves.new(name); h.add_curves([k]*n)
    h.attributes['position'].data.foreach_set('vector',P.astype(np.float32).ravel())
    t=np.linspace(0,1,k); R=np.broadcast_to(np.asarray(rad).reshape(-1,1),(n,1))*(1-.85*t**2)
    (h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT')).data.foreach_set('value',R.astype(np.float32).ravel())
    a=h.attributes.new('Col','FLOAT_COLOR','CURVE'); a.data.foreach_set('color',np.c_[col,np.ones(n)].astype(np.float32).ravel())
    h.materials.append(mat); return link(bpy.data.objects.new(name,h),parent)
def fur(o, n, length, comb, mat, rad=.0008, lift=.45, jit=.25, k=5, mask=None, seed=1, clump=.0, droop=.3, colf=None, tint=.12):
    r=np.random.default_rng(seed); p,N,c=surf(o,n,mask,seed)
    g=comb(p) if callable(comb) else np.broadcast_to(V(*comb),p.shape)
    g=g-(g*N).sum(1)[:,None]*N; g/=np.linalg.norm(g,axis=1)[:,None]+1e-9
    d=N*lift+g*(1-lift)+r.normal(0,jit,p.shape)*.5; d/=np.linalg.norm(d,axis=1)[:,None]
    L=(length(p) if callable(length) else np.full(n,length))*r.uniform(.65,1.15,n)
    t=np.linspace(0,1,k)[None,:,None]
    P=p[:,None]-N[:,None]*.002+(d[:,None]*t+(g[:,None]*.5+V(0,0,-1)*droop)*t**2)*L[:,None,None]
    if clump:
        m=max(n//40,1); ctr=r.choice(n,m,replace=False); _,ix=cKDTree(p[ctr]).query(p); ii=ctr[ix]
        P=P*(1-clump*t**1.5)+(P[ii])*(clump*t**1.5)
    if colf is not None: c=colf(p,c)
    c=np.clip(c*(1+r.normal(0,tint,(n,1))),0,1)
    return strands(o.name+'_fur',P,rad,c,mat,o.parent)

# ---------- materiais ----------
def mat(name, base=None, rough=.5, sss=0, sss_col=None, coat=0, metal=0, sheen=0, trans=0, ior=1.45, emit=None, estr=0, bump=None, vcol=False, alpha=1):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes.get('Principled BSDF'); I=b.inputs
    if vcol:
        a=nt.nodes.new('ShaderNodeAttribute'); a.attribute_name='Col'; nt.links.new(a.outputs['Color'],I['Base Color'])
    elif base is not None: I['Base Color'].default_value=(*srgb(base),1)
    I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; I['IOR'].default_value=ior; I['Alpha'].default_value=alpha
    I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=sss_col or (1,.35,.2); I['Subsurface Scale'].default_value=.025
    I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.05; I['Sheen Weight'].default_value=sheen; I['Transmission Weight'].default_value=trans
    if emit is not None: I['Emission Color'].default_value=(*srgb(emit),1); I['Emission Strength'].default_value=estr
    if bump:
        sc,st,dist=bump[:3]; tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=6
        bn=nt.nodes.new('ShaderNodeBump'); bn.inputs['Strength'].default_value=st; bn.inputs['Distance'].default_value=dist
        nt.links.new(tc.outputs['Object'],n.inputs['Vector']); nt.links.new(n.outputs['Fac'] if 'Fac' in n.outputs else n.outputs[0],bn.inputs['Height']); nt.links.new(bn.outputs['Normal'],I['Normal'])
    return m
def hairmat(name, rough=.35, spec=.5):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); out=nt.nodes.new('ShaderNodeOutputMaterial')
    h=nt.nodes.new('ShaderNodeBsdfHairPrincipled'); h.parametrization='COLOR'; a=nt.nodes.new('ShaderNodeAttribute'); a.attribute_name='Col'
    nt.links.new(a.outputs['Color'],h.inputs['Color']); h.inputs['Roughness'].default_value=rough; h.inputs['Radial Roughness'].default_value=.45; h.inputs['Random Roughness'].default_value=.15
    nt.links.new(h.outputs[0],out.inputs['Surface']); return m
def eyemat(name, iris='#5a3a1c', pupil=.36, irisr=.56):
    """olho: +Z local aponta para a frente"""
    m=mat(name,rough=.08,coat=1); nt=m.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); cb=nt.nodes.new('ShaderNodeCombineXYZ')
    ln=nt.nodes.new('ShaderNodeVectorMath'); ln.operation='LENGTH'; r=nt.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements
    L=nt.links.new; L(tc.outputs['Object'],sx.inputs[0]); L(sx.outputs[0],cb.inputs[0]); L(sx.outputs[1],cb.inputs[1]); L(cb.outputs[0],ln.inputs[0]); L(ln.outputs['Value'],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color'])
    c=srgb(iris); e[0].position=0; e[0].color=(.004,.003,.003,1); e[1].position=irisr*pupil/.6; e[1].color=(.004,.003,.003,1)
    for p,cc in ((irisr*pupil/.6+.03,c*.55),(irisr*.8,c*1.7),(irisr*.93,c*.8),(irisr,c*.2),(irisr+.05,V(.82,.80,.78)),(1,V(.80,.74,.72))):
        x=e.new(min(p,1)); x.color=(*np.clip(cc,0,1),1)
    return m
def eye(name, c, r, look, m, parent):
    o=ball(name,c,r,m,parent); q=Vector(look).normalized().to_track_quat('Z','Y'); o.rotation_mode='QUATERNION'; o.rotation_quaternion=q; return o
def pattern(m, fn):  # permite trocar a cor base por um grafo
    fn(m.node_tree, m.node_tree.nodes['Principled BSDF']); return m

# ---------- cena ----------
def setup(w=1440, h=936, spp=96, cam=((0,-4,1.2),(0,0,.8)), lens=50, dof=None, look='AgX - Medium High Contrast', exposure=0):
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True
    c.max_bounces=8; c.transparent_max_bounces=16; c.sample_clamp_indirect=4; c.caustics_reflective=False; c.caustics_refractive=False
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100; s.view_settings.view_transform='AgX'
    try: s.view_settings.look=look
    except Exception as e: print(e)
    s.view_settings.exposure=exposure
    cd=bpy.data.cameras.new('cam'); cd.lens=lens; co=link(bpy.data.objects.new('cam',cd)); co.location=cam[0]; co.rotation_euler=(Vector(cam[1])-Vector(cam[0])).to_track_quat('-Z','Y').to_euler(); s.camera=co
    if dof: cd.dof.use_dof=True; cd.dof.focus_distance=dof[0]; cd.dof.aperture_fstop=dof[1]
    return s
def area(loc, target, size, power, col='#ffffff'):
    l=bpy.data.lights.new('area','AREA'); l.size=size; l.energy=power; l.color=srgb(col); o=link(bpy.data.objects.new('area',l)); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def sun(rot, power, col='#fff1dc', ang=.02):
    l=bpy.data.lights.new('sun','SUN'); l.energy=power; l.color=srgb(col); l.angle=ang; o=link(bpy.data.objects.new('sun',l)); o.rotation_euler=rot; return o
def world(col='#bcd3e8', st=1):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(*srgb(col),1); b.inputs[1].default_value=st; return w
def render(path): bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True)
