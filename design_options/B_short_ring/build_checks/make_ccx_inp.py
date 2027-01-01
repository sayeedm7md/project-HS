#!/usr/bin/env python3
# Create CalculiX input file for leg tube buckling analysis
# Reads leg_tube.inp (Gmsh output), filters C3D4 elements, adds analysis cards

import re

# Read the Gmsh .inp file
with open("leg_tube.inp", "r") as f:
    content = f.read()

lines = content.split("\n")

# Find node section
node_start = None
node_end = None
for i, line in enumerate(lines):
    if line.strip() == "*NODE":
        node_start = i
    elif node_start is not None and line.strip().startswith("*") and i > node_start:
        node_end = i
        break

# Find C3D4 element section (Volume1)
c3d4_start = None
c3d4_end = None
for i, line in enumerate(lines):
    if "type=C3D4" in line:
        c3d4_start = i
    elif c3d4_start is not None and line.strip().startswith("*") and i > c3d4_start:
        c3d4_end = i
        break

if c3d4_end is None:
    c3d4_end = len(lines)

print(f"Nodes: lines {node_start}-{node_end}")
print(f"C3D4 elements: lines {c3d4_start}-{c3d4_end}")

# Parse nodes: find bottom (z=0) and top (z=400)
bottom_nodes = []
top_nodes = []
for i in range(node_start + 1, node_end):
    line = lines[i].strip()
    if not line or line.startswith("*"):
        continue
    parts = line.split(",")
    if len(parts) >= 4:
        node_id = int(parts[0].strip())
        z = float(parts[3].strip())
        if abs(z) < 0.01:
            bottom_nodes.append(node_id)
        elif abs(z - 400.0) < 0.01:
            top_nodes.append(node_id)

print(f"Bottom nodes: {len(bottom_nodes)}")
print(f"Top nodes: {len(top_nodes)}")

# Parse C3D4 elements
c3d4_elements = []
for i in range(c3d4_start + 1, c3d4_end):
    line = lines[i].strip()
    if not line or line.startswith("*"):
        continue
    parts = line.split(",")
    if len(parts) >= 5:
        elem_id = int(parts[0].strip())
        nodes = [int(p.strip()) for p in parts[1:5]]
        c3d4_elements.append((elem_id, nodes))

print(f"C3D4 elements: {len(c3d4_elements)}")

# Write complete CalculiX input file
with open("leg_buckle.inp", "w") as f:
    f.write("*Heading\n")
    f.write(" Drone B leg tube buckling analysis - 14/12mm carbon tube\n")
    f.write("\n")
    
    # Node section
    f.write("*NODE\n")
    for i in range(node_start + 1, node_end):
        line = lines[i].strip()
        if line and not line.startswith("*"):
            f.write(line + "\n")
    f.write("\n")
    
    # Element section (C3D4 only)
    f.write("*ELEMENT, TYPE=C3D4, ELSET=VolTube\n")
    for elem_id, nodes in c3d4_elements:
        f.write(f"{elem_id}, {nodes[0]}, {nodes[1]}, {nodes[2]}, {nodes[3]}\n")
    f.write("\n")
    
    # Node sets for boundary conditions
    f.write("*NSET, NSET=FixBottom\n")
    for i in range(0, len(bottom_nodes), 16):
        chunk = bottom_nodes[i:i+16]
        f.write(", ".join(str(n) for n in chunk) + "\n")
    f.write("\n")
    
    f.write("*NSET, NSET=LoadTop\n")
    for i in range(0, len(top_nodes), 16):
        chunk = top_nodes[i:i+16]
        f.write(", ".join(str(n) for n in chunk) + "\n")
    f.write("\n")
    
    # Element set
    f.write("*ELSET, ELSET=VolTube\n")
    elem_ids = [str(e[0]) for e in c3d4_elements]
    for i in range(0, len(elem_ids), 16):
        chunk = elem_ids[i:i+16]
        f.write(", ".join(chunk) + "\n")
    f.write("\n")
    
    # Material: carbon fiber composite
    f.write("*MATERIAL, NAME=CarbonTube\n")
    f.write("*ELASTIC\n")
    f.write("64000.0, 0.3\n")  # E = 64 GPa = 64000 MPa, nu = 0.3
    f.write("*DENSITY\n")
    f.write("1.6e-9\n")  # 1600 kg/m^3 = 1.6e-9 g/mm^3
    f.write("\n")
    
    # Section
    f.write("*SOLID SECTION, ELSET=VolTube, MATERIAL=CarbonTube\n")
    f.write("\n")
    
    # Boundary conditions: bottom fully fixed, top laterally restrained (pinned)
    f.write("*BOUNDARY\n")
    f.write("FixBottom, 1, 3\n")  # UZ fixed at bottom
    f.write("FixBottom, 1, 2\n")  # UY fixed at bottom
    f.write("FixBottom, 1, 1\n")  # UX fixed at bottom
    f.write("LoadTop, 1, 1\n")  # UX fixed at top (no lateral movement)
    f.write("LoadTop, 1, 2\n")  # UY fixed at top (no lateral movement)
    f.write("\n")
    
    # Load: axial compression in Z direction on top nodes
    # Total load: 1269.55 N at 4.25 kg mass (landing case)
    load_per_node = 1269.55 / len(top_nodes)
    
    # Step 1: Static analysis to establish stress state
    f.write("*STEP\n")
    f.write("*STATIC\n")
    f.write("*CLOAD\n")
    for node_id in top_nodes:
        f.write(f"{node_id}, 3, {-load_per_node:.4f}\n")  # Negative Z = compression
    f.write("*NODE FILE\n")
    f.write("U\n")
    f.write("*EL FILE\n")
    f.write("S\n")
    f.write("*END STEP\n")
    
    # Step 2: Buckling analysis
    f.write("*STEP\n")
    f.write("*BUCKLE\n")
    f.write("10\n")  # Request 10 buckling modes
    f.write("\n")
    f.write("*NODE FILE\n")
    f.write("U\n")
    f.write("*EL FILE\n")
    f.write("S\n")
    f.write("*END STEP\n")

print("leg_buckle.inp written successfully")
print(f"Bottom nodes: {len(bottom_nodes)}, Top nodes: {len(top_nodes)}")
print(f"Load per node: {load_per_node:.4f} N in Z direction")
print(f"Total load: {load_per_node * len(top_nodes):.1f} N")
