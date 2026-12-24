"""Original Blender primitives for 3D sets and drawn 2D-style actors."""
import bpy, math, random
from mathutils import Vector

def material(name, color, rough=.7, metal=0, texture=0):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1);m.use_nodes=True
    n=m.node_tree.nodes; l=m.node_tree.links; s=n.get("Principled BSDF")
    s.inputs["Base Color"].default_value=(*color,1);s.inputs["Roughness"].default_value=rough;s.inputs["Metallic"].default_value=metal
    if texture:
        noise=n.new("ShaderNodeTexNoise");noise.inputs["Scale"].default_value=texture;noise.inputs["Detail"].default_value=3
        ramp=n.new("ShaderNodeValToRGB");ramp.color_ramp.elements[0].color=(*(v*.62 for v in color),1);ramp.color_ramp.elements[1].color=(*(min(1,v*1.33) for v in color),1)
        l.new(noise.outputs["Fac"],ramp.inputs[0]);l.new(ramp.outputs[0],s.inputs["Base Color"])
        bump=n.new("ShaderNodeBump");bump.inputs["Strength"].default_value=.18;bump.inputs["Distance"].default_value=.055
        l.new(noise.outputs["Fac"],bump.inputs["Height"]);l.new(bump.outputs[0],s.inputs["Normal"])
    return m

def box(name,loc,dims,mat,bevel=.025):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.dimensions=dims
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(mat)
    if bevel:
        b=o.modifiers.new("Edge finish","BEVEL");b.width=bevel;b.segments=2
        if hasattr(o.data, "use_auto_smooth"): o.data.use_auto_smooth=True
        o.modifiers.new("Weighted normals","WEIGHTED_NORMAL")
    return o

def shape(name, points, y, mat):
    me=bpy.data.meshes.new(name);me.from_pydata([(x,y,z) for x,z in points],[],[list(range(len(points)))]);me.update()
    o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);o.data.materials.append(mat);return o

def ellipse(name,x,z,rx,rz,y,mat,n=48,irregular=0):
    pts=[]
    for i in range(n):
        a=2*math.pi*i/n;k=1+irregular*math.sin(3*a+.5)
        pts.append((x+rx*k*math.cos(a), z+rz*k*math.sin(a)))
    return shape(name,pts,y,mat)

def line(name, points,y,mat,r=.025):
    cr=bpy.data.curves.new(name,"CURVE");cr.dimensions="3D";cr.bevel_depth=r;cr.bevel_resolution=3
    sp=cr.splines.new("POLY");sp.points.add(len(points)-1)
    for i,(x,z) in enumerate(points):sp.points[i].co=(x,y,z,1)
    o=bpy.data.objects.new(name,cr);bpy.context.collection.objects.link(o);o.data.materials.append(mat);return o

def update_line(obj,points,y):
    for p,(x,z) in zip(obj.data.splines[0].points,points):p.co=(x,y,z,1)

def light(name,typ,loc,energy,col,size=3,target=(0,0,1)):
    d=bpy.data.lights.new(name,typ);d.energy=energy;d.color=col
    if typ=="AREA":d.shape="DISK";d.size=size
    o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(target)-o.location).to_track_quat("-Z","Y").to_euler();return o

def camera_at(cam,pos,target,lens):
    cam.location=pos;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat("-Z","Y").to_euler();cam.data.lens=lens

def scene_settings(out,width,height,samples=12):
    s=bpy.context.scene;s.render.engine="CYCLES";s.cycles.device="CPU";s.cycles.samples=samples;s.cycles.use_denoising=False # Portable default: distribution builds may lack OIDN. Raise samples for final, enable only if tested.
    s.render.threads_mode="FIXED";s.render.threads=6
    s.render.resolution_x=width;s.render.resolution_y=height;s.render.resolution_percentage=100;s.render.fps=30
    s.render.image_settings.file_format="PNG";s.render.filepath=str(out)
    try: s.view_settings.view_transform="AgX"
    except (TypeError, ValueError): s.view_settings.view_transform="Filmic"
    s.world.color=(.32,.38,.48)
    return s
