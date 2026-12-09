# Blender stage, part 4: YOUR SETS. One group per set, each at its own X offset so they never overlap.
# Example showcases PVM Vietnamese Ricks Clips EEVEE Look-Dev:
#   - 'street': Vietnamese tube-house street + sidewalk trà đá cafe + karst skyline + moving car + clouds (preset 'day')
#   - 'study':  Warm bright wood-plank interior study with bookshelves, desk, lamps, and globe (preset 'indoor')
# Replace with your story's sets (matching SET names & X offsets in story.js).
SETS = {}      # name -> group (shown only while a shot uses it)
SET_X = {}     # name -> x offset
SET_LOOK = {}  # name -> preset key ('day'|'night'|'golden'|'indoor'|'crowd') OR tuple (sky_hex, sky_str, sun_e, sun_rgb)

# ---------- Vietnamese town street (outdoors, Ricks 'day' preset) ----------
SET_X['street'] = 0
ST = grp('set_street', (0, 0, 0))
SETS['street'] = ST
SET_LOOK['street'] = 'day'

obj('road', g_plane(56, 34), mat_toon('#7d766e', 0.88), (0, 0, 0), (-P2, 0, 0), ST, ink=0)
# Road markings
for rx in range(-20, 24, 4):
    obj('dash', g_box(1.8, 0.02, 0.16), mat_toon('#f2efe6'), (rx, 0.01, -0.4), parent=ST, ink=0)

vn_street_row(ST, z=-7.2, count=9, seed=42)
vn_cafe_sidewalk(ST, x=-2.4, z=-2.6, ry=0.15)
vn_cafe_sidewalk(ST, x=4.2, z=-2.7, ry=-0.2)
vn_karst_skyline(ST, z=-38, count=13)

for i in range(7):
    x = -12 + i * 4.0
    lp = grp('lamp', (x, 0, -2.3), parent=ST)
    obj('post', g_cyl(0.05, 0.06, 2.8, 10), mat_toon('#2c2a33'), (0, 1.4, 0), parent=lp, ink=0.006)
    obj('bulb', g_sphere(0.14, 12, 10), mat_emit('#fff1c4', 2.6), (0, 2.9, 0), parent=lp, ink=0.004)

CLOUDS = []
for i in range(6):
    c = grp('cloud', (-16 + i * 6.5, 9.5 + (i % 3), -24), parent=ST)
    CLOUDS.append(c)
    for k in range(3):
        obj('puff', g_sphere(1.3 - k * 0.2, 12, 8), mat_toon('#ffffff', 0.9), (k * 1.15 - 1.15, 0.2 * (k % 2), 0), parent=c, ink=0.01, smooth=True)

CAR, WHEELS = make_car(ST, body='#3fc1c9', roof='#f6efe0', loc=(-6, 0, 0.6), ry=P2)

# ---------- study (indoors, Ricks 'indoor' preset with bright wood planks L* 72-80) ----------
SET_X['study'] = 60
SD = grp('set_study', (60, 0, 0))
SETS['study'] = SD
SET_LOOK['study'] = 'indoor'

room(SD, 9, 8, 3.5, mat_brick('#d6a87c', '#c9986b', '#eadbc8', scale=3.2), mat_planks('#d8b886', '#caa470', '#5a3e28', scale=3.5))
shelf(SD, -3.2, -3.6)
shelf(SD, 3.2, -3.6)
desk(SD, 0, -1.6, col='#9a683e', w=1.4, d=0.75)
lamp(SD, 0, 2.7, -1.0, energy=95)
lamp(SD, -3, 2.4, -2.5, energy=55)
lamp(SD, 3, 2.4, -2.5, energy=55)
obj('globe', g_sphere(0.24, 18, 12), mat_toon('#3f86c9', 0.35), (0.35, 0.98, -1.6), parent=SD, ink=0.006, smooth=True)
obj('lamp_base', g_cyl(0.08, 0.11, 0.04, 12), mat_metal('#b8c4d0'), (-0.42, 0.76, -1.6), parent=SD, ink=0.004)
obj('lamp_stem', g_cyl(0.02, 0.02, 0.32, 8), mat_metal('#b8c4d0'), (-0.42, 0.94, -1.6), parent=SD, ink=0.004)
obj('lamp_shade', g_cone(0.20, 0.22, 14), mat_emit('#ffe8a6', 2.2), (-0.42, 1.15, -1.6), parent=SD, ink=0.005)

def animate_sets(f, setname):
    """Per-frame life for each set (call every frame). Keep something moving in every shot."""
    if setname == 'street':
        for i, c in enumerate(CLOUDS):
            c.location = ((-16 + i * 6.5) + f * 0.012, c.location[1], c.location[2])
        CAR.location = (-6 + f * 0.05, 0, 0.6)
        for w in WHEELS:
            w.rotation_euler = (f * 0.14, 0, 0)
