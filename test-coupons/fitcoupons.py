import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "v2", "cad"))  # pocket shapes live in model.py
import cadquery as cq, model
os.makedirs("stl_fit", exist_ok=True)
W, T = 34.0, 4.0
for d in (5.0, 5.1, 5.2, 5.3):
    model.MAG_D = d
    c = cq.Workplane("XY").box(W, W, T).translate((0, 0, T/2))
    # left column: proud depth 1.4, right column: recess depth 1.8
    for x, dep in ((-8, 1.4), (8, 1.8)):
        for y in (-8, 8):
            c = c.cut(model.pocket_tool((x, y, T), (0, 0, 1), (1, 0, 0), dep))
    c = c.cut(model.text_tool((0, -14, T), (0, 0, 1), (1, 0, 0), f"D{d}", 4))
    c = c.cut(model.text_tool((-8, 14, T), (0, 0, 1), (1, 0, 0), "P", 3))
    c = c.cut(model.text_tool((8, 14, T), (0, 0, 1), (1, 0, 0), "R", 3))
    n = f"stl_fit/fit_coupon_D{d}_STL.stl"
    cq.exporters.export(c, n, tolerance=0.02, angularTolerance=0.1); print(n)
