import sys,os,numpy as np,OpenEXR; from PIL import Image; from scipy.ndimage import minimum_filter,maximum_filter,gaussian_filter
D='/home/user/yeladim-batorah/haim/noach3d/img/'; os.makedirs(D,exist_ok=True)
for k in sys.argv[1:]:
    Image.open(f'out/{k}.png').convert('RGB').save(D+k+'.webp',quality=84,method=6)
    f=OpenEXR.File(f'out/{k}_tmp.exr') ; Z=None
    for part in f.parts:
        for n,c in part.channels.items():
            if n.split('.')[-1] in('Z','V') and 'epth' in n or n.endswith('.Z'): Z=np.array(c.pixels,float); nm=n
    if Z is None: print([list(p.channels) for p in f.parts]); continue
    if Z.ndim==3: Z=Z[...,0]
    Z=np.where(np.isfinite(Z)&(Z>0),Z,1e6); near=np.percentile(Z,1.); I=np.clip(near/Z,0,1.0); far=np.percentile(I,2); I=np.clip((I-far)/(1-far),0,1)**.8
    if k=='p1': I=maximum_filter(minimum_filter(I,11),11)
    I=maximum_filter(I,5); I=gaussian_filter(I,1.0); im=Image.fromarray((I*255).astype(np.uint8)).resize((760,494),Image.LANCZOS); im.convert('RGB').save(D+k+'-d.webp',quality=90,method=6); im.save(f'/tmp/claude-0/s/689549354011/scratchpad/r_d{k}.png'); print(k,nm,'near',round(near,2),os.path.getsize(D+k+'.webp')//1024,'KB',os.path.getsize(D+k+'-d.webp')//1024,'KB')
