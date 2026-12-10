"""Independent miniature garden asset. Procedural geometry; no borrowed image or matcha crop."""
import bpy, math, json, random
from pathlib import Path
from mathutils import Vector, noise
from bpy_extras.object_utils import world_to_camera_view
random.seed(71)
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
scene=bpy.context.scene
out=Path.cwd()/'site'/'media'
out.mkdir(parents=True,exist_ok=True)

def shader(name,low,high,rough=.85,scale=6,bump=.18):
 m=bpy.data.materials.new(name);m.use_nodes=True
 n=m.node_tree.nodes;links=m.node_tree.links;bs=n.get('Principled BSDF')
 bs.inputs['Roughness'].default_value=rough
 tex=n.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=scale;tex.inputs['Detail'].default_value=5;tex.inputs['Roughness'].default_value=.73
 ramp=n.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].position=.18;ramp.color_ramp.elements[0].color=(*low,1);ramp.color_ramp.elements[1].position=.83;ramp.color_ramp.elements[1].color=(*high,1)
 links.new(tex.outputs['Fac'],ramp.inputs[0]);links.new(ramp.outputs[0],bs.inputs['Base Color'])
 b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump;b.inputs['Distance'].default_value=.12;links.new(tex.outputs['Fac'],b.inputs['Height']);links.new(b.outputs[0],bs.inputs['Normal'])
 return m
stone=shader('weathered dark limestone',(.048,.045,.035),(.35,.29,.19),.85,8,.42)
# Continuous procedural moss coverage avoids flat green triangles.
n=stone.node_tree.nodes;lk=stone.node_tree.links
bs=n.get('Principled BSDF');original=bs.inputs['Base Color'].links[0].from_socket
mtex=n.new('ShaderNodeTexNoise');mtex.inputs['Scale'].default_value=11;mtex.inputs['Detail'].default_value=5
coverage=n.new('ShaderNodeValToRGB');coverage.color_ramp.elements[0].position=.49;coverage.color_ramp.elements[1].position=.63
lk.new(mtex.outputs['Fac'],coverage.inputs[0])
mix=n.new('ShaderNodeMixRGB');mix.inputs[2].default_value=(.083,.102,.026,1)
lk.new(coverage.outputs['Color'],mix.inputs[0]);lk.new(original,mix.inputs[1]);lk.new(mix.outputs[0],bs.inputs['Base Color'])
moss=shader('olive moss',(.026,.041,.009),(.20,.26,.048),.96,17,.22)
basin=shader('aged warm stone basin',(.08,.065,.046),(.29,.235,.15),.83,12,.28)
water=shader('shallow amber reflecting water',(.025,.048,.035),(.15,.19,.12),.19,3,.05)
waterline=shader('flowing water surface',(.055,.088,.075),(.23,.30,.24),.13,12,.055)
wbs=waterline.node_tree.nodes.get('Principled BSDF')
trans=wbs.inputs.get('Transmission Weight') or wbs.inputs.get('Transmission')
if trans is not None:trans.default_value=.64
wbs.inputs['IOR'].default_value=1.333

def mat(obj,material):
 obj.data.materials.append(material)
 return obj
def rock(name,loc,scale,seed):
 bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1,location=loc)
 o=bpy.context.object;o.name=name
 for v in o.data.vertices:
  p=v.co.copy()
  d=noise.noise_vector(p*3.7+Vector((seed,seed*.71,seed*.37)))
  fac=1+.19*d.x+.075*noise.noise_vector(p*11+Vector((seed,0,1))).y
  v.co=Vector((p.x*scale[0]*fac,p.y*scale[1]*fac,p.z*scale[2]*fac))
 o.rotation_euler[2]=random.uniform(-.8,.8)
 mat(o,stone);o.data.materials.append(moss)
 for poly in o.data.polygons:
  poly.use_smooth=True

 return o

def elliptical(name,location,radius,depth,scale,material):
 bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=radius,depth=depth,location=location)
 o=bpy.context.object;o.name=name;o.scale=scale
 bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 bevel=o.modifiers.new('soft worn edge','BEVEL');bevel.width=.05;bevel.segments=4
 o.modifiers.new('weighted normals','WEIGHTED_NORMAL')
 return mat(o,material)
elliptical('separate stone plinth',(0,0,.13),1.55,.26,(1,.70,1),basin)
elliptical('basin foundation',(0,0,.32),1.64,.21,(1,.72,1),basin)
elliptical('separate reflecting pool',(0,0,.45),1.48,.055,(1,.68,1),water)
bpy.ops.mesh.primitive_torus_add(major_segments=112,minor_segments=16,location=(0,0,.46),major_radius=1.55,minor_radius=.105)
rim=bpy.context.object;rim.name='rounded stone rim';rim.scale=(1,.70,.82);mat(rim,basin)
for i, (loc, scale) in enumerate([
 ((-.64,.34,.88),(.75,.55,.61)),((-.41,.41,1.48),(.52,.43,.53)),((-.16,.34,1.84),(.39,.34,.34)),
 ((.53,.26,.84),(.66,.50,.53)),((.69,.37,1.14),(.39,.35,.36)),((.20,-.05,.88),(.54,.48,.28)),
 ((-.72,-.39,.59),(.33,.28,.23)),((.81,-.35,.58),(.35,.28,.19)),((-.03,-.50,.55),(.31,.23,.13))
]):rock('limestone layer %02d'%i,loc,scale,2+i*1.77)
# A real 3D ribbon defines a cascade from a high ledge to the pool.
# It is intentionally a modelled waterfall surface, not a fluid simulation.
route=[(-.12,.00,1.78),(-.09,-.07,1.63),(-.02,-.18,1.40),(.04,-.31,1.20),(.12,-.44,.99),(.21,-.53,.77),(.28,-.65,.48)]
def ribbon(name,path,width,material):
 vs=[];faces=[]
 for j,(x,y,z) in enumerate(path):
  w=width*(.72+.22*math.sin(j*.8))
  vs.extend([(x-w,y,z),(x+w,y,z)])
 for j in range(len(path)-1):faces.append((2*j,2*j+1,2*j+3,2*j+2))
 mesh=bpy.data.meshes.new(name);mesh.from_pydata(vs,[],faces);mesh.update();obj=bpy.data.objects.new(name,mesh);scene.collection.objects.link(obj)
 for poly in mesh.polygons:poly.use_smooth=True
 sub=obj.modifiers.new('curved water surface','SUBSURF');sub.levels=2;sub.render_levels=2
 mat(obj,material)
 return obj
ribbon('physically registered water ribbon',route,.065,waterline)
# Slender modelled moss clumps, with no new texture downloads.
for i in range(38):
 a=random.uniform(0,math.tau);rad=random.uniform(.03,.29)
 x=-.42+math.cos(a)*rad;y=.36+math.sin(a)*rad;z=1.87+random.uniform(-.06,.08)
 rock('moss tuft %02d'%i,(x,y,z),(.035+random.random()*.025,.034,.027),40+i)
 # The clump uses the same moss material.
 o=bpy.context.object
 for poly in o.data.polygons:poly.material_index=1
def area(name,loc,energy,color,size,target):
 bpy.ops.object.light_add(type='AREA',location=loc)
 o=bpy.context.object;o.name=name;o.data.energy=energy;o.data.color=color;o.data.shape='DISK';o.data.size=size
 o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
area('warm window key',(3,-3,5),350,(1,.73,.41),4,(0,0,1))
area('muted fill',(-3,-1,3),70,(.66,.73,.66),3,(0,0,1))
area('gold rim',(2,3,4),220,(1,.76,.43),3,(0,0,1))
bpy.ops.object.camera_add(location=(3.2,-7.0,3.5))
cam=bpy.context.object;cam.rotation_euler=(Vector((0,0,1.0))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.type='ORTHO';cam.data.ortho_scale=4.1;scene.camera=cam
scene.world.color=(.17,.17,.17)
# Ubuntu's packaged Blender is built without OpenImageDenoiser.
# Use more real path-traced samples, not a dependency that is unavailable.
scene.render.engine='CYCLES';scene.cycles.samples=128;scene.cycles.use_denoising=False
scene.cycles.use_adaptive_sampling=True
scene.cycles.adaptive_threshold=.025
scene.render.resolution_x=640;scene.render.resolution_y=560;scene.render.resolution_percentage=100
scene.render.film_transparent=True;scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGBA'
scene.render.filepath=str(out/'r20-independent-rockery.png')
bpy.ops.wm.save_as_mainfile(filepath=str(Path.cwd()/'qa-r6-r20-rockery.blend'))
bpy.ops.render.render(write_still=True)
coords=[]
for p in route:
 v=world_to_camera_view(scene,cam,Vector(p));coords.append([round(v.x*640,2),round((1-v.y)*560,2)])
(out/'r20-independent-rockery-path.json').write_text(json.dumps({'width':640,'height':560,'points':coords,'kind':'projected modelled cascade, not fluid simulation'},indent=2)+'\n')
print('Rendered independent rockery; projected cascade:',coords,flush=True)
