"""Generic design iteration loop: config -> CAD -> checks -> simulation -> constraints -> report -> LOG.

One YAML file per iteration (designs/<part>/<id>.yaml). Each part type is a plugin in
workflow/parts/ that knows how to build, measure, predict and simulate itself. The runner
does everything else the same way for every part.

Every number written by the loop carries a `kind` so the report never mixes them up:
  input_illustrative  placeholder value typed into a config, not measured
  input_measured      a value measured on real hardware (scale, caliper, test stand)
  analytic            computed from a closed-form equation (the "expected" value)
  cad                 measured on the generated CAD model
  cad_external        measured in another CAD tool (e.g. SolidWorks mass properties)
  simulation          output of a numerical model (XFOIL, NeuralFoil, our sims)
"""
KINDS = ("input_illustrative", "input_measured", "analytic", "cad", "cad_external", "simulation")
