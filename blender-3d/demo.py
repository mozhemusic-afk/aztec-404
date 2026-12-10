"""Blender headless demo: zıplayan küp animasyonu.
Çalıştır: blender -b -P blender-3d/demo.py -- renders/blender-test.mp4
"""
import sys, bpy, math

out = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "//blender-test.mp4"

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.frame_start, scene.frame_end = 1, 48
scene.render.fps = 24
scene.render.resolution_x, scene.render.resolution_y = 640, 360
scene.render.engine = "CYCLES"  # EEVEE GPU ister; sunucuda Cycles CPU
scene.cycles.samples = 8
scene.cycles.device = "CPU"
scene.cycles.use_denoising = False  # Ubuntu paketi OpenImageDenoise olmadan derlenmiş

bpy.ops.mesh.primitive_plane_add(size=20)
bpy.ops.mesh.primitive_cube_add(location=(0, 0, 1))
cube = bpy.context.active_object
mat = bpy.data.materials.new("Orange"); mat.use_nodes = True
mat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (1, 0.4, 0.05, 1)
cube.data.materials.append(mat)
for f in range(1, 49, 4):
    cube.location.z = 1 + 2 * abs(math.sin(f / 48 * 2 * math.pi))
    cube.rotation_euler.z = f / 48 * 2 * math.pi
    cube.keyframe_insert("location", frame=f)
    cube.keyframe_insert("rotation_euler", frame=f)

bpy.ops.object.light_add(type="SUN", location=(5, -5, 10))
bpy.ops.object.camera_add(location=(8, -8, 5), rotation=(math.radians(65), 0, math.radians(45)))
scene.camera = bpy.context.active_object

scene.render.image_settings.file_format = "FFMPEG"
scene.render.ffmpeg.format = "MPEG4"
scene.render.ffmpeg.codec = "H264"
scene.render.filepath = out
bpy.ops.render.render(animation=True)
