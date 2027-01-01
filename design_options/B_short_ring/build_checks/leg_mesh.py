#!/usr/bin/env python3
# Drone B leg tube mesh generation using Gmsh Python API (built-in kernel)
# Easy Composites CFT-WF-14-12-1 carbon tube, 14/12 mm OD/ID, 400 mm long

import gmsh
import sys

gmsh.initialize(sys.argv)
gmsh.model.add("leg_tube")

# Parameters
od = 14.0      # outer diameter (mm)
id = 12.0      # inner diameter (mm)
L = 400.0      # length (mm)
lc = 1.5       # characteristic length (mm)

# Use default kernel

# Create points for annulus cross-section
p1 = gmsh.model.geo.addPoint(0, 0, 0, lc)
p2 = gmsh.model.geo.addPoint(od/2, 0, 0, lc)
p3 = gmsh.model.geo.addPoint(0, od/2, 0, lc)
p4 = gmsh.model.geo.addPoint(-od/2, 0, 0, lc)
p5 = gmsh.model.geo.addPoint(0, -od/2, 0, lc)

p6 = gmsh.model.geo.addPoint(id/2, 0, 0, lc)
p7 = gmsh.model.geo.addPoint(0, id/2, 0, lc)
p8 = gmsh.model.geo.addPoint(-id/2, 0, 0, lc)
p9 = gmsh.model.geo.addPoint(0, -id/2, 0, lc)

# Outer circle lines
l1 = gmsh.model.geo.addCircleArc(p2, p1, p3)
l2 = gmsh.model.geo.addCircleArc(p3, p1, p4)
l3 = gmsh.model.geo.addCircleArc(p4, p1, p5)
l4 = gmsh.model.geo.addCircleArc(p5, p1, p2)

# Inner circle lines
l5 = gmsh.model.geo.addCircleArc(p6, p1, p7)
l6 = gmsh.model.geo.addCircleArc(p7, p1, p8)
l7 = gmsh.model.geo.addCircleArc(p8, p1, p9)
l8 = gmsh.model.geo.addCircleArc(p9, p1, p6)

# Line loops
ll_outer = gmsh.model.geo.addCurveLoop([l1, l2, l3, l4])
ll_inner = gmsh.model.geo.addCurveLoop([l5, l6, l7, l8])

# Plane surface (annulus)
surf = gmsh.model.geo.addPlaneSurface([ll_outer, ll_inner])

# Extrude along Z
gmsh.model.geo.extrude([(2, surf)], 0, 0, L)

gmsh.model.geo.synchronize()

# Find all volumes and surfaces
volumes = gmsh.model.getEntities(3)
surfaces = gmsh.model.getEntities(2)
print("Volumes:", volumes)
print("Surfaces:", surfaces)

tube_vol = volumes[0][1] if volumes else None

# Classify surfaces by bounding box z-center
top_surf = None
bot_surf = None
side_surfs = []
top_z = -1e9
bot_z = 1e9

for dim, tag in surfaces:
    bb = gmsh.model.getBoundingBox(dim, tag)
    cz = (bb[4] + bb[5]) / 2
    if cz > L / 2 + 0.5:
        top_surf = tag
        top_z = cz
    elif cz < 0.5:
        bot_surf = tag
        bot_z = cz
    else:
        side_surfs.append(tag)

print(f"Tube volume: {tube_vol}")
print(f"Bottom surface: {bot_surf}, Top surface: {top_surf}")
print(f"Side surfaces: {side_surfs}")

# Physical groups
if tube_vol:
    gmsh.model.addPhysicalGroup(3, [tube_vol], 1)
    gmsh.model.setPhysicalName(3, 1, "tube")
if bot_surf is not None:
    gmsh.model.addPhysicalGroup(2, [bot_surf], 10)
    gmsh.model.setPhysicalName(2, 10, "bottom")
if top_surf is not None:
    gmsh.model.addPhysicalGroup(2, [top_surf], 11)
    gmsh.model.setPhysicalName(2, 11, "top")
if side_surfs:
    gmsh.model.addPhysicalGroup(2, side_surfs, 12)
    gmsh.model.setPhysicalName(2, 12, "side")

# Generate 3D mesh
gmsh.model.mesh.generate(3)

# Save mesh
try:
    gmsh.write("leg_tube.msh")
    print("Mesh saved: leg_tube.msh")
except Exception as e:
    print(f"gmsh.write(msh) failed: {e}")

# Save in CalculiX/Abaqus format
try:
    gmsh.write("leg_tube.inp")
    print("CalculiX/Abaqus format saved: leg_tube.inp")
except Exception as e:
    print(f"Could not save CalculiX format: {e}")

# Get mesh stats
node_tags, _, _ = gmsh.model.mesh.getNodes()
elem_tags, elem_types, elem_node_tags = gmsh.model.mesh.getElements()
total_elems = sum(len(t) for t in elem_node_tags)
print(f"Nodes: {len(node_tags)}, Elements: {total_elems}")

gmsh.finalize()
