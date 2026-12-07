"""Dựng 2 nhân vật stickman của tập vi-50-trieu từ script dàn nhân vật chung (Kiểu B).
Chạy: python3 dung_nhan_vat.py [thu_muc_anh]   (cần module bpy hoặc blender --background --python)
"""
import os, sys, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "../../../../.."))
SRC = os.path.join(REPO, "episodes/hem-co-chuyen/ho-so-02-nguoi-lam-thay/assets/nhan-vat-3d/dung_stickman_cast.py")
spec = importlib.util.spec_from_file_location("cast", SRC); cast = importlib.util.module_from_spec(spec); spec.loader.exec_module(cast)
import bpy
from mathutils import Vector

TAP = {
    "nguoi_nhat_vi": {  # áo xanh, tóc gọn
        "name": "Người nhặt ví", "role": "main", "handedness": "right", "expression": "neutral_calm",
        "hair_module": "Hair_Neat_Short", "hair_color": "#1c1b1f",
        "outfit_module": "Outfit_Student_Blue", "shirt_color": "#2f6fb0", "pants_color": "#3a3f47",
        "shoe_color": "#2a2a2e", "accessory": "slippers", "body_color": "#ecc4a8", "eerie_water_leak": False,
    },
    "ba_cu": {  # tóc bạc búi, áo bà ba nâu
        "name": "Bà cụ 72 tuổi", "role": "support", "handedness": "right", "expression": "neutral_calm",
        "hair_module": "Hair_Bun_Neat", "hair_color": "#c9c6c0",
        "outfit_module": "Outfit_Neighbor_Casual", "shirt_color": "#8a6a4a", "pants_color": "#2b2a2c",
        "shoe_color": "#3c3834", "accessory": "slippers", "body_color": "#dcb399", "eerie_water_leak": False,
    },
}
_old = cast.get_all_character_profiles
cast.get_all_character_profiles = lambda: {**_old(), **TAP}

def main(out):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.world = bpy.data.worlds.new("W"); sc.world.use_nodes = True  # cần cho nền studio
    cast.build_character("nguoi_nhat_vi", offset_x=-0.5)
    cast.build_character("ba_cu", offset_x=0.5)
    cast.create_studio_backdrop(sc); cast.setup_studio_lighting(sc)
    sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = 32; sc.cycles.use_denoising = False
    sc.render.resolution_x, sc.render.resolution_y = 1280, 960
    os.makedirs(out, exist_ok=True)
    for nm, loc in {"truoc": (0, -5, 1.0), "goc34": (3.6, -3.6, 1.2)}.items():
        cd = bpy.data.cameras.new(nm); cd.type = "ORTHO"; cd.ortho_scale = 2.6
        co = bpy.data.objects.new(nm, cd); co.location = loc
        co.rotation_euler = (Vector((0, 0, 0.85)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        sc.collection.objects.link(co); sc.camera = co
        sc.render.filepath = os.path.join(out, f"{nm}.png"); bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "nhan-vat-vi-50-trieu.blend"))

if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.endswith(".py") and x != "--"]
    main(os.path.abspath(a[-1]) if a else os.path.join(HERE, "renders"))
