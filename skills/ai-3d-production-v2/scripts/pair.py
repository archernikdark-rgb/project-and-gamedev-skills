"""Place two equal-sized renders side by side at native resolution, optionally crop the same region (left top width height)."""
from pathlib import Path
import sys
import bpy
import numpy as np
sys.path.insert(0, str(Path(__file__).parent/'vendor'))
import _bpyx as bx

def run(images, out, crop=None):
    arrays = []
    for path in images:
        img = bpy.data.images.load(str(Path(path).resolve()),check_existing=False)
        w,h = img.size
        if not w*h or img.channels!=4:
            raise ValueError('expect readable RGBA buffers')
        buf = np.empty(w*h*4,dtype=np.float32)
        img.pixels.foreach_get(buf)
        arrays.append(buf.reshape(h,w,4))
    if arrays[0].shape!=arrays[1].shape:
        raise ValueError('render with the same frame size')
    x,y,cw,ch = crop or (0,0,w,h)
    if min(x,y)<0 or min(cw,ch)<1 or x+cw>w or y+ch>h:
        raise ValueError('crop outside image')
    pixels = np.concatenate([a[h-y-ch:h-y,x:x+cw] for a in arrays],axis=1)
    result = bpy.data.images.new('Pair',width=2*cw,height=ch,alpha=True,float_buffer=True)
    result.pixels.foreach_set(pixels.ravel())
    result.file_format='PNG'
    dest = Path(out).resolve()
    dest.parent.mkdir(parents=True,exist_ok=True)
    result.filepath_raw=str(dest)
    result.save()
    return dict(images=images,out=str(dest),crop=crop,size=[2*cw,ch])

if __name__=='__main__':
    p=bx.parser(__doc__)
    p.add_argument('--images',nargs=2,required=True)
    p.add_argument('--crop',nargs=4,type=int)
    p.add_argument('--out',required=True)
    bx.cli(run,p)
