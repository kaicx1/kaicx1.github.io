"""
Rim-lip alignment tool for a phone, built on a 500 mm 2020 aluminium extrusion.

Parts (print in PETG or PLA, 4 walls, 40% infill):
  foot.stl   x2  - slides on the bar, prong touches the rim lip
  cradle.stl x1  - holds the phone flat, screen facing away from the wheel

Hardware: 500 mm 2020 extrusion (T-slot or V-slot), 4x M5x10 button-head
screws + 4x M5 drop-in T-nuts, one rubber band.

Edit the numbers below for your phone (measure WITH the case on), then run:
  pip install manifold3d trimesh numpy
  python3 align_tool.py
"""
import numpy as np
import trimesh
from manifold3d import Manifold, set_circular_segments

set_circular_segments(96)

# ---- your phone, with case (mm) ----
PHONE_W = 78.0     # width across the screen
PHONE_T = 11.0     # thickness incl. case, excluding camera bump
CLEAR = 0.6        # slide-in clearance

# ---- bar / screws ----
BAR = 20.0         # 2020 extrusion face width
M5 = 5.5           # clearance hole
HEAD_D = 10.5      # button-head counterbore
# ---- foot ----
PRONG_D = 10.0
PRONG_LEN = 40.0   # stand-off from bar face: clears tyre bulge and wheel face


def box(x, y, z, cx=0, cy=0, z0=0):
    return Manifold.cube([x, y, z]).translate([cx - x / 2, cy - y / 2, z0])


def cyl(h, d, x=0, y=0, z0=0, d2=None):
    return Manifold.cylinder(h, d / 2, (d2 if d2 else d) / 2).translate([x, y, z0])


def foot():
    t = 6.0
    plate = box(50, BAR, t, cx=0)
    # screw at one end, prong at the other
    hole = cyl(t + 2, M5, x=-13, z0=-1)
    prong = cyl(PRONG_LEN - 6, PRONG_D, x=12, z0=t - 0.01)
    tip = cyl(6, PRONG_D, x=12, z0=t + PRONG_LEN - 6 - 0.02, d2=3.0)
    ball = Manifold.sphere(1.6).translate([12, 0, t + PRONG_LEN - 0.3])
    # fillet-ish collar so the prong doesn't snap off
    collar = cyl(5, PRONG_D + 8, x=12, z0=t - 0.01, d2=PRONG_D)
    return (plate + collar + prong + tip + ball) - hole


def cradle():
    L = 60.0                    # length along the bar
    base_t = 6.0
    rail_h = 1.5
    wall = 3.0
    inner = PHONE_W + 2 * CLEAR
    W = inner + 2 * wall
    base = box(L, W, base_t)
    # two rails the phone back rests on (keeps case texture / bumps off)
    rails = box(L, 5, rail_h, cy=inner / 2 - 9, z0=base_t - 0.01) + \
            box(L, 5, rail_h, cy=-(inner / 2 - 9), z0=base_t - 0.01)
    wall_h = rail_h + PHONE_T + CLEAR
    walls = box(L, wall, wall_h, cy=inner / 2 + wall / 2, z0=base_t - 0.01) + \
            box(L, wall, wall_h, cy=-(inner / 2 + wall / 2), z0=base_t - 0.01)
    lip_z = base_t + wall_h - 0.02
    lips = box(L, wall + 2.5, 2, cy=inner / 2 + wall / 2 - 1.25, z0=lip_z) + \
           box(L, wall + 2.5, 2, cy=-(inner / 2 + wall / 2 - 1.25), z0=lip_z)
    body = base + rails + walls + lips
    # screws on the centre line, heads recessed below the rails
    for x in (-20, 20):   # 40 mm spacing, same as the printed spine pegs
        body -= cyl(base_t + 2, M5, x=x, z0=-1)
        body -= cyl(base_t, HEAD_D, x=x, z0=2.5)
    # V notch marks the "UP" end (position A)
    notch = Manifold.cylinder(base_t + 2, 7, 7, 3).translate([L / 2, 0, -1])
    body -= notch
    # rubber-band grooves on the outside of each wall
    for s in (1, -1):
        body -= box(4, 1.6, wall_h + 4, cx=0, cy=s * (W / 2 + 0.2), z0=base_t)
    return body


def cradle_16pro():
    """Full-length cradle for a bare iPhone 16 Pro (149.6 x 71.5 x 8.25 mm).
    Closed end = top of phone = UP. Window under the camera bump so the
    phone back sits flat on the rails. Screen faces up/out."""
    pw, pl, pt, clr = 71.5, 149.6, 8.3, 0.6
    base_t, rail_h, wall, stop_t = 6.0, 1.5, 3.0, 3.0
    inner = pw + 2 * clr
    W = inner + 2 * wall
    L = pl + clr                      # pocket length, open at the bottom end
    x0 = -L / 2                       # bottom (open) end
    xt = L / 2                        # top of phone sits here
    base = box(L + stop_t, W, base_t, cx=stop_t / 2)
    rails = box(L, 5, rail_h, cy=inner / 2 - 9, z0=base_t - 0.01) + \
            box(L, 5, rail_h, cy=-(inner / 2 - 9), z0=base_t - 0.01)
    wall_h = rail_h + pt + clr
    walls = box(L + stop_t, wall, wall_h, cx=stop_t / 2, cy=inner / 2 + wall / 2, z0=base_t - 0.01) + \
            box(L + stop_t, wall, wall_h, cx=stop_t / 2, cy=-(inner / 2 + wall / 2), z0=base_t - 0.01)
    stop = box(stop_t, W, wall_h, cx=xt + stop_t / 2, z0=base_t - 0.01)
    lip_z = base_t + wall_h - 0.02
    lips = box(L + stop_t, wall + 2.5, 2, cx=stop_t / 2, cy=inner / 2 + wall / 2 - 1.25, z0=lip_z) + \
           box(L + stop_t, wall + 2.5, 2, cx=stop_t / 2, cy=-(inner / 2 + wall / 2 - 1.25), z0=lip_z)
    body = base + rails + walls + stop + lips
    # camera window: top end, on the -y side (camera is top-right seen from the screen)
    cam = 56.0
    body -= box(cam, cam, base_t + rail_h + 2, cx=xt - cam / 2, cy=-inner / 2 + cam / 2, z0=-1)
    # screws on the centre line, clear of the window
    for x in (-45, -5):
        body -= cyl(base_t + 2, M5, x=x, z0=-1)
        body -= cyl(base_t, HEAD_D, x=x, z0=2.5)
    # V notch in the top of the end stop marks UP
    body -= Manifold.cylinder(8, 6, 6, 3).rotate([0, 90, 0]).translate([xt - 1, 0, base_t + wall_h + 2])
    # rubber-band grooves
    for s in (1, -1):
        body -= box(4, 1.6, wall_h + 4, cx=-30, cy=s * (W / 2 + 0.2), z0=base_t)
    return body


# ---------------------------------------------------------------------------
# ALL-PRINTED VERSION: the aluminium bar and screws become printed parts.
#   spine.stl  x1  centre beam; the cradle snaps onto its two pegs
#   arm.stl    x2  plug into the spine (crush ribs = no wobble)
#   foot_slide.stl x2  slide along the arms, pinned at 8 mm steps
#   pin.stl    x6  (4 used, 2 spare) friction pins, print lying flat
# ---------------------------------------------------------------------------
ARM_W, ARM_H = 18.0, 14.0         # arm cross-section (y, z)
SP_W, SP_H, SP_L = 28.0, 22.0, 150.0
TUN_D = 45.0                      # how far each arm goes into the spine
PIN_D, PIN_HOLE = 3.9, 4.2
RIB = 0.35                        # crush-rib height


def _tunnel(length, w, h, x0, direction):
    """Rectangular socket with crush ribs, opening toward +x if direction>0."""
    gap = 0.2
    t = box(length, w + 2 * gap, h + 2 * gap, cx=x0 + direction * length / 2, z0=-(h / 2 + gap))
    ribs = []
    for yy in (-w / 4, w / 4):     # ribs on top and bottom faces
        for zz in (h / 2 + gap - RIB / 2, -(h / 2 + gap) + RIB / 2):
            ribs.append(box(length, 1.0, RIB + 0.02, cx=x0 + direction * length / 2, cy=yy, z0=zz - RIB / 2))
    for zz in (-h / 4, h / 4):     # ribs on the side faces
        for yy in (w / 2 + gap - RIB / 2, -(w / 2 + gap) + RIB / 2):
            ribs.append(box(length, RIB + 0.02, 1.0, cx=x0 + direction * length / 2, cy=yy, z0=zz - 0.5))
    for r in ribs:
        t -= r
    return t


def spine():
    # printed upright: bottom on the bed, pegs on top
    body = box(SP_L, SP_W, SP_H)
    zc = SP_H / 2
    for d in (1, -1):
        body -= _tunnel(TUN_D + 1, ARM_W, ARM_H, d * (SP_L / 2 + 1), -d).translate([0, 0, zc])
        # cross pin (along y) through spine walls and arm
        px = d * (SP_L / 2 - TUN_D / 2)
        body -= Manifold.cylinder(SP_W + 2, PIN_HOLE / 2).rotate([90, 0, 0]).translate([px, SP_W / 2 + 1, zc])
    # snap pegs for the cradle (holes 40 mm apart on the cradle centre line)
    for x in (-45, -5):
        shaft = cyl(2.5 + 0.02, 5.1, x=x, z0=SP_H - 0.01)
        barb = cyl(2.0, 6.3, x=x, z0=SP_H + 2.5, d2=4.6)
        peg = shaft + barb
        peg -= box(1.4, 8, 6, cx=x, z0=SP_H + 0.6)      # slit so the barb can squeeze
        body += peg
    return body


def arm():
    L = 200.0
    a = box(L, ARM_W, ARM_H, cx=L / 2)                 # x = 0 is the spine end
    def hole(u):
        return Manifold.cylinder(ARM_W + 2, PIN_HOLE / 2).rotate([90, 0, 0]).translate([u, ARM_W / 2 + 1, ARM_H / 2])
    a -= hole(TUN_D / 2)                               # spine pin
    # foot positions: prong radius 156..212 mm in 8 mm steps
    for r in range(156, 213, 8):
        a -= hole(r - (SP_L / 2 - TUN_D))
    # chamfer mark on the spine end
    a -= box(4, ARM_W + 2, 4, cx=0, z0=ARM_H - 2).rotate([0, 0, 0])
    return a


def foot_slide():
    L, wall = 30.0, 3.2
    ow, oh = ARM_W + 2 * 0.2 + 2 * wall, ARM_H + 2 * 0.2 + 2 * wall
    body = box(L, ow, oh, z0=0)
    body -= _tunnel(L + 2, ARM_W, ARM_H, -(L / 2 + 1), 1).translate([0, 0, oh / 2])
    body -= Manifold.cylinder(ow + 2, PIN_HOLE / 2).rotate([90, 0, 0]).translate([0, ow / 2 + 1, oh / 2])
    # prong on top (in use it points at the wheel)
    collar = cyl(5, PRONG_D + 8, z0=oh - 0.01, d2=PRONG_D)
    prong = cyl(PRONG_LEN - 6, PRONG_D, z0=oh - 0.01)
    tip = cyl(6, PRONG_D, z0=oh + PRONG_LEN - 6 - 0.02, d2=3.0)
    ball = Manifold.sphere(1.6).translate([0, 0, oh + PRONG_LEN - 0.3])
    return body + collar + prong + tip + ball


def pin():
    # D-shaped so it prints lying flat; 30 mm long with a grip head
    L = 32.0
    p = Manifold.cylinder(L, PIN_D / 2).rotate([0, 90, 0]).translate([0, 0, PIN_D / 2 - 0.4])
    p += Manifold.cylinder(2.5, 4.0).rotate([0, 90, 0]).translate([-2.5, 0, 4.0 - 0.4])
    p = p ^ box(80, 20, 20, cx=10, z0=0)              # flatten the bottom
    return p


def save(m, name):
    mesh = m.to_mesh()
    tm = trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3],
                         np.asarray(mesh.tri_verts), process=True)
    assert tm.is_watertight, name
    tm.export(name)
    b = tm.bounds
    print(f"{name}: {np.round(b[1] - b[0], 1)} mm, volume {tm.volume / 1000:.1f} cm3")


if __name__ == "__main__":
    save(foot(), "foot.stl")
    save(cradle(), "cradle.stl")
    save(cradle_16pro(), "cradle_iphone16pro.stl")
    save(spine(), "spine.stl")
    save(arm(), "arm.stl")
    save(foot_slide(), "foot_slide.stl")
    save(pin(), "pin.stl")
