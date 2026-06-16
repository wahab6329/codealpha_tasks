# CodeAlpha Task 1 - Parametric Connecting Rod Model
# Units: mm. Run inside FreeCAD: Macro > Macros > Execute.
import FreeCAD, Part
from FreeCAD import Vector
doc = FreeCAD.newDocument("CodeAlpha_Connecting_Rod")
thickness = 12
L = 150
big_outer = Part.makeCylinder(26, thickness, Vector(0,0,-thickness/2))
small_outer = Part.makeCylinder(15, thickness, Vector(L,0,-thickness/2))
shank = Part.makeBox(L, 20, thickness, Vector(0,-10,-thickness/2))
inner_big = Part.makeCylinder(16, thickness+2, Vector(0,0,-thickness/2-1))
inner_small = Part.makeCylinder(8, thickness+2, Vector(L,0,-thickness/2-1))
rod = big_outer.fuse(small_outer).fuse(shank).cut(inner_big).cut(inner_small)
Part.show(rod)
obj = doc.Objects[-1]
obj.Label = "AISI_1045_Connecting_Rod"
doc.recompute()
print("Connecting rod generated. Export as STEP/STL from File > Export if required.")
