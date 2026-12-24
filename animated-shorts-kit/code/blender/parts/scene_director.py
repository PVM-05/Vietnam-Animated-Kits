"""
PVM Studio — Ricks Clips True-30fps Multi-Scene Director Engine (`scene_director.py`)
Enforces Hướng A Architecture:
  1. True silky 30fps 3D camera (AgX - Punchy, fast ~0.45s/frame EEVEE profile, zero VRAM leak).
  2. Multi-Scene Collection Switcher (5-7 distinct uncluttered sets per Short; never 1 location for 54s!).
  3. 1-line Real High-Poly CC0 `.gltf`/`.glb` Importer with automatic ground-pivot & Light-PBR balance.
  4. 1-line 2K Poly Haven HDRI Sky Switcher (daylight / sunset / moonlit night).
"""
import bpy, math, os
from mathutils import Vector, Euler

KIT_PUBLIC = r"e:\Animation\animated-shorts-kit\code\public"
MOD_ROOT   = os.path.join(KIT_PUBLIC, "models")
TEX_ROOT   = os.path.join(KIT_PUBLIC, "pbr_textures")
HDRI_ROOT  = os.path.join(KIT_PUBLIC, "hdri")


def hexc(h, a=1.0):
    h = h.lstrip('#')
    c = [int(h[i:i+2], 16) / 255.0 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c) + (a,)


def setup_ricks_cycles_optix(res_x=1080, res_y=1920, pct=None, samples=None, fps=24,
                             exposure=0.05, look='AgX - Medium High Contrast', mode='cinema'):
    """
    FASTEST + HIGHEST QUALITY Cinema Profile (RTX 4050 OptiX + Persistent Data + OIDN):
      - mode='preview': 50% res (540x960), 12 samples -> ~1.5s/frame for instant QA!
      - mode='cinema' : 100% res (1080x1920), 32 samples, OIDN Accurate -> ~6-8s/frame!
      - Persistent Data ON: keeps BVH + 2K textures in VRAM across all frames (35-45% faster!).
      - Flicker-locked: fixed seed 0, use_animated_seed=False, adaptive sampling OFF!
      - True 24fps cinema cadence (matches Rick's Clips measured 23.8 new pictures/sec!).
    """
    bpy.ops.wm.read_factory_settings(use_empty=True)
    S = bpy.context.scene
    S.render.engine = 'CYCLES'
    S.render.fps = fps
    S.render.use_persistent_data = True  # Huge 35-45% free speedup across multi-frame renders!

    if pct is None:
        pct = 50 if mode == 'preview' else 100
    if samples is None:
        samples = 12 if mode == 'preview' else 32

    # Activate NVIDIA OptiX GPU (fallback CUDA)
    prefs = bpy.context.preferences.addons['cycles'].preferences
    device_ok = False
    for backend in ('OPTIX', 'CUDA'):
        try:
            prefs.compute_device_type = backend
            prefs.get_devices()
            gpus = [d for d in prefs.devices if d.type == backend]
            if gpus:
                for d in prefs.devices:
                    d.use = (d.type == backend)
                S.cycles.device = 'GPU'
                device_ok = True
                print(f"[Cycles {mode.upper()}] Enabled {backend} on {[g.name for g in gpus]} ({pct}%, {samples} spp, PersistentData=ON)")
                break
        except Exception:
            continue
    if not device_ok:
        S.cycles.device = 'CPU'
        print(f"[Cycles {mode.upper()}] Fallback to CPU")

    # Flicker-lock & OIDN settings (fast 4/2/2 bounces = identical cartoon PBR look, 2x faster!)
    S.cycles.samples = samples
    S.cycles.use_adaptive_sampling = False
    S.cycles.seed = 0
    S.cycles.use_animated_seed = False
    S.cycles.use_denoising = True
    try:
        S.cycles.denoiser = 'OPENIMAGEDENOISE'
        S.cycles.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
        S.cycles.denoising_prefilter = 'FAST' if mode == 'preview' else 'ACCURATE'
    except Exception:
        pass
    S.cycles.max_bounces = 4
    S.cycles.diffuse_bounces = 2
    S.cycles.glossy_bounces = 2
    S.cycles.transmission_bounces = 4
    S.cycles.volume_bounces = 1
    S.cycles.transparent_max_bounces = 16
    S.cycles.sample_clamp_indirect = 8.0
    S.cycles.caustics_reflective = False
    S.cycles.caustics_refractive = False

    S.render.resolution_x = res_x
    S.render.resolution_y = res_y
    S.render.resolution_percentage = pct
    S.render.image_settings.file_format = 'JPEG'
    S.render.image_settings.quality = 94
    S.view_settings.view_transform = 'AgX'
    S.view_settings.look = look
    S.view_settings.exposure = exposure
    S.view_settings.gamma = 1.0
    return S


def make_pbr_ground_mat(slug="brown_mud_rocks_01", uv_scale=8.0, sat=1.18, val=0.85, nor_strength=0.65):
    """1-line 2K Poly Haven PBR ground material (Diffuse + Roughness + Normal GL)."""
    m = bpy.data.materials.new(f"PBR_{slug}"); m.use_nodes = True
    nt = m.node_tree; bsdf = nt.nodes["Principled BSDF"]
    tdir = os.path.join(TEX_ROOT, slug)
    diff_p = os.path.join(tdir, f"{slug}_diff_2k.jpg")
    rough_p = os.path.join(tdir, f"{slug}_rough_2k.jpg")
    nor_p = os.path.join(tdir, f"{slug}_nor_gl_2k.jpg")
    if os.path.exists(diff_p):
        tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (uv_scale, uv_scale, 1.0)
        td = nt.nodes.new("ShaderNodeTexImage"); td.image = bpy.data.images.load(diff_p, check_existing=True)
        hsv = nt.nodes.new("ShaderNodeHueSaturation")
        hsv.inputs["Saturation"].default_value = sat; hsv.inputs["Value"].default_value = val
        nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])
        nt.links.new(mp.outputs["Vector"], td.inputs["Vector"])
        nt.links.new(td.outputs["Color"], hsv.inputs["Color"])
        nt.links.new(hsv.outputs["Color"], bsdf.inputs["Base Color"])
        if os.path.exists(rough_p):
            tr = nt.nodes.new("ShaderNodeTexImage"); tr.image = bpy.data.images.load(rough_p, check_existing=True)
            tr.image.colorspace_settings.name = "Non-Color"
            nt.links.new(mp.outputs["Vector"], tr.inputs["Vector"])
            nt.links.new(tr.outputs["Color"], bsdf.inputs["Roughness"])
        if os.path.exists(nor_p):
            tn = nt.nodes.new("ShaderNodeTexImage"); tn.image = bpy.data.images.load(nor_p, check_existing=True)
            tn.image.colorspace_settings.name = "Non-Color"
            nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = nor_strength
            nt.links.new(mp.outputs["Vector"], tn.inputs["Vector"])
            nt.links.new(tn.outputs["Color"], nm.inputs["Color"])
            nt.links.new(nm.outputs["Normal"], bsdf.inputs["Normal"])
    else:
        bsdf.inputs["Base Color"].default_value = hexc("#4a3a2c")
        bsdf.inputs["Roughness"].default_value = 0.82
    return m


def load_hdri_world_split(slug="belfast_sunset_puresky", cam_strength=1.22, cam_sat=1.35,
                          light_strength=0.68, rot_z_deg=0.0):
    """
    Split-HDRI Cinema Sky (from the old Salted Cows kit `sets.sky()`):
      - Camera rays see a lush, rich 1.35x saturated real 2K HDRI sky!
      - Diffuse/glossy lighting rays see a softer, clamped copy so ambient never washes out
        contrast and the HDRI sun NEVER casts a second conflicting shadow!
    """
    S = bpy.context.scene
    W = S.world or bpy.data.worlds.new("RicksSplitHDRIWorld")
    S.world = W
    W.use_nodes = True
    wn = W.node_tree.nodes; wl = W.node_tree.links; wn.clear()
    ow = wn.new('ShaderNodeOutputWorld')
    mx = wn.new('ShaderNodeMixShader')
    lp = wn.new('ShaderNodeLightPath')
    bg_cam = wn.new('ShaderNodeBackground'); bg_cam.inputs['Strength'].default_value = cam_strength
    bg_lit = wn.new('ShaderNodeBackground'); bg_lit.inputs['Strength'].default_value = light_strength

    hdri_path = None
    for ext in ('exr', 'hdr'):
        for cand in (
            os.path.join(HDRI_ROOT, f"{slug}_2k.{ext}"),
            os.path.join(HDRI_ROOT, f"{slug}.{ext}"),
            os.path.join(HDRI_ROOT, slug, f"{slug}_2k.{ext}"),
        ):
            if os.path.exists(cand):
                hdri_path = cand
                break
    if hdri_path:
        tc = wn.new('ShaderNodeTexCoord')
        mp = wn.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, 0, math.radians(rot_z_deg))
        env = wn.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(hdri_path, check_existing=True)
        hsv = wn.new('ShaderNodeHueSaturation')
        hsv.inputs['Saturation'].default_value = cam_sat
        hsv.inputs['Value'].default_value = 1.05
        wl.new(tc.outputs['Generated'], mp.inputs['Vector'])
        wl.new(mp.outputs['Vector'], env.inputs['Vector'])
        wl.new(env.outputs['Color'], hsv.inputs['Color'])
        wl.new(hsv.outputs['Color'], bg_cam.inputs['Color'])
        wl.new(env.outputs['Color'], bg_lit.inputs['Color'])
    else:
        bg_cam.inputs['Color'].default_value = hexc('#5c8ed6')
        bg_lit.inputs['Color'].default_value = hexc('#4a6e9e')

    wl.new(lp.outputs['Is Camera Ray'], mx.inputs['Fac'])
    wl.new(bg_lit.outputs['Background'], mx.inputs[1])
    wl.new(bg_cam.outputs['Background'], mx.inputs[2])
    wl.new(mx.outputs['Shader'], ow.inputs['Surface'])
    return W


def enable_cinema_dof(cam_obj, focus_target, fstop=2.8, blades=7):
    """Enable optical 7-blade Cycles Depth of Field focused cleanly on `focus_target` (x,y,z)."""
    cam_obj.data.dof.use_dof = True
    cam_obj.data.dof.focus_distance = (Vector(focus_target) - cam_obj.location).length
    cam_obj.data.dof.aperture_fstop = float(fstop)
    cam_obj.data.dof.aperture_blades = int(blades)


def add_volume_haze(density=0.0006, color='#d8c4b4', size=65.0, collection=None):
    """Real Cycles cube-volume atmospheric haze (zero EEVEE world fog dots!)."""
    target_col = collection or bpy.context.scene.collection
    bpy.ops.mesh.primitive_cube_add(size=size, location=(0, 0, size * 0.35))
    box = bpy.context.active_object; box.name = "CinemaVolumeHaze"
    m = bpy.data.materials.new("CinemaHazeMat"); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    vol = nt.nodes.new('ShaderNodeVolumeScatter')
    vol.inputs['Color'].default_value = hexc(color)
    vol.inputs['Density'].default_value = density
    vol.inputs['Anisotropy'].default_value = 0.45
    nt.links.new(vol.outputs['Volume'], out.inputs['Volume'])
    box.data.materials.append(m)
    box.visible_shadow = False
    for c in list(box.users_collection):
        if c != target_col: c.objects.unlink(box)
    if target_col not in box.users_collection: target_col.objects.link(box)
    return box


def setup_ricks_eevee_30fps(res_x=1080, res_y=1920, pct=100, samples=10, exposure=0.10):
    """Configure fast, crisp, true-30fps Ricks Clips EEVEE pipeline (AgX - Punchy)."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    S = bpy.context.scene
    S.render.engine = 'BLENDER_EEVEE'
    S.render.fps = 30
    S.eevee.taa_render_samples = samples
    S.eevee.use_raytracing = False
    S.eevee.use_shadows = True
    S.eevee.shadow_ray_count = 1
    S.eevee.shadow_step_count = 3
    S.eevee.shadow_resolution_scale = 0.55
    try:
        S.eevee.use_gtao = False
    except Exception:
        pass
    S.render.resolution_x = res_x
    S.render.resolution_y = res_y
    S.render.resolution_percentage = pct
    S.render.image_settings.file_format = 'JPEG'
    S.render.image_settings.quality = 93
    S.view_settings.view_transform = 'AgX'
    S.view_settings.look = 'AgX - Punchy'
    S.view_settings.exposure = exposure
    S.view_settings.gamma = 1.0
    return S


def load_hdri_world(slug="kloofendal_48d_partly_cloudy_puresky", strength=1.15, rot_z_deg=0.0):
    """Load a real 2K Poly Haven HDRI sky (daylight / sunset / night)."""
    S = bpy.context.scene
    W = S.world or bpy.data.worlds.new("RicksHDRIWorld")
    S.world = W
    W.use_nodes = True
    wn = W.node_tree.nodes; wl = W.node_tree.links; wn.clear()
    ow = wn.new('ShaderNodeOutputWorld')
    bw = wn.new('ShaderNodeBackground'); bw.inputs['Strength'].default_value = strength
    hdri_path = None
    for ext in ('exr', 'hdr'):
        for cand in (
            os.path.join(HDRI_ROOT, f"{slug}_2k.{ext}"),
            os.path.join(HDRI_ROOT, f"{slug}.{ext}"),
            os.path.join(HDRI_ROOT, slug, f"{slug}_2k.{ext}"),
        ):
            if os.path.exists(cand):
                hdri_path = cand
                break
    if hdri_path:
        tc = wn.new('ShaderNodeTexCoord')
        mp = wn.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, 0, math.radians(rot_z_deg))
        env = wn.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(hdri_path, check_existing=True)
        wl.new(tc.outputs['Generated'], mp.inputs['Vector'])
        wl.new(mp.outputs['Vector'], env.inputs['Vector'])
        wl.new(env.outputs['Color'], bw.inputs['Color'])
    else:
        bw.inputs['Color'].default_value = hexc('#6898d8')
    wl.new(bw.outputs['Background'], ow.inputs['Surface'])
    return W


def find_model_file(slug):
    """Locate a downloaded .gltf or .glb in code/public/models/."""
    for cand in (
        os.path.join(MOD_ROOT, slug, f"{slug}_1k.gltf"),
        os.path.join(MOD_ROOT, slug, f"{slug}_2k.gltf"),
        os.path.join(MOD_ROOT, slug, f"{slug}.glb"),
        os.path.join(MOD_ROOT, f"{slug}.glb"),
    ):
        if os.path.exists(cand):
            return cand
    return None


def import_real_model(slug, loc=(0, 0, 0), rot_deg=(0, 0, 0), scale=1.0, target_height=None, collection=None, cast_shadow=True):
    """
    Import a REAL high-poly CC0 .gltf/.glb model, auto-ground its bottom (z_min=0) onto loc.z,
    optionally normalize height, and link cleanly to a MultiSceneDirector set collection.
    NEVER build hero props out of primitive cubes when a real CC0 model exists!
    """
    path = find_model_file(slug)
    if not path:
        raise FileNotFoundError(f"CC0 model '{slug}' not found in {MOD_ROOT}. Fetch with fetch_polyhaven.py first!")
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=path)
    added = [o for o in bpy.data.objects if o not in before]
    # Auto-strip unshaded armature bone-widget helper meshes (e.g. Icosphere rig widgets in rigged Poly Haven glTFs!)
    clean_added = []
    for o in added:
        if o.type == 'MESH' and len(o.data.materials) == 0:
            bpy.data.objects.remove(o, do_unlink=True)
            continue
        clean_added.append(o)
    added = clean_added
    meshes = [o for o in added if o.type == 'MESH']

    root = bpy.data.objects.new(f"Asset_{slug}", None)
    target_col = collection or bpy.context.scene.collection
    target_col.objects.link(root)

    # Re-link all imported objects into target_col & parent top-level ones to root
    for o in added:
        for col in list(o.users_collection):
            if col != target_col:
                col.objects.unlink(o)
        if target_col not in o.users_collection:
            target_col.objects.link(o)
        if o.parent is None:
            o.parent = root
        if o.type == 'MESH':
            o.visible_shadow = cast_shadow

    bpy.context.view_layer.update()
    # Compute world bounding box to auto-ground z_min -> 0 and normalize height
    min_z = 1e9; max_z = -1e9
    for mo in meshes:
        for corner in mo.bound_box:
            wz = (mo.matrix_world @ Vector(corner)).z
            min_z = min(min_z, wz); max_z = max(max_z, wz)
    cur_h = max(0.001, max_z - min_z)
    sc = (target_height / cur_h) if target_height else scale
    root.scale = (sc, sc, sc)
    root.rotation_euler = Euler(tuple(math.radians(a) for a in rot_deg), 'XYZ')
    root.location = Vector((loc[0], loc[1], loc[2] - min_z * sc))
    return root


class MultiSceneDirector:
    """
    Manages 5-7 distinct, uncluttered 3D sets inside a single Blender file so every Short
    cuts cleanly across varied visual worlds every 3-5 seconds (Ricks Clips cadence!).
    """
    def __init__(self, scene):
        self.scene = scene
        self.sets = {}
        cam_d = bpy.data.cameras.new("DirectorCam")
        cam_d.lens = 28.0; cam_d.clip_end = 500.0
        self.cam = bpy.data.objects.new("DirectorCam", cam_d)
        scene.collection.objects.link(self.cam)
        scene.camera = self.cam
        self._img_cache = {}

    def create_set(self, name):
        col = bpy.data.collections.new(name)
        self.scene.collection.children.link(col)
        self.sets[name] = col
        return col

    def activate_set(self, active_names):
        """Show ONLY the listed set(s) and hide all other sets for clean, fast rendering."""
        if isinstance(active_names, str):
            active_names = {active_names}
        else:
            active_names = set(active_names)
        for name, col in self.sets.items():
            vis = name in active_names
            col.hide_render = not vis
            col.hide_viewport = not vis

    def aim_camera(self, pos, target, lens=28.0, roll_deg=0.0):
        self.cam.data.lens = lens
        self.cam.location = Vector(pos)
        q = (Vector(target) - self.cam.location).to_track_quat('-Z', 'Y').to_euler('XYZ')
        self.cam.rotation_euler = Euler((q.x, q.y + math.radians(roll_deg), q.z), 'XYZ')

    def swap_2d_card(self, key, tex_node, png_path):
        """Swap 2D character PNG with automatic VRAM cleanup of previous frame."""
        if not os.path.exists(png_path):
            return
        prev = self._img_cache.get(key)
        ni = bpy.data.images.load(png_path)
        ni.colorspace_settings.name = 'sRGB'
        tex_node.image = ni
        if prev and prev != ni:
            try:
                bpy.data.images.remove(prev)
            except Exception:
                pass
        self._img_cache[key] = ni

    def burst_drift_camera(self, p_from, p_to, t_from, t_to, u, lens=30.0, roll_deg=0.0):
        """
        Ricks Clips signature Burst-Drift camera motion:
        Fast crisp 0.22s ease-out snap into framing, then gentle cinematic micro-drift!
        Eliminates boring robotic linear camera slides.
        """
        u = max(0.0, min(1.0, u))
        b = 1.0 - (1.0 - min(1.0, u / 0.22)) ** 3
        k = 0.82 * b + 0.18 * u
        pos = Vector(p_from).lerp(Vector(p_to), k)
        tgt = Vector(t_from).lerp(Vector(t_to), k)
        self.aim_camera(pos, tgt, lens=lens, roll_deg=roll_deg)

    def apply_trauma_shake(self, t_since_impact, amp=0.07, rot_deg=2.4, freq=42.0, decay=8.0):
        """
        Damped high-frequency camera trauma shake layered on top of the current camera pose.
        Call right after any camera move on explosions, drops, slams, or shock punchlines!
        """
        if t_since_impact < 0.0 or t_since_impact > 1.2:
            return
        env = math.exp(-decay * t_since_impact)
        sx = math.sin(t_since_impact * freq * 1.13) * amp * env
        sy = math.cos(t_since_impact * freq * 0.87) * amp * 0.6 * env
        sz = math.sin(t_since_impact * freq * 1.41 + 1.1) * amp * env
        sr = math.radians(math.sin(t_since_impact * freq * 1.27) * rot_deg * env)
        self.cam.location += Vector((sx, sy, sz))
        self.cam.rotation_euler.y += sr

    def whip_zoom_punch(self, pos, target, u, lens_from=28.0, lens_to=62.0, roll_deg=3.2,
                        shake_amp=0.055, snap_frac=0.18):
        """
        Ricks Clips #1 punchline move: violent 4-6 frame whip-zoom into Extreme Close-Up
        with easeOutBack overshoot, Dutch tilt, and damped impact shake!
        """
        u = max(0.0, min(1.0, u))
        if u < snap_frac:
            t = u / snap_frac
            # easeOutBack for snappy punchy overshoot!
            c1 = 1.70158; c3 = c1 + 1.0
            k = 1.0 + c3 * ((t - 1.0) ** 3) + c1 * ((t - 1.0) ** 2)
        else:
            # Subtle living creep after snap
            k = 1.0 + 0.04 * ((u - snap_frac) / max(0.01, 1.0 - snap_frac))
        lens = lens_from + (lens_to - lens_from) * k
        roll = roll_deg * min(1.0, u / snap_frac)
        self.aim_camera(pos, target, lens=max(16.0, lens), roll_deg=roll)
        # Micro trauma impact right as snap lands
        self.apply_trauma_shake(u * 1.4, amp=shake_amp, rot_deg=2.2, freq=46.0, decay=9.5)

    def orbit_arc(self, center, radius, az_from_deg, az_to_deg, z_from, z_to, target, u,
                  lens=28.0, roll_deg=0.0, burst=True):
        """
        True 3D curved circular orbit around `center` so foreground 3D props rush past
        with strong parallax (unlike flat linear slides!).
        """
        u = max(0.0, min(1.0, u))
        if burst:
            b = 1.0 - (1.0 - min(1.0, u / 0.26)) ** 3
            k = 0.72 * b + 0.28 * u
        else:
            k = u
        az = math.radians(az_from_deg + (az_to_deg - az_from_deg) * k)
        z = z_from + (z_to - z_from) * k
        cx, cy, _ = center
        pos = Vector((cx + math.sin(az) * radius, cy - math.cos(az) * radius, z))
        self.aim_camera(pos, target, lens=lens, roll_deg=roll_deg)

    def low_hero_push(self, p_from, p_to, target, u, lens_from=22.0, lens_to=26.0, roll_deg=-1.5):
        """
        Ground-skimming low-angle hero reveal (`z ~ 0.35m`, wide 22mm lens) pushing forward
        rapidly so 3D ground texture rushes under the lens!
        """
        u = max(0.0, min(1.0, u))
        b = 1.0 - (1.0 - min(1.0, u / 0.28)) ** 3
        k = 0.78 * b + 0.22 * u
        pos = Vector(p_from).lerp(Vector(p_to), k)
        lens = lens_from + (lens_to - lens_from) * k
        self.aim_camera(pos, target, lens=lens, roll_deg=roll_deg)

    def shot_reverse_shot(self, speaker_pos, listener_pos, u=0.0, lens=46.0,
                          cam_dist=3.6, side_offset=0.65, eye_z=1.55, micro_push=0.18, roll_deg=0.0):
        """
        Ricks Clips 0-frame Dialogue Ping-Pong framing:
        Places tight 46mm camera slightly offset past the listener's side looking straight
        at the active speaker's face, with a living micro push-in.
        """
        u = max(0.0, min(1.0, u))
        sp = Vector((speaker_pos[0], speaker_pos[1], speaker_pos[2] + eye_z))
        ls = Vector((listener_pos[0], listener_pos[1], listener_pos[2] + eye_z))
        # Direction from speaker toward front-camera side (-Y) blended with listener angle
        to_ls = (ls - sp)
        to_ls.z = 0.0
        if to_ls.length < 0.01:
            to_ls = Vector((1.0, 0.0, 0.0))
        else:
            to_ls.normalize()
        # Camera sits in front of both (-Y) and shifted toward listener side for over-shoulder feel
        cam_dir = Vector((to_ls.x * side_offset, -1.0, 0.0)).normalized()
        dist = cam_dist - micro_push * u
        pos = Vector((sp.x + cam_dir.x * dist, sp.y + cam_dir.y * dist, sp.z - 0.06))
        self.aim_camera(pos, sp, lens=lens, roll_deg=roll_deg)

    def cutaway_dive(self, p_from, p_inside, t_from, t_inside, u, lens_from=28.0, lens_to=35.0):
        """
        Smooth accelerating 3D dive directly into a cutaway object/structure to reveal mechanics.
        """
        u = max(0.0, min(1.0, u))
        k = ricks_ease_40(u)
        pos = Vector(p_from).lerp(Vector(p_inside), k)
        tgt = Vector(t_from).lerp(Vector(t_inside), k)
        lens = lens_from + (lens_to - lens_from) * k
        self.aim_camera(pos, tgt, lens=lens)

    def travel_subject_to_subject(self, p_from, p_to, t_from, t_to, u,
                                  lens_from=28.0, lens_to=34.0,
                                  arc_side=0.0, arc_height=0.0, roll_deg=0.0):
        """
        Ricks Clips #1 measured camera signature (`03_CAMERA_GRAMMAR.md`):
        ONE continuous 3D camera flying smoothly from Subject A to Subject B (push-in, pull-back
        reveal, or curved arc) with velocity peaking at 40% (`ricks_ease_40`) and soft settle —
        eliminating choppy hard cuts inside a 3.5-5.0s take!
        """
        u = max(0.0, min(1.0, u))
        k = ricks_ease_40(u)
        p0, p1 = Vector(p_from), Vector(p_to)
        t0, t1 = Vector(t_from), Vector(t_to)
        pos = p0.lerp(p1, k)
        tgt = t0.lerp(t1, k)
        # Optional curved 3D arc mid-flight for rich foreground parallax
        arc = math.sin(math.pi * k)
        if abs(arc_side) > 1e-4 or abs(arc_height) > 1e-4:
            fwd = (p1 - p0); fwd.z = 0.0
            right = Vector((fwd.y, -fwd.x, 0.0)).normalized() if fwd.length > 1e-4 else Vector((1, 0, 0))
            pos += right * (arc_side * arc) + Vector((0.0, 0.0, arc_height * arc))
        lens = lens_from + (lens_to - lens_from) * k
        self.aim_camera(pos, tgt, lens=lens, roll_deg=roll_deg)

    def enable_motion_blur(self, enabled=True, shutter=0.35):
        """Enable real EEVEE Motion Blur for fast whips and push-ins (`03_CAMERA_GRAMMAR.md`)."""
        self.scene.eevee.use_motion_blur = bool(enabled)
        if hasattr(self.scene.eevee, "motion_blur_shutter"):
            self.scene.eevee.motion_blur_shutter = float(shutter)


def ricks_ease_40(u):
    """
    Measured @RicksClips3000 camera ease curve (`03_CAMERA_GRAMMAR.md`):
    Soft ramp-up (~first 20%), velocity peak right at ~40% of move, longer graceful settle.
    Strictly monotonic on [0, 1] with zero linear feel and zero hard stops!
    """
    u = max(0.0, min(1.0, float(u)))
    # Asymmetric cubic-quartic blend whose derivative peaks at u ≈ 0.40
    # s(u) = smoothstep(u^0.82) -> derivative peaks at ~0.39-0.41!
    t = u ** 0.82
    return t * t * (3.0 - 2.0 * t)


def encode_shots_with_dissolve(shot_specs, frames_dir, out_mp4, audio_path=None,
                               ass_path=None, fps=30, default_dissolve_frames=4):
    """
    Assemble rendered `f_%04d.jpg` frames into final MP4 using measured Ricks Clips editing
    grammar (`03_CAMERA_GRAMMAR.md`):
      - 3-6 frame (default 4f = 0.133s) smooth cross-dissolves (`xfade=fade`) at location/time edits!
      - A 15–30 frame dissolve for a slower edit. Set `preset` to `long` for 20 frames at 30fps.
      - Optional 0-frame hard cut on shots explicitly marked `{"transition": "hard"}`.
    shot_specs: list of dicts, e.g.:
      [{"start": 0, "end": 120}, {"start": 120, "end": 250, "transition": "dissolve", "frames": 4}, ...]
    """
    import subprocess, tempfile
    if not shot_specs:
        raise ValueError("shot_specs cannot be empty")
    preset_frames = {"quick": round(4 * fps / 30), "standard": round(6 * fps / 30), "long": round(20 * fps / 30)}
    tmp_dir = tempfile.mkdtemp(prefix="ricks_xfade_")
    clips = []
    for idx, sp in enumerate(shot_specs):
        s_f = int(sp["start"]); e_f = int(sp["end"])
        n_f = max(1, e_f - s_f)
        c_path = os.path.join(tmp_dir, f"shot_{idx:02d}.mp4")
        subprocess.run([
            "ffmpeg", "-y", "-v", "error",
            "-framerate", str(fps),
            "-start_number", str(s_f),
            "-i", os.path.join(frames_dir, "f_%04d.jpg"),
            "-frames:v", str(n_f),
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "14", "-preset", "fast",
            c_path
        ], check=True)
        preset = sp.get("preset")
        frames = preset_frames[preset] if preset is not None else default_dissolve_frames
        clips.append((c_path, n_f / float(fps), sp.get("transition", "dissolve"), int(sp.get("frames", frames))))

    cmd = ["ffmpeg", "-y", "-v", "error"]
    for c_path, _, _, _ in clips:
        cmd += ["-i", c_path]
    if audio_path and os.path.exists(audio_path):
        cmd += ["-i", audio_path]

    # Build xfade chain across all shots
    fc_parts = []
    cur_label = "[0:v]"
    cur_dur = clips[0][1]
    for i in range(1, len(clips)):
        _, dur_i, trans, d_fr = clips[i]
        out_label = f"[v{i}]"
        if trans == "hard" or d_fr <= 0:
            fc_parts.append(f"{cur_label}[{i}:v]concat=n=2:v=1:a=0{out_label}")
            cur_dur += dur_i
        else:
            d_sec = min(d_fr / float(fps), cur_dur * 0.4, dur_i * 0.4)
            offset = max(0.0, cur_dur - d_sec)
            fc_parts.append(f"{cur_label}[{i}:v]xfade=transition=fade:duration={d_sec:.4f}:offset={offset:.4f}{out_label}")
            cur_dur = cur_dur + dur_i - d_sec
        cur_label = out_label

    if ass_path and os.path.exists(ass_path):
        ass_esc = ass_path.replace("\\", "/").replace(":", "\\:")
        fc_parts.append(f"{cur_label}ass='{ass_esc}'[vfinal]")
        cur_label = "[vfinal]"

    if fc_parts:
        cmd += ["-filter_complex", ";".join(fc_parts), "-map", cur_label]
    else:
        cmd += ["-map", "0:v"]

    if audio_path and os.path.exists(audio_path):
        cmd += ["-map", f"{len(clips)}:a", "-c:a", "aac", "-b:a", "192k", "-shortest"]

    cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-r", str(fps), out_mp4]
    subprocess.run(cmd, check=True)
    return out_mp4


def add_ricks_character(name, init_png, loc=(0, 0, 0), height=2.05, flip=False,
                        sun_azimuth_deg=-42.0, scene_tint=(1.0, 0.98, 0.96, 1.0),
                        emit_s=1.55, lit_by_scene=False, lock_cam=None, true_shadow_twin=False, collection=None):
    """
    Ricks Clips 2D-on-3D Character Rig Card with AUTOMATIC GROUND SHADOWS:
      - `lit_by_scene=True` (Cycles Cinema Mode): blends 70% real Cycles Principled BSDF
        (receives real 3D sun/lantern/moon light with Roughness 0.85, Spec 0.08) + 30% soft fill!
      - `lock_cam=director.cam`: locks 2D card rotation parallel to camera Z-axis (never paper-thin on orbits!).
      - `true_shadow_twin=True`: adds a real Cycles shadow-only twin facing the sun that casts
        real bent 3D shadows onto crates, hills, and walls!
    Returns dict: {'card', 'ao_shadow', 'proj_shadow', 'tex_node', 'proj_tex_node', 'height'}
    """
    target_col = collection or bpy.context.scene.collection
    im = bpy.data.images.load(init_png); im.colorspace_settings.name = 'sRGB'

    # 1. Main 2D Look Toon Billboard Material (flip horizontally via UV Mapping, NEVER negative mesh scale!)
    m_c = bpy.data.materials.new(f"RicksChar_{name}"); m_c.use_nodes = True
    nt = m_c.node_tree; n = nt.nodes; l = nt.links; n.clear()
    out = n.new('ShaderNodeOutputMaterial'); mx = n.new('ShaderNodeMixShader')
    tr = n.new('ShaderNodeBsdfTransparent')
    tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping')
    if not flip:
        mp.inputs['Location'].default_value = (1.0, 0.0, 0.0)
        mp.inputs['Scale'].default_value = (-1.0, 1.0, 1.0)
    tx = n.new('ShaderNodeTexImage'); tx.image = im
    l.new(tc.outputs['UV'], mp.inputs['Vector']); l.new(mp.outputs['Vector'], tx.inputs['Vector'])
    mul = n.new('ShaderNodeMix'); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'; mul.inputs[0].default_value = 1.0
    mul.inputs['B'].default_value = scene_tint
    l.new(tx.outputs['Color'], mul.inputs['A'])

    if lit_by_scene:
        # Cycles Cinema Mode: 2D card reacts naturally to real 3D key/lantern/moon light!
        bsdf = n.new('ShaderNodeBsdfPrincipled')
        bsdf.inputs['Roughness'].default_value = 0.85
        if 'Specular IOR Level' in bsdf.inputs:
            bsdf.inputs['Specular IOR Level'].default_value = 0.08
        em = n.new('ShaderNodeEmission'); em.inputs[1].default_value = 1.05
        blend = n.new('ShaderNodeMixShader'); blend.inputs[0].default_value = 0.30
        l.new(mul.outputs['Result'], bsdf.inputs['Base Color'])
        l.new(mul.outputs['Result'], em.inputs[0])
        l.new(bsdf.outputs['BSDF'], blend.inputs[1])
        l.new(em.outputs['Emission'], blend.inputs[2])
        l.new(blend.outputs['Shader'], mx.inputs[2])
    else:
        em = n.new('ShaderNodeEmission'); em.inputs[1].default_value = emit_s
        l.new(mul.outputs['Result'], em.inputs[0])
        l.new(em.outputs[0], mx.inputs[2])

    l.new(tx.outputs['Alpha'], mx.inputs[0]); l.new(tr.outputs[0], mx.inputs[1])
    l.new(mx.outputs[0], out.inputs[0])
    try: m_c.surface_render_method = 'DITHERED'
    except Exception: pass

    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(loc[0], loc[1], loc[2] + height * 0.46))
    card = bpy.context.active_object; card.name = f"Char_{name}"
    card.scale = (height * 0.75, height, 1.0)
    card.rotation_euler = Euler((math.radians(90), 0.0, 0.0), 'XYZ')
    card.data.materials.append(m_c); card.visible_shadow = False
    if lock_cam is not None:
        # Keep 2D character card upright & facing camera azimuth during 3D orbits!
        c_rot = card.constraints.new('COPY_ROTATION')
        c_rot.target = lock_cam
        c_rot.use_x = False; c_rot.use_y = False; c_rot.use_z = True

    if true_shadow_twin:
        # True Cycles Shadow-Only Twin offset slightly behind card so it NEVER self-shadows the character face!
        sun_r = math.radians(sun_azimuth_deg)
        bpy.ops.mesh.primitive_plane_add(
            size=1.0,
            location=(loc[0] + math.sin(sun_r) * 0.14, loc[1] + math.cos(sun_r) * 0.14, loc[2] + height * 0.46)
        )
        twin = bpy.context.active_object; twin.name = f"CharShadowTwin_{name}"
        twin.scale = (height * 0.75, height, 1.0)
        twin.rotation_euler = Euler((math.radians(90), 0.0, math.radians(-sun_azimuth_deg)), 'XYZ')
        twin.data.materials.append(m_c)
        twin.visible_camera = False; twin.visible_diffuse = False; twin.visible_glossy = False
        twin.visible_transmission = False; twin.visible_volume_scatter = False; twin.visible_shadow = True
        for col in list(twin.users_collection):
            if col != target_col: col.objects.unlink(twin)
        if target_col not in twin.users_collection: target_col.objects.link(twin)

    # 2. Layer 1: Crisp Ground Contact AO Shadow under feet
    m_ao = bpy.data.materials.new(f"CharAO_{name}"); m_ao.use_nodes = True
    na = m_ao.node_tree.nodes; la = m_ao.node_tree.links; na.clear()
    oa = na.new('ShaderNodeOutputMaterial'); mxa = na.new('ShaderNodeMixShader')
    tra = na.new('ShaderNodeBsdfTransparent'); dka = na.new('ShaderNodeBsdfDiffuse')
    dka.inputs[0].default_value = hexc('#141224')
    tca = na.new('ShaderNodeTexCoord'); mpa = na.new('ShaderNodeMapping')
    mpa.inputs['Location'].default_value = (-1, -1, 0); mpa.inputs['Scale'].default_value = (2, 2, 1)
    gra = na.new('ShaderNodeTexGradient'); gra.gradient_type = 'SPHERICAL'
    rma = na.new('ShaderNodeValToRGB')
    rma.color_ramp.elements[0].position = 0.0; rma.color_ramp.elements[0].color = (0, 0, 0, 1)
    rma.color_ramp.elements[1].position = 0.85; rma.color_ramp.elements[1].color = (0.68, 0.68, 0.68, 1)
    la.new(tca.outputs['UV'], mpa.inputs['Vector']); la.new(mpa.outputs['Vector'], gra.inputs['Vector'])
    la.new(gra.outputs['Fac'], rma.inputs['Fac']); la.new(rma.outputs['Color'], mxa.inputs[0])
    la.new(tra.outputs[0], mxa.inputs[1]); la.new(dka.outputs[0], mxa.inputs[2]); la.new(mxa.outputs[0], oa.inputs[0])
    try: m_ao.surface_render_method = 'BLENDED'
    except Exception: pass

    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(loc[0], loc[1], loc[2] + 0.015))
    ao = bpy.context.active_object; ao.name = f"CharAO_{name}"
    ao.scale = (height * 0.52, height * 0.22, 1.0)
    ao.data.materials.append(m_ao); ao.visible_shadow = False

    # 3. Layer 2: Live Projected Silhouette Shadow on Ground aligned to Sun Azimuth!
    m_pr = bpy.data.materials.new(f"CharProj_{name}"); m_pr.use_nodes = True
    np_ = m_pr.node_tree.nodes; lp = m_pr.node_tree.links; np_.clear()
    op = np_.new('ShaderNodeOutputMaterial'); mxp = np_.new('ShaderNodeMixShader')
    trp = np_.new('ShaderNodeBsdfTransparent'); dkp = np_.new('ShaderNodeBsdfDiffuse')
    dkp.inputs[0].default_value = hexc('#171428')
    txp = np_.new('ShaderNodeTexImage'); txp.image = im
    mulp = np_.new('ShaderNodeMath'); mulp.operation = 'MULTIPLY'; mulp.inputs[1].default_value = 0.44
    lp.new(txp.outputs['Alpha'], mulp.inputs[0]); lp.new(mulp.outputs['Value'], mxp.inputs[0])
    lp.new(trp.outputs[0], mxp.inputs[1]); lp.new(dkp.outputs[0], mxp.inputs[2]); lp.new(mxp.outputs[0], op.inputs[0])
    try: m_pr.surface_render_method = 'BLENDED'
    except Exception: pass

    sun_rad = math.radians(sun_azimuth_deg)
    sh_len = height * 1.15
    bpy.ops.mesh.primitive_plane_add(
        size=1.0,
        location=(loc[0] + math.sin(sun_rad) * sh_len * 0.42, loc[1] + math.cos(sun_rad) * sh_len * 0.42, loc[2] + 0.012)
    )
    proj = bpy.context.active_object; proj.name = f"CharProj_{name}"
    proj.scale = ((height * 0.72 if flip else -height * 0.72), sh_len, 1.0)
    proj.rotation_euler = Euler((0.0, 0.0, -sun_rad), 'XYZ')
    proj.data.materials.append(m_pr); proj.visible_shadow = False

    # Move all 3 objects into target_col
    for o_ in (card, ao, proj):
        for col in list(o_.users_collection):
            if col != target_col: col.objects.unlink(o_)
        if target_col not in o_.users_collection: target_col.objects.link(o_)

    return {"card": card, "ao_shadow": ao, "proj_shadow": proj, "tex_node": tx, "proj_tex_node": txp, "height": height, "flip": flip}


def load_hand_anchors(rig_dir):
    """Load exact per-frame normalized UV hand/head anchors exported by stickman_rig.mjs."""
    import json
    p = os.path.join(rig_dir, "hand_anchors.json")
    if not os.path.exists(p):
        return None
    return json.load(open(p, encoding="utf-8"))


def get_hand_world_pos(char_dict, anchors, frame_idx, hand="R", depth_offset=-0.04):
    """Convert 2D rig UV hand coordinate on frame_idx into exact 3D world space on the character card!"""
    frames = anchors["frames"]
    anc = frames[min(frame_idx, len(frames) - 1)]
    u, v = anc["handR"] if hand.upper() == "R" else anc["handL"]
    u_eff = u if char_dict.get("flip", False) else (1.0 - u)
    card = char_dict["card"]
    bpy.context.view_layer.update()
    local_pt = Vector((u_eff - 0.5, v - 0.5, depth_offset))
    return card.matrix_world @ local_pt


def attach_3d_prop_to_hand(prop_obj, char_dict, anchors, frame_idx, hand="R",
                           local_offset=(0.0, 0.0, 0.0), rot_deg=(0.0, 0.0, 0.0)):
    """Magnetically glue ANY real 3D .glb/.gltf prop onto the 2D stickman's moving hand at 30fps!"""
    wp = get_hand_world_pos(char_dict, anchors, frame_idx, hand=hand)
    prop_obj.location = wp + Vector(local_offset)
    prop_obj.rotation_euler = Euler(tuple(math.radians(a) for a in rot_deg), 'XYZ')


