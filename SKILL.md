---
name: solidworks-macro
description: Generate, repair, optimize, and validate concise SolidWorks VBA/SWBasic macro code (.swb, .bas, or source for .swp) for editable engineering models, Part, Assembly, Drawing, Sketch, Sheet Metal, Weldments, Surface, Mold, configurations, manufacturing outputs, automation, Simulation FEA, Flow Simulation CFD, Motion, and other version-supported SolidWorks API/add-ins. Use for SolidWorks macros, API requests, CAD design automation, macro errors, or parametric and reusable design workflows.
---

# SolidWorks Macro

**Author:** alirezajangi-1998 (GitHub)

## Output contract

- Default to a complete standalone VBA standard module, one code block, no lengthy explanation. Return a file only when requested or clearly more practical for long/multiple macros. Write actual ASCII CRLF text for .swb; do not rename a binary .swp or .bas export blindly. A native .swp is a VBA project, not text: only claim to create it with SolidWorks/VBA tooling. SWB may be converted to SWP when run/edited.
- Default to SolidWorks 2022 (verified sample baseline), but honor the user's version/service pack. Ask only for consequential missing geometry, environment, license, or analysis inputs. Avoid silently guessing critical dimensions. Use local draft assumptions for reversible noncritical details, clearly marked.
- Use millimetres at the input boundary, SI metres for length API calls, radians for angles, and the documented units for every study/result. Use `MM = 0.001`; keep scale separate. Use named dimensional parameters, not unexplained numeric coordinates.
- Prefer late binding (`As Object`) in standalone SWB to avoid missing type libraries, and named locally declared enum constants. For typed objects or add-in-specific APIs, explicitly state required References, license, and version; use a real supported SWP workflow or verified late binding instead of claiming reference-free SWB compatibility.

## Workflow

1. Identify document type, intended operations, editable design intent and acceptance checks. Select only the relevant reference below; avoid loading irrelevant examples.
2. Read matching official SOLIDWORKS API Help for actual version: verify interface, exact overload, argument order/types, enums, selections/marks, return values, availability, and examples. Do not invent API names or use another version's undocumented signature. Use installed Object Browser/type library if available. If verification is unavailable, label the affected code unverified; ask for documentation if essential.
3. Plan parameter dependencies before creating geometry. Define functional datum/reference planes and axes, master dimensions, relations, patterns, features, and mates. Build sketches with intentional driving dimensions and constraints rather than relying on coordinates or post-hoc autodimensioning. Name sketches, features, components, and controls meaningfully.
4. Build small reusable helpers. For repeated standard checks use `scripts/compose.py` and the optional snippets in `assets/` (see references/core.md). Prefer native history/features rather than imported dumb solids, unless explicitly requested. Preserve existing data; do not overwrite files by default.
5. Validate static code, references, selection contexts, parameter values, returns, and stage-specific error behavior. If SolidWorks is available, compile and run in a fresh copy, verify model/analysis and change a representative driving parameter then rebuild and check downstream features, return to original value as appropriate. If unavailable, explicitly label static-only validation; never claim a successful compile/run.
6. Return only the requested code or file and essential prerequisites/limitations. For debugging, ask for exact error number/text, highlighted line, version/SP, and current macro; isolate the minimal fix, do not rewrite working geometry unnecessarily.

## Parametric acceptance gates

- Every intended solid-making sketch: meaningful driving length/angle/radius/diameter/location dimensions and intentional geometric relations; verify `GetConstrainedStatus = 3` after solving. Do not accept 4/5/6 or silent under-definition. If intentional flexibility is requested, state exactly which degrees of freedom are retained.
- Fix only an explicitly intentional datum/axis/reference, not functional profile entities to fake Fully Defined. Automatically generated baseline dimensions are a last-mile tool only, not a substitute for functional design intent. Check native dimension state equals 2 (driving) for every control; reference dimensions can be used for measurement only.
- Restore sketch and application preferences even on failure. Check all required selections, object returns and API status/error codes. Run rebuild and inspect feature/mate errors; verify solids, intended dimensions, counts, flat pattern or study outputs as applicable. Do not save an invalid part as success.
- Build real native mates and intended DOF (fixed base only by default); do not fix all components just to hide mate failures.
- For analysis, require physical inputs, validated model/material, loads, mesh and boundary conditions; never fabricate numerical results or conflate a created study with a solved validated analysis.

## Route by topic

- Read [core.md](references/core.md) for format, COM/VBA, error handling, unit conversions, common helpers, validation and troubleshooting.
- Read [modeling.md](references/modeling.md) for sketches, Part, 3D Sketch, sheet metal, weldments, surfaces, molds, plastics, configurations and design tables.
- Read [assembly-drawing.md](references/assembly-drawing.md) for mates, mechanisms, assembly patterns, routing, drawings, BOM, GD&T, dimensions and documentation.
- Read [analysis.md](references/analysis.md) for FEA, Flow Simulation, Motion, other analysis/add-ins, version/license and API verification.
- Read [automation.md](references/automation.md) for editing, manufacturing, properties, exports, batch operations and advanced integrations.
- Read [source-lessons.md](references/source-lessons.md) only when learning from validated example patterns and lessons from previous macro failures.

Use `python3 scripts/compose.py body.bas --helpers core,dimensions --output name.swb` to assemble a module from task-specific code and reusable snippets without re-generating boilerplate. Use `python3 scripts/compose.py --check name.swb` for format/entry-point checks. These checks are not a VBA compiler or CAD solver.
