import sys,json,struct
src=open('world3d.py').read().replace("U=np.linspace(sa+.0004,sb-.0004,8); T=np.linspace(ts[i]-.012,ts[i+1]-.002,4)","U=np.linspace(sa+.0004,sb-.0004,4); T=np.linspace(ts[i]-.012,ts[i+1]-.002,2)").replace("for t in np.linspace(x+gap/2,e-gap/2,3)]","for t in np.linspace(x+gap/2,e-gap/2,2)]").replace("for p in (a,(a+b)/2,b)]","for p in (a,b)]").replace("xx in np.linspace(x+.01,e-.01,3)","xx in np.linspace(x+.01,e-.01,2)")
exec(compile(src,'w','exec')); reset(); mats(); R=ark(door=False)
bpy.context.view_layer.update(); obs=[o for o in R.children_recursive if o.type=='MESH']
for o in obs: o.modifiers.clear()
# AO por vertice
s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=24; world('#ffffff',1); w=[o for o in obs if o.name.startswith('arkw')][0]
a=w.data.color_attributes.new('AO','FLOAT_COLOR','POINT'); w.data.color_attributes.active_color=a
bpy.ops.object.select_all(action='DESELECT'); w.select_set(True); bpy.context.view_layer.objects.active=w; s.render.bake.target='VERTEX_COLORS'; bpy.ops.object.bake(type='AO')
me=w.data; n=len(me.vertices); g=lambda A,k,p:(lambda x:(A.data.foreach_get(p,x),x)[1])(np.empty(n*k,np.float32)).reshape(n,k)
P=np.empty(n*3,np.float32); me.vertices.foreach_get('co',P); P=P.reshape(-1,3); col=g(me.color_attributes['Col'],4,'color')[:,:3]; ao=g(me.color_attributes['AO'],4,'color')[:,:1]; gr=g(me.attributes['grain'],3,'vector')
me.calc_loop_triangles(); T=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',T)
ex=[];
for o in obs:
    k='glow' if o.name.startswith('cb') else 'gable' if o.name.startswith('gb') else None
    if k: o.data.calc_loop_triangles(); ex.append(dict(k=k,p=[round(c,3) for t in o.data.loop_triangles for v in t.vertices for c in o.data.vertices[v].co]))
lo,hi=P.min(0),P.max(0); q=np.round((P-lo)/(hi-lo)*65535).astype(np.uint16); C8=np.round(np.clip(np.c_[col/1.25,ao],0,1)*255).astype(np.uint8); G=np.round(np.clip(np.c_[gr[:,0]/70,gr[:,1]/130],0,1)*65535).astype(np.uint16)
b=q.tobytes(); b+=b'\0'*(-len(b)%4); o1=len(b); b+=C8.tobytes(); o2=len(b); b+=G.tobytes(); o3=len(b); b+=T.astype(np.uint32).tobytes(); open('web/ark.bin','wb').write(b)
json.dump(dict(n=n,t=len(T),lo=lo.tolist(),hi=hi.tolist(),o=[0,o1,o2,o3],extra=ex),open('web/ark.json','w')); print('verts',n,'tris',len(T)//3,'KB',len(b)//1024,'ao',ao.mean())
