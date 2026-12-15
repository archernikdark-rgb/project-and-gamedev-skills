"""Explicit world-space construction. Keep guides and surface controls separate."""
import bpy
from mathutils import Vector

def guide(name, points):
    data = bpy.data.curves.new(name, 'CURVE')
    data.dimensions = '3D'
    spline = data.splines.new('POLY')
    spline.points.add(len(points)-1)
    for p, xyz in zip(spline.points, points):
        p.co = (*xyz, 1)
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    obj.hide_render = True
    obj.show_in_front = True
    return obj

def profile(origin, across, up, offsets):
    """Independent section frame. Offsets are (lateral, height) in scene units."""
    u = Vector(across).normalized()
    v = Vector(up) - u * u.dot(Vector(up))
    if min(u.length, v.length) < 1e-7:
        raise ValueError('degenerate frame')
    return [Vector(origin) + u*x + v.normalized()*y for x, y in offsets]

def transition(a, b, ta, tb, steps=6):
    """Cubic Hermite bridge with explicit end derivatives along the join."""
    a, b, ta, tb = map(Vector, (a,b,ta,tb))
    if steps < 1:
        raise ValueError('steps must be positive')
    def sample(t):
        return a*(1-3*t*t+2*t**3)+b*(3*t*t-2*t**3)+ta*t*(1-t)**2+tb*t*t*(t-1)
    return [sample(i/steps) for i in range(steps+1)]

def loft(name, rows, closed=False, caps=False):
    """Join corresponding samples. For closed rows do not repeat first point."""
    n = len(rows[0]) if rows else 0
    if len(rows)<2 or n < (3 if closed else 2) or any(len(r)!=n for r in rows) or (caps and not closed):
        raise ValueError('need compatible rows and closed profiles for caps')
    faces = []
    for i in range(len(rows)-1):
        for j in range(n if closed else n-1):
            a, b = i*n+j, i*n+(j+1)%n
            faces.append((a,b,b+n,a+n))
    if caps:
        faces.extend([tuple(reversed(range(n))), tuple(range((len(rows)-1)*n,len(rows)*n))])
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([p for r in rows for p in r], [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj
