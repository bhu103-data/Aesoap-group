# Original miniature stone-and-moss water garden. Isolated rendering candidate.
# No external models, photographic cutouts or paid generation.
import bpy, math, random, os
from mathutils import Vector, noise
from pathlib import Path
random.seed(29)
out=Path(os.environ.get("ROCKERY_OUTPUT","rockery-evidence")).resolve()
out.mkdir(parents=True,exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
def material(name,color,roughness=.5):
    m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*color,1);p.inputs['Roughness'].default_value=roughness
    return m
def textured(name,colors,scale,roughness,bump_strength,bump_distance):
    m=material(name,colors[0],roughness);n=m.node_tree.nodes;l=m.node_tree.links;p=n.get('Principled BSDF')
    coord=n.new('ShaderNodeTexCoord');tex=n.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=scale;tex.inputs['Detail'].default_value=5;tex.inputs['Roughness'].default_value=.76
    l.new(coord.outputs['Object'],tex.inputs['Vector'])
    ramp=n.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].position=.23;ramp.color_ramp.elements[0].color=(*colors[0],1);ramp.color_ramp.elements[1].position=.78;ramp.color_ramp.elements[1].color=(*colors[1],1)
    l.new(tex.outputs['Fac'],ramp.inputs['Fac']);l.new(ramp.outputs['Color'],p.inputs['Base Color'])
    fine=n.new('ShaderNodeTexNoise');fine.inputs['Scale'].default_value=95;fine.inputs['Detail'].default_value=3;l.new(coord.outputs['Object'],fine.inputs['Vector'])
    bump=n.new('ShaderNodeBump');bump.inputs['Strength'].default_value=bump_strength;bump.inputs['Distance'].default_value=bump_distance;l.new(fine.outputs['Fac'],bump.inputs['Height']);l.new(bump.outputs['Normal'],p.inputs['Normal'])
    return m
stone=textured('Weathered natural slate and sandstone',[(.085,.068,.044),(.38,.28,.17)],5.8,.84,.65,.035)
moss=textured('Living moss with organic tonal variation',[(.018,.038,.008),(.14,.20,.027)],35,.94,.8,.018)
soil=textured('Damp earth',[(.024,.018,.01),(.10,.075,.032)],24,.95,.6,.02)
water=material('Dark transparent water',(.12,.19,.125),.09)
p=water.node_tree.nodes.get('Principled BSDF')
for k in ('Transmission Weight','Transmission'):
    if k in p.inputs:p.inputs[k].default_value=.86
p.inputs['IOR'].default_value=1.333
def rock(name,loc,dim,seed,mat=stone,detail=5,irregular=.18):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=detail,radius=1,location=loc)
    o=bpy.context.object;o.name=name
    for v in o.data.vertices:
        c=v.co.normalized()
        q=noise.fractal(c*3.2+Vector((seed,.37*seed,.83*seed)),1.05,2.1,4)
        z=math.copysign(abs(c.z)**.67,c.z)
        factor=1+irregular*q
        v.co=Vector((c.x*dim[0]*factor,c.y*dim[1]*factor,z*dim[2]*factor))
    o.data.materials.append(mat)
    for poly in o.data.polygons:poly.use_smooth=True
    return o
# Low horizontal base, irregular overlapping masses. Unit is a miniature
# tabletop water garden, not a mountain cutout. Clear central pool.
base=rock('Stable earth and stone base',(0,0,.08),(1.68,.88,.13),1,soil,5,.12)
rocks=[]
spec=[
 (-1.05,.27,.30,.57,.44,.33),
 (-.70,.46,.50,.57,.35,.49),
 (-.26,.47,.69,.57,.40,.65),
 (.25,.52,.39,.55,.43,.39),
 (.82,.31,.32,.55,.44,.31),
 (-1.18,-.28,.21,.45,.37,.22),
 (1.16,-.20,.20,.39,.36,.24),
 (-.71,-.48,.14,.35,.25,.17),
 (.87,-.43,.15,.37,.24,.17)]
for i,(x,y,z,sx,sy,sz) in enumerate(spec):
    o=rock(f'Weathered stone {i+1}',(x,y,z),(sx,sy,sz),12+i)
    o.rotation_euler.z=random.uniform(-.32,.32);rocks.append(o)
bpy.context.view_layer.update()
# Moss grows on the upper surfaces, not through the pool. Scatter small
# irregular volumes on evaluated upper-facing stone triangles.
for i,o in enumerate(rocks):
    count=0
    for poly in o.data.polygons:
        if count>=95:break
        if poly.normal.z<.47 or random.random()>.035:continue
        center=o.matrix_world@poly.center
        if center.z<.26 or (-.5<center.x<.4 and center.y<.12):continue
        s=random.uniform(.035,.085)
        tuft=rock('Moss cluster',center+Vector((0,0,.014)),(s,s*random.uniform(.6,1.4),s*.33),random.random()*50,moss,2,.31)
        count+=1
# Pool is recessed between rocks and bounded by the low stone rim.
bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=24,location=(.12,-.33,.148))
pool=bpy.context.object;pool.name='Recessed clear pool';pool.scale=(.78,.41,.018);pool.data.materials.append(water)
for poly in pool.data.polygons:poly.use_smooth=True
# Directional connected water channel, from high rear rock toward pool.
# Static geometry preview, not a fluid simulation or verified animation.
def curve(name,points,radius,mat):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.resolution_u=12;c.bevel_depth=radius;c.bevel_resolution=4
    s=c.splines.new('BEZIER');s.bezier_points.add(len(points)-1)
    for b,p in zip(s.bezier_points,points):b.co=p;b.handle_left_type='AUTO';b.handle_right_type='AUTO'
    o=bpy.data.objects.new(name,c);bpy.context.collection.objects.link(o);o.data.materials.append(mat);return o
curve('Narrow water channel preview',[(-.23,.20,1.16),(-.21,.12,1.02),(-.12,.07,.83),(-.07,-.02,.62),(.08,-.11,.41),(.14,-.27,.18)],.023,water)
# Neutral warm stone surface for contact-shadow and scale review.
ground=material('Warm stone review surface',(.25,.19,.12),.8)
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.055));bpy.context.object.name='Ground for contact shadow';bpy.context.object.data.materials.append(ground)
def aim(obj,at):obj.rotation_euler=(Vector(at)-obj.location).to_track_quat('-Z','Y').to_euler()
def light(name,loc,power,color,size,at=(0,0,.3)):
    d=bpy.data.lights.new(name,'AREA');d.energy=power;d.color=color;d.shape='DISK';d.size=size
    o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);o.location=loc;aim(o,at)
light('Window sunlight',(3.5,-2.5,5),460,(1,.79,.53),2.0)
light('Soft room bounce',(-3,-1,3),85,(.8,.88,1),4)
light('Warm rim',(1.5,3.5,3),140,(1,.67,.34),2.2)
scene=bpy.context.scene;scene.world.color=(.16,.16,.16)
scene.render.engine='CYCLES';scene.cycles.samples=96;scene.cycles.use_denoising=False # CPU runner Blender lacks OpenImageDenoiser
scene.render.resolution_x=1200;scene.render.resolution_y=800;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'
scene.view_settings.view_transform='AgX' if 'AgX' in [i.name for i in scene.view_settings.bl_rna.properties['view_transform'].enum_items] else 'Filmic'
bpy.ops.object.camera_add(location=(3.25,-6,3.0));cam=bpy.context.object;cam.data.type='ORTHO';cam.data.ortho_scale=4.3;aim(cam,(0,0,.48));scene.camera=cam
scene.render.filepath=str(out/'rockery-front.png')
bpy.ops.render.render(write_still=True)
cam.location=(-3.7,-6,3.4);aim(cam,(0,0,.45));scene.render.filepath=str(out/'rockery-angle.png');bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=str(out/'rockery-original.blend'))
print('Original static 3D rockery candidate rendered; water motion and scene compositing not yet approved.')
