"""V3 enclosure, dimensions in mm. Run with Python 3.11, manifold3d 4 and trimesh 5."""
from pathlib import Path

from manifold3d import Manifold as M
import trimesh

OUT = Path(__file__).resolve().parent
W, D, H = 176, 114, 94
WALL, BASE, LID = 2, 2.4, 2.4
SCREW_X, SCREW_Y = W / 2 - 8, D / 2 - 8
PILOT, CLEARANCE = 2.5, 3.5  # check with the test piece before printing
GLAND_D = 12.6                # M12 cable glands, check purchased part
GLANDS = [23, 44, 65]         # left to right in model coordinates
HARDPOINTS = [(x, y) for x in (-SCREW_X, SCREW_X) for y in (-SCREW_Y, SCREW_Y)]
TRAY = [(x, y) for x in (28, 68) for y in (-42, 22)]


def box(x, y, z, w, d, h):
    """Center in XY, bottom at z."""
    return M.cube((w, d, h)).translate((x-w/2, y-d/2, z))


def rod(x, y, z, r, h):
    return M.cylinder(h, r, r, 40).translate((x, y, z))


def rounded(x, y, z, w, d, h, r):
    return M.batch_hull([rod(x+i*(w/2-r), y+j*(d/2-r), z, r, h)
                         for i in (-1, 1) for j in (-1, 1)])


def panel_hole(x, y, z, d):
    return rod(0, 0, -4, d/2, 8).rotate((90, 0, 0)).translate((x, y, z))


def boss(x, y, z, h):
    return rod(x, y, z, 4.6, h) - rod(x, y, z+h-12, PILOT/2, 13)


def build():
    body = rounded(0, 0, 0, W, D, H, 10)
    body -= rounded(0, 0, BASE, W-2*WALL, D-2*WALL, H, 10-WALL)
    lid = rounded(0, 0, 0, W, D, LID, 10)
    for x, y in HARDPOINTS:
        body += boss(x, y, BASE-.4, H-BASE+.4)
        body += box(x, y+(4.8 if y>0 else -4.8), BASE-.4, 5, 4, H-BASE+.4)
        lid -= rod(x, y, -1, CLEARANCE/2, LID+2)

    # Isolated cell bay. Two 10 mm soft straps go under the floor.
    body += box(15, -10, 2, 2, 80, 78)
    for y in (-24, 24):
        for x in (-78, 10):
            body -= rounded(x, y, -1, 3, 13, BASE+2, 1.3)
    for y in (-43, 43):
        body += box(-34, y, 2, 70, 2, 8)
    body += box(-81, 0, 2, 2, 76, 8)
    # The carrier with a solid centre can be drilled after checking the PCB revision.
    tray = rounded(48, -10, 0, 50, 74, 2.4, 4)
    for x, y in TRAY:
        body += boss(x, y, 2, 13)
        tray -= rod(x, y, -1, CLEARANCE/2, 5)
    for y in (-31, 11):
        for x in (30, 66):
            tray -= rounded(x, y, -1, 3, 6, 5, 1.1)

    # Intake on right, exhaust in lid above the board only.
    for y in range(-35, 38, 6):
        body -= box(W/2, y, 9, 7, 3, 25)
    for x in range(26, 76, 6):
        lid -= rounded(x, -6, -1, 3, 56, LID+2, 1.5)
    for x in GLANDS:
        body -= panel_hole(x, D/2, 52, GLAND_D)
    # A thin face marking recess. No exposed conductors or air path here.
    body -= box(-42, -D/2, 30, 56, .9, 28)
    # Coupon printed standing to check bridging and screw fit.
    coupon = box(0, 0, 0, 42, 15, BASE) + box(0, 6.5, 2, 42, 2, 21)
    coupon += boss(-14, -1, 2, 13)
    coupon -= panel_hole(3, 7, 13, GLAND_D)
    coupon -= rod(14, -1, -1, CLEARANCE/2, BASE+2)
    return dict(base=body, lid=lid, carrier=tray, coupon=coupon)


if __name__ == "__main__":
    parts = build()
    assert (parts['base'] ^ parts['carrier'].translate((0, 0, 15))).volume() < 1e-6
    assert (parts['base'] ^ parts['lid'].translate((0, 0, H))).volume() < 1e-6
    # Protected battery 82 x 82 x 82 plus a 2 mm insulating pad.
    envelope = box(-34, 0, BASE+2, 82, 82, 82)
    assert (parts['base'] ^ envelope).volume() < 1e-6
    for name, part in parts.items():
        mesh = part.to_mesh()
        solid = trimesh.Trimesh(mesh.vert_properties[:, :3], mesh.tri_verts)
        dest = OUT / (name + '.stl')
        solid.export(dest)
        check = trimesh.load_mesh(dest)
        assert check.is_volume and len(part.decompose()) == 1, name
        print(name, check.extents.round(1), round(check.volume / 1000, 1), 'cm3')
