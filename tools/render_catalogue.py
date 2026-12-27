"""Blender 5.x. Build an editable tabletop scene from local KiCad exports."""
import math
import sys
from pathlib import Path

import bpy
from mathutils import Matrix, Vector

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT/"build/gallery"
OUT = ROOT/"presentation"
DRAFT = "--preview" in sys.argv
sys.path.insert(0,str(ROOT/"tools"))
from catalogue_layout import LAYOUT


def material(name, rgb, rough=.59):
    m = bpy.data.materials.new(name)
    if not m.node_tree:
        m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*rgb, 1)
    bsdf.inputs["Roughness"].default_value = rough
    m.diffuse_color = (*rgb, 1)
    return m


def put(obj, name, mat, parent):
    obj.name = name
    obj.parent = parent
    obj.data.materials.append(mat)
    return obj


def box(name, pos, size, mat, parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=pos)
    obj = put(bpy.context.object, name, mat, parent)
    obj.dimensions = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return obj


def drawing(sheet, path):
    img = bpy.data.images.load(str(path))
    mat = material("Printed outline", (.92,.92,.92))
    nodes = mat.node_tree.nodes
    tex = nodes.new("ShaderNodeTexImage")
    tex.image = img
    tex.location = (-330, 260)
    # Retain fine dimension lines when the sheet is seen obliquely.
    contrast = nodes.new("ShaderNodeMath")
    contrast.operation = "POWER"
    contrast.inputs[1].default_value = 3.5
    mat.node_tree.links.new(tex.outputs[0], contrast.inputs[0])
    mat.node_tree.links.new(contrast.outputs[0], nodes.get("Principled BSDF").inputs['Base Color'])
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, .33))
    obj = put(bpy.context.object, "Dimensioned view", mat, sheet)
    obj.scale = (img.size[0],img.size[1],1)
    obj.scale *= 106/img.size[0]


def board(sheet, source, angle):
    bpy.ops.object.select_all(action="DESELECT")
    bpy.ops.import_scene.gltf(filepath=str(source))
    objects = list(bpy.context.selected_objects)
    meshes = [o for o in objects if o.type=="MESH"]
    points = [obj.matrix_world @ Vector(v) for obj in meshes for v in obj.bound_box]
    lo, hi = Vector(map(min,zip(*points))), Vector(map(max,zip(*points)))
    centre = (lo+hi)/2
    centre.z = lo.z
    print(source.stem, "size mm", (hi-lo)*1000)
    place = (Matrix.Translation((-32,0,.355)) @ Matrix.Rotation(math.radians(angle),4,"Z")
             @ Matrix.Scale(1000,4) @ Matrix.Translation(-centre))
    for obj in objects:
        if obj.parent is None:
            obj.parent = sheet
            obj.matrix_basis = place @ obj.matrix_basis
            obj.name = source.stem
    for mat in {m for obj in meshes for m in obj.data.materials if m and m.node_tree}:
        inp = mat.node_tree.nodes.get("Principled BSDF").inputs
        rgb = inp["Base Color"].default_value[:3]
        inp["Alpha"].default_value = 1
        inp["Roughness"].default_value = .4
        if min(rgb) > .44 and max(rgb) < .8 or rgb[0]>.66 and rgb[2]<.25:
            inp["Metallic"].default_value = .65
            inp["Roughness"].default_value = .28
    for obj in meshes:
        # A narrow edge catch on the simplified component envelopes.
        if len(obj.data.polygons)==12:
            bevel = obj.modifiers.new("Moulded edge","BEVEL")
            bevel.width = .0006
            bevel.segments = 4


def light(name, pos, size, watts, color):
    bpy.ops.object.light_add(type="AREA",location=pos)
    obj = bpy.context.object
    obj.name = name
    obj.rotation_euler = (-obj.location).to_track_quat("-Z","Y").to_euler()
    obj.data.shape = "DISK"
    obj.data.size, obj.data.energy, obj.data.color = size, watts, color


bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system = "METRIC"
paper = material("Drawing paper", (1,1,1))
mat = material("Cutting mat", (.005,.108,.102), .82)
grid = material("Ten millimetre grid", (.018,.175,.168))
box("Bench",(0,0,-1),(520,520,2),mat)
for i in range(-18,19):
    box("Grid X",(i*10,0,.002),(.12,380,.003),grid)
    box("Grid Y",(0,i*10,.002),(380,.12,.003),grid)
for pattern,x,y,rot,angle,title in LAYOUT:
    folder, = (ROOT/"parts").glob(pattern)
    bpy.ops.object.empty_add(type="PLAIN_AXES",location=(x,y,0))
    sheet = bpy.context.object
    sheet.name = title
    sheet.rotation_euler.z = math.radians(rot)
    box("Paper",(0,0,.17),(106,75,.3),paper,sheet)
    drawing(sheet,folder/"oomp_normalized/presentation/images/dimensions_a4.png")
    board(sheet,CACHE/(folder.name+".glb"),angle)

scene.unit_settings.scale_length = .001
scene.world=bpy.data.worlds.new("Studio")
scene.world.color=(.32,.34,.38)
light("Window",(-140,-115,255),155,1040000,(1,.94,.87))
light("Fill",(150,20,195),170,450000,(.79,.89,1))
light("Edge",(-10,185,105),110,390000,(1,1,1))
bpy.ops.object.camera_add(location=(0,-215,380))
cam=bpy.context.object
cam.rotation_euler=(-cam.location).to_track_quat("-Z","Y").to_euler()
cam.data.type="ORTHO"
cam.data.ortho_scale=263
cam.data.clip_end=2000
scene.camera=cam
scene.render.engine="CYCLES"
scene.view_settings.look="AgX - Medium High Contrast"
scene.cycles.samples=4 if DRAFT else 28
scene.cycles.use_denoising=True
scene.render.resolution_x,scene.render.resolution_y=2400,1500
scene.render.resolution_percentage=42 if DRAFT else 100
scene.render.image_settings.file_format="PNG"
scene.render.image_settings.color_mode="RGB"
OUT.mkdir(exist_ok=True)
scene.render.filepath=str(CACHE/"preview.png" if DRAFT else OUT/"catalogue.png")
if not DRAFT:
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.file.pack_all()
    scene.render.filepath="//catalogue.png"
    for area in bpy.context.screen.areas:
        if area.type=="VIEW_3D":
            area.spaces.active.region_3d.view_perspective="CAMERA"
            area.spaces.active.overlay.show_overlays=False
            area.spaces.active.shading.color_type="MATERIAL"
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/"catalogue.blend"),compress=True)
bpy.ops.render.render(write_still=True)
