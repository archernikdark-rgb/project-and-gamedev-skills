"""Cut evaluated meshes in world coordinates. Mark intersections on the horizontal axis through origin."""
import sys
import json
from pathlib import Path
from html import escape
import bpy
from mathutils import Vector
sys.path.insert(0, str(Path(__file__).parent/'vendor'))
import _bpyx as bx

def cut(obj, graph, center, u, v, normal):
    eo = obj.evaluated_get(graph)
    mesh = eo.to_mesh()
    try:
        points = [eo.matrix_world @ p.co - center for p in mesh.vertices]
        coords = [(p.dot(u), p.dot(v), p.dot(normal)) for p in points]
        mesh.calc_loop_triangles()
        for tri in mesh.loop_triangles:
            t = [coords[i] for i in tri.vertices]
            hits = []
            for a,b in zip(t,t[1:]+t[:1]):
                if (a[2] > 0) != (b[2] > 0):
                    k = a[2]/(a[2]-b[2])
                    hits.append(tuple(a[i]+k*(b[i]-a[i]) for i in (0,1)))
            if len(hits)==2 and hits[0]!=hits[1]:
                yield hits
    finally:
        eo.to_mesh_clear()

def run(objects, origin, normal, axis, out, frame=None, span=None):
    scene = bpy.context.scene
    if frame is not None:
        scene.frame_set(frame)
    n = Vector(normal).normalized()
    u = Vector(axis)
    u -= n*u.dot(n)
    if n.length<0.99 or u.length<1e-7:
        raise ValueError('normal and in-plane axis must define a frame')
    u.normalize()
    v = n.cross(u)
    graph = bpy.context.evaluated_depsgraph_get()
    data, extent = {}, 0
    for name in objects:
        obj = scene.objects[name]
        if obj.type!='MESH':
            raise ValueError('select mesh objects')
        seg = list(cut(obj, graph, Vector(origin), u, v, n))
        crossings = []
        for a,b in seg:
            extent = max(extent, *map(abs, a+b))
            if (a[1]>0)!=(b[1]>0):
                crossings.append(a[0]-a[1]*(b[0]-a[0])/(b[1]-a[1]))
        xs = sorted(set(crossings))
        data[name] = dict(segments=seg, hits=xs, outer_span=xs[-1]-xs[0] if len(xs)>1 else None)
    if not extent:
        raise ValueError('empty section, check plane or frame')
    span = 2.2*extent if span is None else span
    if span<=0:
        raise ValueError('span must be positive')
    scale = 760/span
    height = 835+32*len(data)
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="840" height="{height}" font-family="monospace" font-size="16">',
           '<rect width="100%" height="100%" fill="#f8f8f3"/>',
           '<path d="M40 420H800 M420 40V800" stroke="#999" stroke-dasharray="6 4"/>',
           '<text x="805" y="420">+u</text><text x="420" y="30">+v</text>',
           f'<text x="40" y="822">frame {scene.frame_current} | axis width {span:.6g} BU | red = crossings</text>']
    for i,(name,r) in enumerate(data.items()):
        color = ('#00695c','#5039ab','#995029','#0073ae')[i%4]
        path = ''.join(f'M{420+scale*x:.4f} {420-scale*y:.4f}L{420+scale*z:.4f} {420-scale*w:.4f}' for (x,y),(z,w) in r['segments'])
        svg.append(f'<path d="{path}" stroke="{color}" stroke-width="2" stroke-linecap="round" fill="none"/>')
        for x in r['hits']:
            svg.append(f'<circle cx="{420+x*scale}" cy="420" r="4" fill="#d34b39"/>')
        width = 'n/a' if r['outer_span'] is None else f"{r['outer_span']:.6g}"
        svg.append(f'<text x="40" y="{850+i*32}" fill="{color}">{escape(name)} | outer span {width} BU | {len(r["hits"])} hits</text>')
    base = Path(out).resolve()
    base.parent.mkdir(parents=True,exist_ok=True)
    image, record = str(base)+'.svg', str(base)+'.json'
    report = dict(scene=bpy.data.filepath, frame=scene.frame_current, origin=origin, normal=list(n), u=list(u), v=list(v),
                  span=span, clipped=extent>span/2, unit_system=scene.unit_settings.system,
                  scale_length=scene.unit_settings.scale_length, image=image, record=record, objects=data)
    Path(image).write_text('\n'.join(svg+['</svg>']))
    Path(record).write_text(json.dumps(report,ensure_ascii=False))
    for item in data.values():
        item['segments']=len(item['segments'])
    return report

if __name__=='__main__':
    p=bx.parser(__doc__)
    p.add_argument('--objects', nargs='+', required=True)
    for flag in ('origin','normal','axis'):
        p.add_argument('--'+flag, type=float, nargs=3, required=True)
    p.add_argument('--frame', type=int)
    p.add_argument('--span', type=float)
    p.add_argument('--out', required=True, help='new prefix for SVG and JSON')
    bx.cli(run,p)
