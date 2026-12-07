"""Lithophane cube parts. Units: mm.
Coordinates: X = left->right, Y = front->back (front at y=0), Z = up.
Body spans x 0..100, y 0..95, z 0..100. Bezel sits in front (y -5..0).
"""
import cadquery as cq

S = 100.0          # outer size
BODY_D = 95.0      # body depth (bezel adds 5)
WALL = 4.0
MAG_D = 5.2        # side-face pocket diameter (prints sideways; coupon test winner)
MAG_D_CORNER = 5.0 # front-corner bezel pockets (print facing up)
DEPTH_PROUD = 1.4  # top + right faces (magnet sticks out ~0.3)
DEPTH_RECESS = 1.8 # bottom + left faces (magnet sits ~0.1 below)
HOLE_D = 1.4       # wire holes
HOLE_SP = 3.0      # hole spacing
GROOVE_W, GROOVE_D = 1.0, 0.75
HOLE_ANG = 35.0   # wire-hole angle from the wall surface (degrees)
POS = (25.0, 75.0)                 # along-face positions
ROWS = (12.0, BODY_D - 12.0)       # front / back rows (y)
LET_H, LET_D = 12.0, 0.5
EYE_U = (15.0, 85.0)               # front-ring eyelet positions along each inner wall (2 per wall)
EYE_D, EYE_H = 1.6, 4.0            # eyelet hole diameter, how far it sticks out of the wall


def pocket_tool(origin, normal, xdir, depth):
    """Pocket + groove + 2 ANGLED wire holes, cutting inward from a face.
    normal points OUT of the part; xdir is the hole direction.
    Holes start at the groove ends and slant outward/inward at HOLE_ANG
    from the wall surface, so the wire bends gently instead of 90 deg."""
    import math
    pl = cq.Plane(origin=origin, xDir=xdir, normal=normal)
    wp = cq.Workplane(pl)
    pocket = wp.circle(MAG_D / 2).extrude(-depth)
    floor = cq.Workplane(pl).workplane(offset=-depth)
    groove = floor.rect(HOLE_SP + HOLE_D, GROOVE_W).extrude(-GROOVE_D)
    tool = pocket.union(groove)
    a = math.radians(HOLE_ANG)
    for sgn in (-1, 1):
        start = pl.toWorldCoords((sgn * HOLE_SP / 2, 0, -depth))
        d = pl.xDir.multiply(sgn * math.cos(a)).add(pl.zDir.multiply(-math.sin(a)))
        cyl = cq.Solid.makeCylinder(HOLE_D / 2, 12.0, start, d)
        tool = tool.union(cq.Workplane(pl).add(cyl))
    return tool


def plain_pocket(origin, normal, depth):
    """Magnet seat only, no wire groove or holes (front row: wire runs inside)."""
    return cq.Workplane(cq.Plane(origin=origin, normal=normal)).circle(MAG_D / 2).extrude(-depth)


def eyelets():
    """Closed-loop wire guides for the front ring, 2 per inner wall at y = ROWS[0].
    Built for the top wall, then rotated about the cube's Y axis onto the other 3.
    Back side is a 45 deg wedge so it prints without supports (body prints back-down)."""
    y, top = ROWS[0], S - WALL
    one = None
    for u in EYE_U:
        wedge = (cq.Workplane("YZ").workplane(offset=u - 2)
                 .polyline([(y - 2, top), (y - 2, top - EYE_H), (y + 2, top - EYE_H),
                            (y + 2 + EYE_H, top)]).close().extrude(4))
        hole = cq.Solid.makeCylinder(EYE_D / 2, 6, cq.Vector(u - 3, y, top - 2), cq.Vector(1, 0, 0))
        e = wedge.cut(cq.Workplane().add(hole))
        one = e if one is None else one.union(e)
    out = one
    for ang in (90, 180, 270):
        out = out.union(one.rotate((50, 0, 50), (50, 1, 50), ang))
    return out


def text_tool(origin, normal, xdir, txt, h=LET_H):
    pl = cq.Plane(origin=origin, xDir=xdir, normal=normal)
    return cq.Workplane(pl).text(txt, h, -LET_D, kind="bold", combine=False)


def arrow_tool(origin, normal, xdir):
    pl = cq.Plane(origin=origin, xDir=xdir, normal=normal)
    pts = [(0, 8), (-6, 1), (-2, 1), (-2, -7), (2, -7), (2, 1), (6, 1)]
    return cq.Workplane(pl).polyline(pts).close().extrude(-LET_D)


def body(power=False):
    b = cq.Workplane("XY").box(S, BODY_D, S, centered=False)
    cavity = cq.Workplane("XY").box(S - 2 * WALL, BODY_D - WALL + 1, S - 2 * WALL,
                                    centered=False).translate((WALL, -1, WALL))
    b = b.cut(cavity)
    # bezel-support corner blocks (front, inside corners) 6x6, 8 deep
    for cx, cz in [(WALL, WALL), (S - WALL - 6, WALL), (WALL, S - WALL - 6), (S - WALL - 6, S - WALL - 6)]:
        b = b.union(cq.Workplane("XY").box(6, 8, 6, centered=False).translate((cx, 0, cz)))
    # bezel magnet pockets on front rim corners (3.35 from outer edges)
    for x, z in [(3.35, 3.35), (S - 3.35, 3.35), (3.35, S - 3.35), (S - 3.35, S - 3.35)]:
        pl = cq.Plane(origin=(x, 0, z), xDir=(1, 0, 0), normal=(0, -1, 0))
        b = b.cut(cq.Workplane(pl).circle(MAG_D_CORNER / 2).extrude(-1.7))

    b = b.union(eyelets())
    tools = []
    fy, by = ROWS
    for p in POS:
        # front row: plain magnet seats (front ring runs through the eyelets inside)
        tools.append(plain_pocket((p, fy, S), (0, 0, 1), DEPTH_PROUD))     # top
        tools.append(plain_pocket((p, fy, 0), (0, 0, -1), DEPTH_RECESS))   # bottom
        tools.append(plain_pocket((S, fy, p), (1, 0, 0), DEPTH_PROUD))     # right
        tools.append(plain_pocket((0, fy, p), (-1, 0, 0), DEPTH_RECESS))   # left
        # back row: wire still threads through the pockets (back junction needs it exposed)
        tools.append(pocket_tool((p, by, S), (0, 0, 1), (1, 0, 0), DEPTH_PROUD))
        tools.append(pocket_tool((p, by, 0), (0, 0, -1), (1, 0, 0), DEPTH_RECESS))
        tools.append(pocket_tool((S, by, p), (1, 0, 0), (0, 0, 1), DEPTH_PROUD))
        tools.append(pocket_tool((0, by, p), (-1, 0, 0), (0, 0, 1), DEPTH_RECESS))
    yc = BODY_D / 2
    tools += [
        arrow_tool((50, BODY_D, 72), (0, 1, 0), (-1, 0, 0)),
        text_tool((50, BODY_D, 56), (0, 1, 0), (-1, 0, 0), "UP", 10),
    ]
    for t in tools:
        b = b.cut(t)
    if power:  # cable notch from bottom edge of back wall
        notch = cq.Workplane("XY").box(4.5, WALL + 2, 12, centered=False) \
                  .translate((50 - 2.25, BODY_D - WALL - 1, -1))
        b = b.cut(notch)
    return b


def bezel():
    T = 5.0
    z = cq.Workplane("XZ").rect(S, S).extrude(T)  # XZ extrudes toward -Y
    z = z.translate((50, 0, 50))                   # spans y -5..0
    win = cq.Workplane("XY").box(80, T + 2, 80).translate((50, -2.5, 50))
    z = z.cut(win)
    pk = cq.Workplane("XY").box(86.6, 3.4, 86.6).translate((50, -1.7, 50))
    z = z.cut(pk)
    for x, zz in [(3.35, 3.35), (S - 3.35, 3.35), (3.35, S - 3.35), (S - 3.35, S - 3.35)]:
        pl = cq.Plane(origin=(x, 0, zz), xDir=(1, 0, 0), normal=(0, 1, 0))
        z = z.cut(cq.Workplane(pl).circle(MAG_D_CORNER / 2).extrude(-2.1))
    return z


def coupon(depth, label):
    W, T = 34.0, 4.0
    c = cq.Workplane("XY").box(W, W, T).translate((0, 0, T / 2))
    for x in (-8, 8):
        for y in (-8, 8):
            c = c.cut(pocket_tool((x, y, T), (0, 0, 1), (1, 0, 0), depth))
    c = c.cut(text_tool((0, -14, T), (0, 0, 1), (1, 0, 0), label, 4))
    return c


if __name__ == "__main__":
    out = {
        "cube_body.stl": body(False),
        "cube_body_power.stl": body(True),
        "bezel.stl": bezel(),
    }
    for d in (1.3, 1.4, 1.5):
        out[f"test_coupon_PROUD_{d}.stl"] = coupon(d, f"P{d}")
    for d in (1.7, 1.8, 1.9):
        out[f"test_coupon_RECESS_{d}.stl"] = coupon(d, f"R{d}")
    import os
    os.makedirs("stl", exist_ok=True)
    for name, part in out.items():
        cq.exporters.export(part, f"stl/{name}", tolerance=0.02, angularTolerance=0.1)
        print("wrote", name)
