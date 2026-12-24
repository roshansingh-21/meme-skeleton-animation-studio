"""Original 6-second visual proof: expressive ink actor, 3D street, contact and reaction."""
import bpy, sys, math, random, json, os, struct
from pathlib import Path
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE))
from timeline import load_plan,sample_camera,ease,two_link,mix
from blender_scene import *
plan_path,out,w,h,step,samples=sys.argv[sys.argv.index("--")+1:]
out=Path(out).resolve();out.mkdir(parents=True,exist_ok=True)
p=load_plan(plan_path);w,h,step,samples=map(int,(w,h,step,samples));count=180
bpy.ops.object.select_all(action="SELECT");bpy.ops.object.delete(use_global=False)
s=scene_settings(out,w,h,samples);s.cycles.max_bounces=5;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=3
random.seed(71)
stone=[material("Paver "+str(i),(.31+i*.021,.30+i*.018,.27+i*.017),rough=.86,texture=24) for i in range(4)]
road=material("Weathered asphalt",(.077,.085,.092),rough=.85,texture=42)
mortar=material("Mortar",(.19,.18,.16),texture=14)
brick=[material("Brick "+str(i),(.31+i*.025,.12+i*.01,.065+i*.006),rough=.8,texture=18) for i in range(5)]
wood=material("Walnut",(.17,.072,.035),rough=.68,texture=12)
trim=material("Painted deep teal",(.035,.17,.145),rough=.6,texture=8)
cream=material("Painted cream",(.77,.69,.51),rough=.6,texture=15)
brass=material("Brass",(.54,.34,.10),rough=.39,metal=.8)
glass=bpy.data.materials.new("Thin reflective shop glazing");glass.use_nodes=True
n=glass.node_tree.nodes;n.clear();l=glass.node_tree.links
t=n.new("ShaderNodeBsdfTransparent");t.inputs[0].default_value=(.80,.93,1,1)
g=n.new("ShaderNodeBsdfGlossy");g.inputs["Roughness"].default_value=.10
f=n.new("ShaderNodeFresnel");f.inputs["IOR"].default_value=1.45
m=n.new("ShaderNodeMixShader");m.inputs[0].default_value=.075;l.new(t.outputs[0],m.inputs[1]);l.new(g.outputs[0],m.inputs[2]);o=n.new("ShaderNodeOutputMaterial");l.new(m.outputs[0],o.inputs[0])
ink=material("Warm charcoal",(.014,.012,.018),rough=.8)
skin=material("Warm illustrated face",(.89,.76,.59),rough=.86)
shirt=material("Ochre sweater",(.82,.31,.07),rough=.8)
shade=material("Sweater undertone",(.48,.14,.034),rough=.8)
hair=material("Dark brown hair",(.11,.045,.025),rough=.9)
paper=material("Coffee cup",(.82,.74,.56),rough=.75)
lid=material("Coffee lid",(.045,.035,.027),rough=.68)
water=material("Puddle",(.10,.17,.19),rough=.12,metal=.32)
greens=[material("Leaves "+str(i),(.055+i*.027,.17+i*.044,.037+i*.008),rough=.8) for i in range(4)]
# Geometric facade with full interior aperture, individual masonry and trim.
box("Road", (0,-4,-.20),(18,10,.24),road)
box("Sidewalk", (0,.3,-.085),(14,3.5,.17),mortar)
for i in range(-8,9):
 for j in range(-2,5):
    x=i*.62+((j+1)%2)*.31;y=j*.57
    if abs(x-.31)<.02 and j==0:continue
    box("Staggered paver",(x,y,.008),(.601,.55,.043),random.choice(stone),.007)
tile=box("Loose tile",(.31,0,.008),(.60,.55,.043),stone[2],.009)
for i in range(-8,9): box("Curb",(i*.85,-1.66,.012),(.82,.24,.19),stone[3],.012)
# Dark wet patch and shallow irregular reflecting puddle in front of actor.
pts=[]
for i in range(64):
 a=2*math.pi*i/64; r=1+.12*math.sin(5*a)+.06*math.cos(7*a)
 pts.append((.39+.68*r*math.cos(a),-.56+.32*r*math.sin(a),.035))
mesh=bpy.data.meshes.new("Puddle outline");mesh.from_pydata(pts,[],[list(range(64))]);mesh.update()
puddle=bpy.data.objects.new("Puddle",mesh);bpy.context.collection.objects.link(puddle);puddle.data.materials.append(water)
# Cafe facade, dark recessed interior with actual fixtures, windows and glass.
box("Building back",(0,4.05,2.65),(12,.3,5.3),mortar)
box("Ground floor",(0,2.96,-.01),(12,2.1,.12),wood)
for row in range(17):
 z=.15+row*.31
 for i in range(-9,10):
    x=i*.65+(row%2)*.325
    if z<3.0 and -3.65<x<3.65:continue
    box("Brick depth",(x,1.92,z),(.618,.19,.282),random.choice(brick),.012)
for x in [-3.5,0,3.5]:
 box("Decorative pilaster",(x,1.81,1.58),(.20,.31,3.1),trim,.025)
for x in [-1.75,1.75]:
 box("Window lower panel",(x,1.79,.36),(3.1,.2,.65),trim,.025)
 box("Glass pane",(x,1.88,1.76),(3.12,.018,2.13),glass,.004)
 for xx in [-1.55,0,1.55]:box("Window mullion",(x+xx,1.81,1.75),(.065,.16,2.25),wood,.008)
 for z in [.68,1.97,2.85]:box("Window rail",(x,1.79,z),(3.25,.14,.07),wood,.009)
 box("Stone sill",(x,1.69,.65),(3.30,.36,.1),cream,.02)
box("Cafe fascia",(0,1.71,3.21),(7.35,.24,.48),trim,.035)
box("Fascia border",(0,1.56,3.21),(6.95,.08,.32),wood,.025)
font=bpy.data.curves.new("Cafe lettering","FONT");font.body="CAFE  •  COFFEE";font.align_x="CENTER";font.size=.24;font.extrude=.002
ob=bpy.data.objects.new("Cafe sign lettering",font);bpy.context.collection.objects.link(ob);ob.rotation_euler=(math.pi/2,0,0);ob.location=(0,1.503,3.14);ob.data.materials.append(cream)
for x in [-2.5,1.8]:
 box("Cafe inside table",(x,2.7,.86),(1.05,.73,.10),wood,.026)
 for dx in [-.41,.41]:
  for yy in [2.43,2.97]:box("Table leg",(x+dx,yy,.42),(.08,.08,.84),wood,.012)
 for yy in [2.13,3.26]:
  box("Chair seat",(x,yy,.45),(.43,.43,.08),wood)
  box("Chair back",(x,yy+.18,.77),(.42,.08,.58),wood)
  for dx in [-.15,.15]:
   for dy in [-.15,.15]:box("Chair leg",(x+dx,yy+dy,.23),(.055,.055,.45),wood,.008)
 light("Interior warm practical","AREA",(x,2.7,2.7),260,(1,.70,.43),1,target=(x,2.7,.4))
for x in [-4.1,4.1]:
 box("Terracotta planter",(x,1.15,.21),(.70,.66,.42),brick[2],.035)
 for k in range(24):
  xx=x+random.uniform(-.3,.3);yy=1.15+random.uniform(-.25,.25);zz=random.uniform(.47,.91)
  bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=random.uniform(.09,.19),location=(xx,yy,zz))
  leaf=bpy.context.object;leaf.scale=(.8,.6,1.4);leaf.data.materials.append(random.choice(greens))
for x in [-2.55,2.55]:
    box("Facade brass plate",(x,1.51,2.98),(.14,.045,.18),brass,.018)
    box("Lamp arm",(x,1.43,3.00),(.05,.28,.05),brass,.015)
    bpy.ops.mesh.primitive_cone_add(vertices=24,radius1=.12,radius2=.06,depth=.13,location=(x,1.29,2.96))
    bpy.context.object.data.materials.append(brass)
    light("Warm street lantern","POINT",(x,1.26,2.87),12,(1,.63,.30))
for x in [-2.8,2.8]:
    box("Window flowerbox",(x,1.45,.78),(.65,.32,.22),wood,.025)
    for j in range(13):
       xx=x+random.uniform(-.28,.28);yy=1.47+random.uniform(-.12,.12);zz=.92+random.uniform(0,.13)
       bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.085,location=(xx,yy,zz))
       bpy.context.object.scale=(.8,.7,1.2);bpy.context.object.data.materials.append(random.choice(greens))
# Flat, deliberately shaped, layered 2D illustrations facing the viewer with world contact.
Y=-.15
head=[]
def hp(o):head.append(o);return o
outline=[(-.20,.07),(-.22,.19),(-.18,.285),(-.06,.325),(.065,.31),(.17,.26),(.212,.15),(.24,.065),(.30,.01),(.235,-.025),(.21,-.15),(.14,-.235),(.045,-.265),(-.09,-.24),(-.18,-.17),(-.215,-.055)]
def smooth_outline(points):
    result=[]
    for i,a in enumerate(points):
        p0=points[i-1];p1=a;p2=points[(i+1)%len(points)];p3=points[(i+2)%len(points)]
        for j in range(5):
            u=j/5
            result.append(tuple(.5*((2*p1[k])+(-p0[k]+p2[k])*u+(2*p0[k]-5*p1[k]+4*p2[k]-p3[k])*u*u+(-p0[k]+3*p1[k]-3*p2[k]+p3[k])*u*u*u) for k in range(2)))
    return result
outline=smooth_outline(outline)
hp(shape("Organic head ink",outline,Y-.050,ink))
hp(shape("Face contour",[(x*.92,z*.925) for x,z in outline],Y-.056,skin))
hp(shape("Hair silhouette",[(-.217,.055),(-.23,.19),(-.18,.292),(-.065,.34),(.072,.326),(.175,.269),(.212,.167),(.12,.181),(.041,.233),(-.055,.169),(-.13,.115),(-.16,.025)],Y-.064,hair))
hp(ellipse("Ear",-.17,-.028,.038,.055,Y-.071,skin))
eyes=[]
for x in [-.035,.115]: eyes.append(hp(ellipse("Eye",x,.035,.017,.027,Y-.078,ink)))
brows=[hp(line("Brow",[(x-.035,.09),(x+.035,.105)],Y-.079,ink,.009)) for x in [-.035,.115]]
mouth=hp(line("Mouth",[(.025,-.102),(.07,-.112),(.124,-.106)],Y-.081,ink,.012))
group=bpy.data.objects.new("Head group",None);bpy.context.collection.objects.link(group)
for o in head:o.parent=group
torso_outline=[(-.205,.46),(-.16,.54),(.08,.55),(.19,.49),(.21,.28),(.14,.015),(-.13,.015),(-.21,.30)]
body=shape("Sweater ink",torso_outline,Y-.022,ink)
fill=shape("Sweater fill",[(x*.90,z*.94+.012) for x,z in torso_outline],Y-.029,shirt)
seam=line("Sleeve seam",[(.13,.47),(.125,.31)],Y-.036,shade,.011)
neck=shape("Neck",[(-.065,.49),(.065,.49),(.06,.61),(-.064,.61)],Y-.017,skin)
neararm=line("Near arm",[(0,0)]*3,Y-.046,ink,.022)
fararm=line("Far arm",[(0,0)]*3,Y+.008,ink,.019)
sleeve=line("Near long sleeve",[(0,0)]*2,Y-.051,shirt,.049)
cuff=line("Cuff",[(0,0)]*2,Y-.057,shade,.032)
hand=ellipse("Gripping hand",0,0,.057,.047,Y-.140,ink)
free_hand=ellipse("Free hand",0,0,.037,.041,Y+.001,ink)
legs=[line("Near leg",[(0,0)]*3,Y-.034,ink,.024),line("Far leg",[(0,0)]*3,Y+.005,ink,.021)]
shoes=[line("Near shoe",[(0,0)]*2,Y-.035,ink,.032),line("Far shoe",[(0,0)]*2,Y+.005,ink,.032)]
# Cup (3D paper cone + lid), always follows evaluated hand.
bpy.ops.mesh.primitive_cone_add(vertices=32,radius1=.044,radius2=.064,depth=.155)
cup=bpy.context.object;cup.name="Paper coffee cup";cup.data.materials.append(paper)
bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=.069,depth=.021)
cup_lid=bpy.context.object;cup_lid.name="Coffee lid";cup_lid.data.materials.append(lid)
droplets=[]
for i in range(14):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=8,ring_count=4,radius=.022);o=bpy.context.object;o.data.materials.append(water);droplets.append(o)
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam
light("Warm directional key","AREA",(-3.4,-4.6,6.8),1600,(1,.82,.63),5,target=(0,0,1))
light("Sky fill","AREA",(3.2,-.8,5.0),780,(.65,.81,1),5,target=(0,0,1))
light("Warm edge","AREA",(-1.8,1.4,4.0),360,(1,.69,.39),2,target=(0,0,1))
# Stable discrete step foot anchors; stance foot stays fixed, swing follows a lifted arc.
def foot_path(f,keys):
 for (a,x0,z0),(b,x1,z1) in zip(keys,keys[1:]):
  if f<=b:
   u=(f-a)/(b-a)
   return (mix(x0,x1,ease(u)),mix(z0,z1,ease(u))+(0.13*math.sin(math.pi*u) if x0!=x1 else 0))
 return keys[-1][1:]
near=[(0,-1.28,.072),(13,-1.28,.072),(31,-.57,.072),(53,-.57,.072),(70,.31,.072),(83,.31,.11),(104,.83,.072),(179,.83,.072)]
far=[(0,-1.57,.072),(14,-.92,.072),(31,-.92,.072),(48,-.14,.072),(70,-.14,.072),(83,.42,.072),(179,.42,.072)]
states=[]
for f in range(count):
    stumble=math.sin(math.pi*max(0,min(1,(f-53)/57))) if 53<=f<=110 else 0
    tip=.18*ease((f-58)/10)*(1-ease((f-81)/22))
    tile.rotation_euler.y=tip
    a,b=foot_path(f,near),foot_path(f,far)
    if 65<=f<=83:a=(a[0],a[1]+.025*math.sin(tip*5))
    hipx=(a[0]+b[0])*.5+.045*stumble
    hipz=.935-.075*stumble
    for o in [body,fill,seam,neck]:
        o.location=(hipx,0,hipz);o.rotation_euler.y=0
    group.location=(hipx+.06*stumble,0,hipz+.78);group.rotation_euler.y=.09*stumble
    worry=ease((f-52)/10)*(1-ease((f-113)/18))
    smile=ease((f-131)/15)
    for i,x in enumerate([-.035,.115]):
        update_line(brows[i],[(x-.035,.09+.048*worry),(x+.035,.102+.027*worry)],Y-.079)
        eyes[i].scale.z=1+.35*worry
    update_line(mouth,[(.025,-.103+.02*smile),(.070,-.112-.04*worry),(.124,-.106+.025*smile)],Y-.081)
    sh=(hipx+.14,hipz+.45)
    goal=(hipx+.37+.13*stumble,hipz+.30+.17*stumble)
    elbow,end,err=two_link(sh,goal,.28,.28,-1)
    update_line(neararm,[sh,elbow,end],Y-.046)
    update_line(sleeve,[sh,(mix(sh[0],elbow[0],.86),mix(sh[1],elbow[1],.86))],Y-.051)
    update_line(cuff,[(mix(sh[0],elbow[0],.82),mix(sh[1],elbow[1],.82)),elbow],Y-.057)
    hand.location=(end[0],0,end[1]);cup.location=(end[0]+.03,Y-.065,end[1]+.026);cup_lid.location=(cup.location.x,cup.location.y,cup.location.z+.085)
    sh2=(hipx-.13,hipz+.45);e2,en2,err2=two_link(sh2,(hipx-.28-.20*stumble,hipz+.04+.25*stumble),.27,.27,1)
    update_line(fararm,[sh2,e2,en2],Y+.008);free_hand.location=(en2[0],0,en2[1])
    foot_errors=[]
    for i,(l,shoe,anchor) in enumerate(zip(legs,shoes,[a,b])):
        hip=(hipx+(.04 if i==0 else -.04),hipz+.01)
        elbow,endpos,er=two_link(hip,anchor,.48,.48,1)
        y=Y-.034 if i==0 else Y+.005
        update_line(l,[hip,elbow,endpos],y);update_line(shoe,[(endpos[0]-.035,endpos[1]),(endpos[0]+.13,endpos[1])],y)
        foot_errors.append(er)
    for i,o in enumerate(droplets):
        age=(f-67)/30;life=.45+.025*(i%4)
        active=0<=age<=life
        o.hide_render=not active
        if active:
            theta=2*math.pi*i/len(droplets)
            o.location=(.31+math.cos(theta)*age*(.6+i%3*.15),-.36+math.sin(theta)*age*.7,.045+(1.55+i%3*.22)*age-3.8*age*age)
            o.hide_render=o.location.z<.035
    pos,target,lens=sample_camera(p["camera"],f);camera_at(cam,pos,target,lens)
    states.append({"frame":f,"checks":{"cup_grip":err<.006,"free_arm":err2<.006,"legs_reachable":max(foot_errors)<.006},"foot_ik_error":foot_errors,"cup_ik_error":err})
    if f%step==0:
        frame=out/f"frame_{f:04d}.png";valid=False
        if os.environ.get("MS_RESUME")=="1" and frame.exists() and frame.stat().st_size>=36:
            with frame.open("rb") as file:
                header=file.read(24);file.seek(-12,2);end=file.read()
            valid=len(header)==24 and header.startswith(b"\x89PNG\r\n\x1a\n") and struct.unpack(">II",header[16:24])==(w,h) and b"IEND" in end
        if not valid:s.render.filepath=str(frame);bpy.ops.render.render(write_still=True)
(out/"state.json").write_text(json.dumps(states,indent=2))
