# SolidWorks Macro

**Author:** [alirezajangi-1998](https://github.com/alirezajangi-1998)  
**Version:** 1.0

An agent skill for generating and debugging concise, editable, parametric SOLIDWORKS VBA and SWBasic macros. It prioritizes native feature history, driving dimensions, geometric constraints, verified API signatures and rebuild checks.

## Scope

- Part, sketch and 3D sketch, sheet metal, weldments, surfaces and mold tools
- Assembly, mates, mechanisms, routing, drawing, BOM, GD&T and configurations
- Simulation (FEA), Flow Simulation (CFD) and Motion Analysis where supported by the installed, licensed API
- Manufacturing outputs, batch automation, export and VBA debugging

## Usage

Use the `SKILL.md` file as the skill entry point with the accompanying `references/`, `assets/`, `scripts/` and `agents/` directories. Invoke `solidworks-macro` in a compatible skill-enabled agent and specify your SOLIDWORKS version and engineering requirements.

For source assembly and static SWB format checking (Python 3):

```sh
python3 scripts/compose.py body.bas --helpers core,dimensions,save --output name.swb
python3 scripts/compose.py --check name.swb
```

The composer performs static format and entry-point checks, not a SOLIDWORKS compile, model rebuild or solver run. Validate generated macros in your own licensed SOLIDWORKS environment; add-in capabilities vary by release and license.

The repository includes the reusable skill only, not the private CAD projects used while developing its workflow.
