// Drone B leg tube - Gmsh geometry (built-in kernel)
// Easy Composites CFT-WF-14-12-1, 14/12 mm OD/ID carbon tube, 400 mm long

// Parameters
od = 14.0;      // outer diameter (mm)
id = 12.0;      // inner diameter (mm)
L = 400.0;      // length (mm)

// Points for outer circle cross-section
Point(1) = {0, 0, 0};
Point(2) = {od/2, 0, 0};
Point(3) = {0, od/2, 0};
Point(4) = {-od/2, 0, 0};
Point(5) = {0, -od/2, 0};

// Lines for outer circle
Circle(1) = {2, 1, 3};
Circle(2) = {3, 1, 4};
Circle(3) = {4, 1, 5};
Circle(4) = {5, 1, 2};

// Points for inner circle cross-section
Point(6) = {id/2, 0, 0};
Point(7) = {0, id/2, 0};
Point(8) = {-id/2, 0, 0};
Point(9) = {0, -id/2, 0};

// Lines for inner circle
Circle(5) = {6, 1, 7};
Circle(6) = {7, 1, 8};
Circle(7) = {8, 1, 9};
Circle(8) = {9, 1, 6};

// Line loops
Line Loop(1) = {1, 2, 3, 4};  // outer
Line Loop(2) = {5, 6, 7, 8};  // inner

// Plane surfaces (annulus cross-section)
Plane Surface(1) = {1, 2};  // outer boundary with inner hole

// Extrude along Z to create tube volume
Extrude {0, 0, L} {
  Surface{1};
}

// Physical groups
Physical Volume("tube") = {3};

// Mesh settings
Mesh.CharacteristicLengthMin = 2.0;
Mesh.CharacteristicLengthMax = 4.0;
Mesh.Algorithm = 6;

// Save mesh
Mesh.Format = 2;
