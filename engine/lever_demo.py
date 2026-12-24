"""Two-second original workshop scene. Example, not a general automatic story generator."""
import bpy,sys,math,random,json,os,struct
from pathlib import Path
from mathutils import Vector
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE))
from timeline import load_plan,sample_camera,ease,two_link
from blender_scene import *
a=sys.argv[sys.argv.index('--')+1:]
plan_path,out,w,h,step,samples=a
out=Path(out).resolve();out.mkdir(parents=True,exist_ok=True)
p=load_plan(plan_path);count=round(p['duration']*30);w,h,step,samples=map(int,(w,h,step,samples))
bpy.ops.object.select_all(action="SELECT");bpy.ops.object.delete(use_global=False)
s=scene_settings(out,w,h,samples)
stone=material("slate paving",(.20,.23,.20),texture=19)
wood=material("warm timber",(.40,.20,.065),rough=.58,texture=8)
darkwood=material("endgrain",(.18,.08,.03),texture=11)
brick=[material("brick "+str(i),(.29+i*.022,.105+i*.009,.045+i*.004),texture=25) for i in range(4)]
mortar=material("warm mortar",(.24,.21,.17),texture=15)
ink=material("charcoal drawing",(.018,.014,.023),rough=.85)
skin=material("paper warm",(.90,.77,.57),rough=.85)
shirt=material("work jacket ochre",(.88,.36,.075),rough=.8)
hair=material("chestnut",(.21,.08,.027),rough=.8)
beam=material("aged teal beam",(.025,.20,.13),rough=.47,texture=12)
metal=material("steel",(.40,.46,.48),rough=.32,metal=.7)
green=[material("leaf "+str(i),(.08+i*.022,.23+i*.035,.075),rough=.8) for i in range(3)]
random.seed(12)
box("foundation",(0,-4,-.12),(14,19,.22),stone)
for i in range(-5,6):
 for j in range(-12,5):
    box("paver",(i*.86+(j%2)*.43,j*.82,-.016),(.835,.795,.07),stone,.012)
box("rear wall",(0,2.4,3.10),(11,.25,6.2),mortar)
for row in range(20):
 for k in range(-8,9):
    x=k*.64+(row%2)*.32
    box("masonry",(x,2.25,.16+row*.31),(.60,.15,.275),random.choice(brick),.016)
box("window recess",(-2.4,2.12,1.95),(1.7,.15,1.64),darkwood,.04)
box("window glass",(-2.4,2.02,1.95),(1.45,.08,1.39),material("blue window glass",(.075,.20,.27),rough=.25,metal=.35),.035)
for i in [-.7,0,.7]:box("window mullion",(-2.4+i,1.96,1.95),(.065,.12,1.53),wood)
box("window horizontal",(-2.4,1.96,1.95),(1.55,.12,.065),wood)
for y in [1.30,1.73]:
 box("tool bench top",(2.6,y,.72),(2.1,.24,.13),wood)
for x in [1.66,3.53]:
 for y in [1.30,1.73]:box("bench leg",(x,y,.31),(.12,.13,.62),darkwood)
for j in range(5):
 box("tool block",(2.0+j*.27,1.52,.88),(.16,.22,.15+j%2*.04),metal,.015)
for x in [-3.6,3.65]:
 box("planter",(x,1.3,.19),(.7,.65,.38),darkwood)
 for i in range(18):
    px=x+random.uniform(-.3,.3);py=1.3+random.uniform(-.25,.25);pz=random.uniform(.43,.78)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.17,location=(px,py,pz));o=bpy.context.object;o.scale=(.8,.5,1.3);o.data.materials.append(random.choice(green))
box("fulcrum foot",(0,0,.12),(.58,.75,.23),darkwood,.03)
box("fulcrum tower",(0,0,.44),(.26,.55,.64),wood,.025)
pivot=.80
beam_obj=box("lever",(0,0,pivot),(2.9,.40,.16),beam,.03)
crate=box("crate",(-1.05,0,1.15),(.65,.55,.56),wood,.025)
slats=[]
for z in [-.19,.19]:
 slats.append((box("crate band",(-1.05,-.298,1.15+z),(.70,.06,.07),darkwood,.01),z))
# Flat illustrated worker, ink drawn on plane in front of lever.
Y=-.25
rootx=1.68
# local x,z coordinates are explicit, transformed once per frame for acting.
head_parts=[]
def add(o):head_parts.append(o);return o
add(ellipse("head ink",0,0,.245,.285,Y-.040,ink,irregular=.03))
add(ellipse("face",0,0,.217,.257,Y-.045,skin,irregular=.03))
add(shape("hair cap",[(-.22,.05),(-.22,.19),(-.12,.26),(.07,.28),(.22,.17),(.19,.06),(.05,.13),(-.08,.08)],Y-.052,hair))
for xx in [-.075,.067]:add(ellipse("eye",xx,.025,.018,.032,Y-.06,ink))
add(line("brows",[(-.12,.085),(-.04,.095)],Y-.06,ink,.009))
add(line("mouth",[(-.035,-.095),(0,-.105),(.045,-.087)],Y-.06,ink,.012))
group=bpy.data.objects.new("head pivot",None);bpy.context.collection.objects.link(group)
for o in head_parts:o.parent=group
body_outline=shape("jacket outline",[(-.24,.39),(-.17,.50),(.13,.51),(.21,.41),(.16,.05),(-.16,0)],Y-.02,ink)
body=shape("jacket",[(-.20,.38),(-.15,.47),(.11,.48),(.17,.40),(.13,.07),(-.13,.03)],Y-.025,shirt)
collar=shape("collar",[(-.08,.49),(0,.35),(.08,.49)],Y-.031,skin)
seam=line("jacket seam",[(0,.35),(0,.08)],Y-.033,ink,.009)
arm=line("grip arm",[(0,0)]*3,Y-.036,ink,.029)
backarm=line("far arm",[(0,0)]*3,Y+.01,ink,.024)
hand=ellipse("hand",0,0,.052,.045,Y-.05,ink)
leg1=line("near leg",[(0,0)]*3,Y-.024,ink,.029);leg2=line("far leg",[(0,0)]*3,Y+.003,ink,.028)
foot1=line("near shoe",[(1.70,.05),(1.49,.05)],Y-.024,ink,.033)
foot2=line("far shoe",[(1.98,.05),(1.78,.05)],Y+.003,ink,.032)
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam
light("warm key","AREA",(-3,-4,5),1000,(1,.80,.62),4)
light("cool sky fill","AREA",(3,-1,5),750,(.68,.83,1),4)
light("back window bounce","AREA",(-2,1.7,4),550,(1,.72,.47),3)
states=[]
for f in range(count):
    push=ease((f-8)/38);ang=-.25*push
    beam_obj.rotation_euler.y=-ang
    contact_x=-1.05*math.cos(ang)-.08*math.sin(ang)
    contact_z=pivot-1.05*math.sin(ang)+.08*math.cos(ang)
    lx=contact_x-.28*math.sin(ang);z=contact_z+.28*math.cos(ang)
    crate.location=(lx,0,z);crate.rotation_euler.y=-ang
    for obj,offset in slats:
        obj.location=(lx-offset*math.sin(ang),-.298,z+offset*math.cos(ang));obj.rotation_euler.y=-ang
    hip=(rootx-.09*push,.88-.11*push)
    body.location=(hip[0],0,hip[1]);body_outline.location=body.location;collar.location=body.location;seam.location=body.location
    group.location=(hip[0]-.04*push,0,hip[1]+.79);group.rotation_euler.y=-.09*push;group.scale=(1.15,1,1.15)
    grip=(1.18*math.cos(ang),pivot+1.18*math.sin(ang)+.06)
    sh=(hip[0]-.15,hip[1]+.42)
    elbow,end,err=two_link(sh,grip,.47,.47,-1)
    update_line(arm,[sh,elbow,end],Y-.036);hand.location=(end[0],0,end[1])
    sh2=(hip[0]+.12,hip[1]+.39)
    eb2,end2,_=two_link(sh2,(hip[0]+.30,hip[1]+.14),.29,.28,1)
    update_line(backarm,[sh2,eb2,end2],Y+.01)
    for l,anchor,bend in [(leg1,(1.70,.09),-1),(leg2,(1.98,.09),1)]:
        e,ed,_=two_link(hip,anchor,.47,.47,bend);update_line(l,[hip,e,anchor],Y-.024 if l==leg1 else Y+.003)
    pos,target,lens=sample_camera(p['camera'],f);camera_at(cam,pos,target,lens)
    states.append({"frame":f,"grip_error_m":round(err,7),"camera":pos,"target":target,"crate_bottom":round(z-.28*math.cos(ang),7),"beam_at_crate":round(contact_z,7)})
    if f%step==0:
        frame=out/f"frame_{f:04d}.png"
        valid=False
        if os.environ.get("MS_RESUME")=="1" and frame.exists() and frame.stat().st_size>=36:
            with frame.open("rb") as file:
                header=file.read(24);file.seek(-12,2);end=file.read()
            valid=len(header)==24 and header.startswith(b"\x89PNG\r\n\x1a\n") and struct.unpack(">II",header[16:24])==(w,h) and b"IEND" in end
        if not valid:
            s.render.filepath=str(frame);bpy.ops.render.render(write_still=True)
(out/"state.json").write_text(json.dumps(states,indent=2))
