import bpy, sys, os, math
from mathutils import Vector

def arg(name, default):
    args = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
    return args[args.index(name)+1] if name in args else default

OUT = arg("--output", "/tmp/mundo-do-se-preview.mp4")
SECONDS = max(4, min(30, int(arg("--seconds", "12"))))
FPS = 24
bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)

def mat(name, color, rough=0.65, metallic=0):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
    bs=m.node_tree.nodes.get("Principled BSDF"); bs.inputs["Base Color"].default_value=(*color,1)
    bs.inputs["Roughness"].default_value=rough; bs.inputs["Metallic"].default_value=metallic
    return m

navy=mat("Azul noite",(.025,.055,.13)); skin=mat("Pele",(.72,.43,.29)); hair=mat("Cabelo castanho",(.09,.045,.025))
blue=mat("Jaqueta azul",(.045,.19,.48)); lilac=mat("Jaqueta violeta",(.31,.16,.55)); white=mat("Olhos",(.92,.94,1))
gold=mat("Luz do céu",(.95,.57,.18)); grass=mat("Grama",(.07,.19,.13)); cloud=mat("Nuvem",(.34,.42,.56))

def uv(name, loc, scale, material):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale; o.data.materials.append(material)
    bpy.ops.object.shade_smooth(); return o

def cube(name, loc, scale, material, bevel=.12):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o=bpy.context.object
    o.name=name; o.dimensions=scale; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(material)
    if bevel:
        mod=o.modifiers.new("Bordas suaves","BEVEL"); mod.width=bevel; mod.segments=3
        o.modifiers.new("Normais","WEIGHTED_NORMAL")
    return o

def character(name, x, jacket, hairmat):
    # Corpo estilizado original, com cabeça, cabelo, olhos e membros articuláveis.
    cube(name+"_torso",(x,0,1.55),(.78,.48,1.0),jacket)
    uv(name+"_head",(x,0,2.42),(.43,.39,.48),skin)
    uv(name+"_hair",(x,-.015,2.72),(.45,.40,.24),hairmat)
    for dx in (-.15,.15):
        uv(name+"_eye",(x+dx,-.355,2.48),(.065,.035,.085),white)
        uv(name+"_pupil",(x+dx,-.389,2.48),(.027,.018,.04),navy)
    for dx in (-.48,.48):
        arm=cube(name+"_arm",(x+dx,0,1.62),(.22,.25,.82),jacket)
        arm.rotation_euler[1]=(-.12 if dx<0 else .12)
    for dx in (-.2,.2):
        cube(name+"_leg",(x+dx,0,.72),(.25,.3,.65),navy)
    return bpy.data.objects.get(name+"_head")

# Cenário: mirante de Vale do Vento.
cube("Terreno",(0,0,-.25),(24,18,.5),grass,0)
for i in range(7):
    x=-9+i*3
    cube("Casa_"+str(i),(x,4,1.0),(2.1,2,2),navy)
    # telhado simples
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=1.55, radius2=0, depth=1.25, location=(x,4,2.55), rotation=(0,0,math.pi/4))
    bpy.context.object.name="Telhado_"+str(i); bpy.context.object.data.materials.append(lilac)
uv("Sol",(5,7,8),(1.15,1.15,1.15),gold)
for i in range(5):
    c=uv("Nuvem_"+str(i),(-7+i*3.4,7,6.2+math.sin(i)*.4),(1.5,.55,.5),cloud)
    c.keyframe_insert(data_path="location",frame=1)
    c.location.x+=2.0; c.keyframe_insert(data_path="location",frame=SECONDS*FPS)
theo=character("Theo",-1.2,blue,hair)
maya=character("Maya",1.2,lilac,hair)
# Movimento sutil de câmera e personagens para dar vida à prévia.
for obj, amp in ((theo,.12),(maya,.08)):
    obj.location.z-=amp; obj.keyframe_insert(data_path="location",frame=1)
    obj.location.z+=amp*2; obj.keyframe_insert(data_path="location",frame=SECONDS*FPS//2)
    obj.location.z-=amp; obj.keyframe_insert(data_path="location",frame=SECONDS*FPS)
bpy.ops.object.camera_add(location=(0,-13,4.2)); cam=bpy.context.object
cam.rotation_euler=(math.radians(78),0,0); cam.data.lens=42
bpy.context.scene.camera=cam
# Luz principal e preenchimento.
bpy.ops.object.light_add(type="AREA", location=(-4,-6,9)); key=bpy.context.object
key.data.energy=1500; key.data.shape="DISK"; key.data.size=8
bpy.ops.object.light_add(type="AREA", location=(5,2,6)); fill=bpy.context.object
fill.data.energy=700; fill.data.size=7
scene=bpy.context.scene; scene.render.engine="BLENDER_EEVEE"
scene.render.resolution_x=1280; scene.render.resolution_y=720; scene.render.resolution_percentage=100
scene.render.fps=FPS; scene.frame_start=1; scene.frame_end=SECONDS*FPS
# Blender 5 no longer exposes FFMPEG as an image file format.
# Render PNG frames; FFmpeg assembles the final MP4 in the workflow.
scene.render.image_settings.file_format="PNG"
scene.render.image_settings.color_mode="RGBA"
frames_dir=os.path.join(os.path.dirname(OUT) or ".", "frames")
os.makedirs(frames_dir, exist_ok=True)
scene.render.filepath=os.path.join(frames_dir, "frame_")
scene.world.color=(.035,.045,.09)
scene.view_settings.view_transform="Standard"
scene.render.image_settings.color_mode="RGB"
scene.frame_set(1)
os.makedirs(os.path.dirname(OUT) or ".",exist_ok=True)
bpy.ops.render.render(animation=True)
print("PREVIEW_RENDERED="+OUT)
