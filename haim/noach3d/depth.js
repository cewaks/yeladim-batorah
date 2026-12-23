// Mostra uma cena renderizada com profundidade: ao arrastar ou inclinar o celular, a cena se move em 3D.
import * as T from './three.module.min.js';
const F = `precision highp float; varying vec2 v; uniform sampler2D img,dep,img0,dep0; uniform vec2 off,pan,sc,pan0,sc0; uniform float mixv,time,water,flick,has0,zoom; uniform vec3 lamp;
float D(sampler2D d,vec2 u){return texture2D(d,u).r;}
vec3 scene(sampler2D im,sampler2D dp,vec2 uv,vec2 o){
  vec2 p=uv; float h=1.; const int N=26; float st=1./float(N); vec2 best=uv; float prevd=0.; float prevh=1.; vec2 pp=uv+o*(1.-.35);
  for(int i=0;i<N;i++){ h=1.-float(i)*st; p=uv+o*(h-.35); float d=D(dp,clamp(p,0.,1.)); if(d>=h){ float a=d-h; float b=prevh-prevd; float t=a/max(a+b,1e-4); p=mix(p,pp,t); break; } prevd=d; prevh=h; pp=p; }
  return texture2D(im,clamp(p,.001,.999)).rgb; }
void main(){ vec2 c=(v-.5)/zoom; vec2 uv=c*sc+pan;
  if(water>0.){ float k=smoothstep(water,water-.12,uv.y); uv+=vec2(sin(uv.y*190.*(1.+k)+time*1.6)+sin(uv.y*70.-time*1.1),sin(uv.x*60.+time*1.3))*.0011*k; }
  vec3 a=scene(img,dep,uv,off);
  if(flick>0.) a*=1.+flick*(.5*sin(time*9.)+.3*sin(time*17.3)+.2*sin(time*31.))*.10;
  if(has0>.5&&mixv<1.){ vec3 b=scene(img0,dep0,c*sc0+pan0,off); a=mix(b,a,smoothstep(0.,1.,mixv)); } else a*=smoothstep(0.,1.,mixv);
  vec2 q=v-.5; a*=1.-dot(q,q)*.45; gl_FragColor=vec4(a,1.); }`;
export class DepthView {
  constructor(r) {
    this.r = r; this.s = new T.Scene(); this.c = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1); this.l = new T.TextureLoader(); this.cache = {};
    this.u = { img: { value: null }, dep: { value: null }, img0: { value: null }, dep0: { value: null }, off: { value: new T.Vector2 }, pan: { value: new T.Vector2(.5, .5) }, sc: { value: new T.Vector2(1, 1) }, pan0: { value: new T.Vector2(.5, .5) }, sc0: { value: new T.Vector2(1, 1) }, mixv: { value: 0 }, time: { value: 0 }, water: { value: 0 }, flick: { value: 0 }, has0: { value: 0 }, zoom: { value: 1 }, lamp: { value: new T.Vector3 } };
    this.s.add(new T.Mesh(new T.PlaneGeometry(2, 2), new T.ShaderMaterial({ uniforms: this.u, vertexShader: 'varying vec2 v; void main(){v=uv; gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: F, depthTest: false })));
    this.tx = this.ty = this.x = this.y = 0; this.cur = null;
  }
  load(k) { return this.cache[k] ||= Promise.all(['.webp', '-d.webp'].map(e => new Promise((ok, no) => this.l.load('img/' + k + e, t => { t.minFilter = t.magFilter = T.LinearFilter; t.generateMipmaps = false; ok(t); }, undefined, () => { delete this.cache[k]; no(new Error(k)); })))); }
  async show(k, o) {
    const [a, d] = await this.load(k), u = this.u; if (this.cur) { u.img0.value = u.img.value; u.dep0.value = u.dep.value; u.has0.value = 1; u.pan0.value.copy(u.pan.value); u.sc0.value.copy(u.sc.value); }
    u.img.value = a; u.dep.value = d; u.mixv.value = 0; u.water.value = o.water || 0; u.flick.value = o.flick || 0; this.o = o; this.cur = k; this.t0 = performance.now(); this.held = false; this.size(this.w, this.h); this.x *= .3; this.tx *= .3;
  }
  size(w, h) { this.w = w; this.h = h; const A = 1520 / 988, a = w / h, f = .945; this.u.sc.value.set(a > A ? f : f * a / A, a > A ? f * A / a : f); }
  move(dx, dy) { this.held = true; this.tx = Math.max(-1, Math.min(1, this.tx - dx)); this.ty = Math.max(-1, Math.min(1, this.ty - dy)); }
  frame(t) {
    const u = this.u, o = this.o || {}, g = this.gyro || [0, 0]; if (!this.cur) return; this.x += (Math.max(-1, Math.min(1, this.tx + g[0])) - this.x) * .07; this.y += (Math.max(-1, Math.min(1, this.ty + g[1])) - this.y) * .07;
    const still = this.still ? 0 : 1, X = this.x + Math.sin(t * .42) * .34 * still, Y = this.y + Math.sin(t * .31 + 1) * .25 * still, s = u.sc.value; if (!this.held && this.mixt !== this.cur) { this.mixt = this.cur; this.prog = 0; } if (!this.held) this.prog = Math.min(1, Math.max(0, (performance.now() - this.t0 - 700) / 7500)); const e = this.still ? 1 : this.prog * this.prog * (3 - 2 * this.prog), fx = o.pan ? o.pan[0] + (o.pan[1] - o.pan[0]) * e : o.fx ?? .5;
    u.time.value = t; u.mixv.value = Math.min(1, (performance.now() - this.t0) / 900); u.off.value.set(-X * .030, -Y * .018);
    const mx = (1 - s.x) / 2, cx = Math.max(s.x / 2, Math.min(1 - s.x / 2, fx + this.x * mx * 1.05)); u.pan.value.set(cx + X * .004, Math.max(s.y / 2, Math.min(1 - s.y / 2, .5 + Y * .5 * (1 - s.y)))); u.zoom.value = 1 + (still ? .018 * (1 - Math.cos(t * .2)) : 0);
    this.r.render(this.s, this.c);
  }
}
