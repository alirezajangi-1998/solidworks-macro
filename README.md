# SolidWorks Macro

**Author:** [alirezajangi-1998](https://github.com/alirezajangi-1998)  
**Version:** 1.2

An agent skill for generating and debugging concise, editable, parametric SOLIDWORKS VBA and SWBasic macros. It prioritizes native feature history, driving dimensions, geometric constraints, verified API signatures and rebuild checks.

## Scope

- Part, sketch and 3D sketch, sheet metal, weldments, surfaces and mold tools
- Assembly, mates, mechanisms, routing, drawing, BOM, GD&T and configurations
- Simulation (FEA), Flow Simulation (CFD) and Motion Analysis where supported by the installed, licensed API
- Manufacturing outputs, batch automation, export and VBA debugging

## What's new in v1.2

- Generate a native editable SLDPRT and separate STEP export per distinct physical part by default; STL only when explicitly requested.
- Generate a native SLDASM for multi-part designs with real functional mates, verified references and intended degrees of freedom.
- The compact BAS generates these CAD files when run in SOLIDWORKS; they are not claimed to exist or be validated before execution.

## v1.1 efficiency improvements

- Default output: one importable `.bas` file. Inline VBA or SWB only when explicitly requested.
- Batch related parts using shared helpers and parameter-driven builders rather than duplicated standalone macros.
- Avoid unsolicited previews, ZIP packages, alternate formats and repeated code in chat.
- Verify actual design intent and preserve approved geometry; patch only the relevant code when troubleshooting.

## Usage

Use the `SKILL.md` file as the skill entry point with the accompanying `references/`, `assets/`, `scripts/` and `agents/` directories. Invoke `solidworks-macro` in a compatible skill-enabled agent and specify your SOLIDWORKS version and engineering requirements.

Import the `.bas` using the SolidWorks VBA Editor: **File > Import File** in an existing or new macro project. Run `main` from that project. A BAS is not directly runnable through the normal Macro Run dialog.

For source assembly and static BAS format checking (Python 3):

```sh
python3 scripts/compose.py body.vba --output name.bas
python3 scripts/compose.py --check name.bas
```

The composer automatically includes only called bundled helpers and their dependencies. It performs static format and entry-point checks, not a SOLIDWORKS compile, model rebuild or solver run. Validate generated macros in your own licensed SOLIDWORKS environment; add-in capabilities vary by release and license.

The repository includes the reusable skill only, not the private CAD projects used while developing its workflow.
