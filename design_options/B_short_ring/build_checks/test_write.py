import gmsh
gmsh.initialize()
gmsh.model.add("test")
gmsh.model.occ.addBox(0, 0, 0, 1, 1, 1)
gmsh.model.occ.synchronize()
gmsh.model.mesh.generate(3)
try:
    gmsh.write("test.inp")
    print("inp written via gmsh.write")
except Exception as e:
    print(f"gmsh.write failed: {e}")
try:
    gmsh.model.mesh.write("test2.inp")
    print("model.mesh.write worked")
except Exception as e:
    print(f"model.mesh.write failed: {e}")
gmsh.finalize()
