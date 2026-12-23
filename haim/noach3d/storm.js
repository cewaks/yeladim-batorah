// O diluvio ao vivo: mar com ondas, arca balancando, chuva e raios. calm: 0 = tempestade, 1 = mar calmo.
import * as T from './three.module.min.js';
const W = [[1, .25, 92, 1.55], [.86, -.52, 61, 1.05], [.45, .89, 43, .62], [-.35, .94, 29, .36], [.97, .1, 19, .22], [.2, -.98, 13, .13]]; // direcao, comprimento, amplitude
const WG = W.map(([x, y, l, a]) => { const n = Math.hypot(x, y), k = 2 * Math.PI / l; return `vec4(${(x / n * k).toFixed(5)},${(y / n * k).toFixed(5)},${Math.sqrt(9.8 * k).toFixed(4)},${a.toFixed(3)})`; });
const COMMON = `
uniform float time,calm,flash; uniform vec3 sun; uniform vec3 fpos;
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*vn(p);p=mat2(1.6,1.2,-1.2,1.6)*p;a*=.5;}return s;}
vec3 sky(vec3 d,bool full){ float y=max(d.y,0.); vec3 st=mix(vec3(.070,.092,.112),vec3(.012,.018,.028),pow(y,.42)); vec3 cl=mix(vec3(1.05,.62,.34),vec3(.13,.27,.50),pow(y,.42)); float g=pow(max(dot(d,sun),0.),6.); cl+=vec3(1.,.42,.12)*g*.55+vec3(1.,.8,.5)*pow(max(dot(d,sun),0.),2600.)*7.+vec3(1.,.55,.2)*pow(max(dot(d,sun),0.),60.)*.35;
  if(full){ vec2 p=d.xz/(y+.13); float n=fbm(p*1.1+vec2(time*.05,time*.02)); float n2=fbm(p*2.7-vec2(time*.03,0.)+n*1.5); float m=smoothstep(.02,.16,y); st=mix(st,vec3(.120,.142,.165)*(.18+n2*n2*2.3),m*smoothstep(.25,.75,n)*.9); st*=mix(1.,.45+1.05*n,m); float c=smoothstep(.48,.80,n*.6+n2*.45)*m; cl=mix(cl,mix(vec3(1.15,.72,.48),vec3(.40,.35,.42),n2),c*.85);
    st+=flash*vec3(.65,.75,1.)*(.12+1.4*n2*n2)*exp(-2.6*length(d-normalize(fpos)))*1.9; }
  st+=flash*vec3(.45,.55,.8)*.10; return mix(st,cl,calm); }
vec3 tone(vec3 x){ x*=1.12; x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14); return pow(clamp(x,0.,1.),vec3(1./2.2)); }
vec3 haze(vec3 c,vec3 d,float r){ vec3 f=sky(normalize(vec3(d.x,.015,d.z)),false); return mix(c,f,1.-exp(-pow(r/mix(210.,620.,calm),1.35))); }`;
const VS = `varying vec3 wp; ${COMMON}
#define NW ${W.length}
uniform float amp; varying float cr; varying vec3 nn;
void main(){ vec4 w[NW]; ${WG.map((g, i) => `w[${i}]=${g};`).join('')} vec3 p=(modelMatrix*vec4(position,1.)).xyz; vec2 q=p.xz; vec3 o=vec3(0.),n=vec3(0.,1.,0.); float far=1.-smoothstep(260.,900.,length(q)); cr=0.;
 for(int i=0;i<NW;i++){ float a=w[i].w*amp*far; float k=length(w[i].xy); float f=dot(w[i].xy,q)-w[i].z*time; float s=sin(f),c=cos(f); o.y+=a*s; o.xz-=w[i].xy/k*a*c*-.9; n.xz-=w[i].xy*a*c; n.y-=.8*k*a*s; cr+=k*a*s; }
 p+=o; wp=p; nn=n; gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`;
const FS = `precision highp float; varying vec3 wp; varying float cr; varying vec3 nn; uniform vec3 arkp; uniform vec2 arkd; ${COMMON}
void main(){ vec3 V=cameraPosition-wp; float r=length(V); V/=r; vec2 p=wp.xz; float e=.35+r*.004; float dt=1./(1.+r*.012); vec2 m=vec2(time*.9,time*.5);
 float a=fbm(p*.35+m*.35)+.45*fbm(p*1.3-m*.6), ax=fbm((p+vec2(e,0.))*.35+m*.35)+.45*fbm((p+vec2(e,0.))*1.3-m*.6), ay=fbm((p+vec2(0.,e))*.35+m*.35)+.45*fbm((p+vec2(0.,e))*1.3-m*.6);
 vec3 N=normalize(normalize(nn)+vec3(a-ax,0.,a-ay)/e*mix(1.15,.42,calm)*dt); if(dot(N,V)<.02) N=normalize(N+V*(.02-dot(N,V)));
 vec3 R=reflect(-V,N); R.y=abs(R.y)+.01; float fr=.02+.98*pow(1.-max(dot(N,V),0.),5.); fr*=mix(.75,.95,calm);
 vec3 deep=mix(vec3(.005,.015,.022),vec3(.010,.055,.080),calm), sss=mix(vec3(.012,.055,.060),vec3(.05,.20,.20),calm); float hgt=smoothstep(-2.,4.5,wp.y); vec3 c=deep+sss*hgt*(.35+.65*pow(max(dot(V,-sun)*.5+.5,0.),2.)); c+=flash*vec3(.03,.045,.06);
 c=mix(c,sky(normalize(R),false),fr); c+=vec3(1.,.72,.42)*pow(max(dot(R,sun),0.),260.)*6.*calm;
 float f1=fbm(p*.55+m*.2),f2=fbm(p*2.2-m*.3); float foam=smoothstep(.20,.52,cr+f1*.34-.10)*smoothstep(.34,.86,f2+.26*f1)*(1.-calm); foam+=.45*smoothstep(.60,.74,f1)*smoothstep(.45,.65,f2)*(1.-calm)*dt;
 vec2 l=p-arkp.xz; vec2 q=vec2(dot(l,arkd),dot(l,vec2(-arkd.y,arkd.x))); float hw=4.9*pow(max(1.-pow(abs(q.x)/25.5,2.8),0.),.55); float ed=length(vec2(max(abs(q.x)-24.,0.),max(abs(q.y)-hw,0.))); foam+=exp(-ed*.42)*smoothstep(.30,.62,f2+.25*f1)*mix(.95,.35,calm);
 vec3 fc=mix(vec3(.20,.24,.27),vec3(1.,.82,.66),calm)*(1.+flash*1.6); c=mix(c,fc,clamp(foam,0.,.92)); gl_FragColor=vec4(tone(haze(c,-V,r)),1.); }`;
const AV = `attribute vec4 col; attribute vec2 grain; varying vec4 vc; varying vec2 vg; varying vec3 wp; varying vec3 lp; void main(){ vc=col; vg=grain; lp=position; vec4 p=modelMatrix*vec4(position,1.); wp=p.xyz; gl_Position=projectionMatrix*viewMatrix*p; }`;
const AF = `precision highp float; varying vec4 vc; varying vec2 vg; varying vec3 wp; varying vec3 lp; ${COMMON}
void main(){ vec3 N=normalize(cross(dFdx(wp),dFdy(wp))); vec3 V=cameraPosition-wp; float r=length(V); V/=r; if(dot(N,V)<0.) N=-N;
 vec2 g=vec2(vg.x*70.*.9,vg.y*130.*15.); float n=fbm(g+vec2(0.,fbm(g*vec2(.6,.10))*3.)); float n2=vn(g*vec2(4.,5.)); float ao=mix(.30,1.,smoothstep(.0,.42,vc.a)); vec3 w=mix(vec3(.115,.052,.022),vec3(.42,.215,.095),smoothstep(.22,.78,n*.85+n2*.15))*vc.rgb*1.25; float wet=(1.-calm*.6); w*=mix(1.,.62,(1.-calm)); w*=mix(.45,1.,smoothstep(.5,4.,lp.z));
 vec3 L=normalize(mix(vec3(.35,.85,.45),sun+vec3(0.,.12,0.),calm)); float d=max(dot(N,L),0.); vec3 amb=mix(vec3(.20,.25,.31),vec3(.42,.40,.50),calm)*(.55+.45*N.y)+vec3(.05); vec3 c=w*(amb*1.5+d*mix(vec3(.42,.48,.55),vec3(3.4,2.0,1.05),calm))*ao;
 vec3 H=normalize(L+V); float sp=pow(max(dot(N,H),0.),mix(38.,70.,wet)); c+=sp*wet*mix(vec3(.10,.12,.14),vec3(.8,.5,.28),calm)*ao; float fr=pow(1.-max(dot(N,V),0.),4.); c+=fr*wet*sky(normalize(vec3(reflect(-V,N).x,abs(reflect(-V,N).y)+.05,reflect(-V,N).z)),false)*.45*ao;
 c+=w*flash*vec3(1.5,1.8,2.4)*max(dot(N,normalize(fpos)),.12)*ao*1.6; gl_FragColor=vec4(tone(haze(c,-V,r)),1.); }`;
export class Storm {
  constructor(r) {
    this.r = r; this.s = new T.Scene(); this.c = new T.PerspectiveCamera(42, 1, .5, 4000); this.th = .62; this.ph = .12; this.d = 78; this.vth = 0; this.calmT = 0; this.bolts = []; this.t = 0; this.py = 0; this.pp = 0; this.pr = 0;
    const U = this.u = { time: { value: 0 }, calm: { value: 0 }, flash: { value: 0 }, amp: { value: 1.55 }, sun: { value: new T.Vector3(-.75, .11, -.62).normalize() }, fpos: { value: new T.Vector3(1, .5, -1) }, arkp: { value: new T.Vector3 }, arkd: { value: new T.Vector2(1, 0) } };
    const sk = new T.Mesh(new T.SphereGeometry(3000, 48, 32), new T.ShaderMaterial({ uniforms: U, side: T.BackSide, depthWrite: false, vertexShader: 'varying vec3 d; void main(){d=position; gl_Position=projectionMatrix*viewMatrix*vec4(position+cameraPosition,1.);}', fragmentShader: `precision highp float; varying vec3 d; ${COMMON} void main(){ gl_FragColor=vec4(tone(sky(normalize(d),true)),1.);} ` })); sk.frustumCulled = false; this.s.add(sk);
    // malha polar: densa perto, larga longe
    const nr = 210, na = 220, P = [], I = []; for (let i = 0; i <= nr; i++) { const q = i / nr, R = 1.2 + 150 * q + 2600 * q ** 6; for (let j = 0; j < na; j++) { const a = j / na * 2 * Math.PI; P.push(Math.cos(a) * R, 0, Math.sin(a) * R); } } for (let i = 0; i < nr; i++)for (let j = 0; j < na; j++) { const a = i * na + j, b = i * na + (j + 1) % na, c = a + na, d = b + na; I.push(a, b, c, b, d, c); }
    const g = new T.BufferGeometry; g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setIndex(I); const sea = new T.Mesh(g, new T.ShaderMaterial({ uniforms: U, vertexShader: VS, fragmentShader: FS, side: T.DoubleSide })); sea.frustumCulled = false; this.s.add(sea); this.sea = sea;
    this.ark = new T.Group; this.s.add(this.ark);
    const n = 5200, rp = new Float32Array(n * 6), rk = new Float32Array(n * 2); for (let i = 0; i < n; i++) { const x = Math.random(), y = Math.random(), z = Math.random(); for (let k = 0; k < 2; k++) { rp.set([x, y, z], i * 6 + k * 3); rk[i * 2 + k] = k; } } const rg = new T.BufferGeometry; rg.setAttribute('position', new T.BufferAttribute(rp, 3)); rg.setAttribute('k', new T.BufferAttribute(rk, 1));
    this.rain = new T.LineSegments(rg, new T.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, vertexShader: `attribute float k; uniform float time; varying float a; void main(){ vec3 B=vec3(70.,46.,70.); vec3 v=vec3(-7.,-38.,-4.); vec3 p=position*B+v*time*(.85+.3*fract(position.x*91.7)); p=mod(p-cameraPosition+B*.5,B)-B*.5+cameraPosition; p+=v*k*.028; a=mix(.0,.34,k); vec4 m=viewMatrix*vec4(p,1.); a*=smoothstep(1.,5.,-m.z); gl_Position=projectionMatrix*m; }`, fragmentShader: 'precision mediump float; uniform float calm,flash; varying float a; void main(){ gl_FragColor=vec4(vec3(.72,.80,.88)*(1.+flash),a*(1.-calm)*(1.+flash)); }' })); this.rain.frustumCulled = false; this.s.add(this.rain);
    this.bm = new T.MeshBasicMaterial({ color: 0xdfe8ff, transparent: true, depthWrite: false, blending: T.AdditiveBlending, side: T.DoubleSide }); this.ready = this.loadArk();
  }
  async loadArk() {
    const [j, b] = await Promise.all([fetch('ark.json').then(r => r.json()), fetch('ark.bin').then(r => r.arrayBuffer())]), q = new Uint16Array(b, 0, j.n * 3), p = new Float32Array(j.n * 3); for (let i = 0; i < p.length; i++) p[i] = j.lo[i % 3] + q[i] / 65535 * (j.hi[i % 3] - j.lo[i % 3]);
    const g = new T.BufferGeometry; g.setAttribute('position', new T.BufferAttribute(p, 3)); g.setAttribute('col', new T.BufferAttribute(new Uint8Array(b, j.o[1], j.n * 4), 4, true)); g.setAttribute('grain', new T.BufferAttribute(new Uint16Array(b, j.o[2], j.n * 2), 2, true)); g.setIndex(new T.BufferAttribute(new Uint32Array(b, j.o[3], j.t), 1));
    const G = new T.Group; G.rotation.x = -Math.PI / 2; const m = new T.Mesh(g, new T.ShaderMaterial({ uniforms: this.u, vertexShader: AV, fragmentShader: AF, side: T.DoubleSide })); m.frustumCulled = false; G.add(m);
    for (const x of j.extra) { const e = new T.BufferGeometry; e.setAttribute('position', new T.Float32BufferAttribute(x.p, 3)); G.add(new T.Mesh(e, new T.ShaderMaterial({ uniforms: this.u, side: T.DoubleSide, vertexShader: 'varying vec3 lp; void main(){lp=position; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `precision highp float; varying vec3 lp; uniform float calm,time; void main(){ ${x.k === 'glow' ? 'float f=.9+.1*sin(time*7.+floor(lp.x/3.4)*2.); gl_FragColor=vec4(mix(vec3(1.,.66,.26)*f,vec3(.20,.11,.05),calm*.85),1.);' : 'gl_FragColor=vec4(mix(vec3(.16,.12,.10),vec3(.50,.32,.20),calm),1.);'} }` }))); }
    const lt = new T.PointLight; this.ark.add(G);
  }
  height(x, z) { let h = 0; const a = this.u.amp.value, t = this.u.time.value; for (const [dx, dy, l, A] of W) { const n = Math.hypot(dx, dy), k = 2 * Math.PI / l; h += A * a * Math.sin((dx / n * x + dy / n * z) * k - Math.sqrt(9.8 * k) * t); } return h; }
  bolt() {
    const now = performance.now(); if (now - (this.lastB || 0) < 1100) return; this.lastB = now; // no maximo um clarao por segundo
    const a = this.th + Math.PI + (Math.random() - .5) * .75, R = 420, x = Math.sin(a) * R, z = Math.cos(a) * R, seg = [], br = (p, d, w, n) => { let q = p.clone(); for (let i = 0; i < n; i++) { const e = q.clone().add(new T.Vector3((Math.random() - .5) * 26 + d * 5, -(9 + Math.random() * 9) * (n > 12 ? 1 : .8), (Math.random() - .5) * 26)); seg.push([q, e, w * (1 - i / n * .5)]); if (n > 12 && Math.random() < .22) br(e, Math.random() < .5 ? -3 : 3, w * .45, 7); q = e; if (q.y < -4) break; } };
    br(new T.Vector3(x, 215, z), 0, 1.25, 22); const P = [], cam = this.c.position; for (const [p, e, w] of seg) { const s = e.clone().sub(p).cross(p.clone().sub(cam)).normalize(); for (const [W2, o] of [[w, 1]]) { const v = s.clone().multiplyScalar(W2); const A = p.clone().add(v), B = p.clone().sub(v), C = e.clone().add(v), D = e.clone().sub(v); for (const k of [A, B, C, B, D, C]) P.push(k.x, k.y, k.z); } }
    const g = new T.BufferGeometry; g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); const m = new T.Mesh(g, this.bm.clone()); m.frustumCulled = false; this.s.add(m); this.bolts.push([m, 0]); this.u.fpos.value.set(x, 160, z); this.fl = 1; this.onBolt && this.onBolt();
  }
  size(w, h) { this.c.aspect = w / h; this.c.fov = w / h < 1.1 ? 52 : 40; this.c.updateProjectionMatrix(); }
  move(dx, dy) { this.th -= dx * 1.5; this.vth = -dx * 1.5; this.ph = Math.max(.035, Math.min(1.1, this.ph + dy * .8)); }
  zoom(f) { this.d = Math.max(42, Math.min(170, this.d * f)); }
  frame(t, dt, drag) {
    const u = this.u; u.calm.value += (this.calmT - u.calm.value) * Math.min(1, dt * .55); const c = u.calm.value; u.amp.value = 1.55 * (1 - c) + .20 * c; u.time.value += dt * (this.still ? .35 : 1) * (1 - .25 * c); this.rain.visible = c < .97;
    if (!drag) { this.th += this.vth + (this.still ? 0 : dt * .022); this.vth *= .94; }
    const a = u.arkd.value, X = this.ark.position; const F = [20, 0].map(v => v), hf = this.height(a.x * 19, a.y * 19), hb = this.height(-a.x * 19, -a.y * 19), hl = this.height(-a.y * 6, a.x * 6), hr = this.height(a.y * 6, -a.x * 6), k = Math.min(1, dt * 1.5); this.py += ((hf + hb + hl + hr) / 4 * .75 - this.py) * k; this.pp += (Math.atan2(hf - hb, 38) * .85 - this.pp) * k; this.pr += (Math.atan2(hl - hr, 12) * .42 - this.pr) * k; X.y = this.py - 2.35; this.ark.rotation.set(-this.pr * -1, 0, this.pp); u.arkp.value.copy(X);
    this.fl = (this.fl || 0); if (this.fl > 0) { this.fl = Math.max(0, this.fl - dt * 1.7); const q = 1 - this.fl; u.flash.value = Math.min(1, q / .05) * this.fl * .62 * (1 - c); } else u.flash.value = 0;
    this.bolts = this.bolts.filter(b => { b[1] += dt; const o = b[1] < .12 ? 1 : Math.max(0, 1 - (b[1] - .12) * 2.2); b[0].material.opacity = o * (1 - c); if (o <= 0) { this.s.remove(b[0]); b[0].geometry.dispose(); b[0].material.dispose(); return false; } return true; });
    if (!this.still && c < .2 && (this.nx = (this.nx ?? 2.2) - dt) < 0) { this.nx = 5 + Math.random() * 6; this.bolt(); }
    const d = this.d, y = Math.sin(this.ph) * d + 5.5; this.c.position.set(Math.sin(this.th) * Math.cos(this.ph) * d, y, Math.cos(this.th) * Math.cos(this.ph) * d); const mh = this.height(this.c.position.x, this.c.position.z) + 2.2; if (this.c.position.y < mh) this.c.position.y = mh; this.c.lookAt(0, 7 + this.py * .4, 0); this.sea.position.set(0, 0, 0); this.r.render(this.s, this.c);
  }
}
