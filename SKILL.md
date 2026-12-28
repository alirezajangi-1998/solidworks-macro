---
name: solidworks-macro
description: Generate, repair, optimize, and validate concise SolidWorks VBA macro code (default importable .bas; inline VBA or .swb only on explicit request) for editable engineering models, Part, Assembly, Drawing, Sketch, Sheet Metal, Weldments, Surface, Mold, configurations, manufacturing outputs, automation, Simulation FEA, Flow Simulation CFD, Motion, and other version-supported SolidWorks API/add-ins. Use for SolidWorks macros, API requests, CAD design automation, macro errors, or parametric and reusable design workflows.
---

# SolidWorks Macro

**Author:** alirezajangi-1998 (GitHub)

**Version:** 1.1

## Output contract (strict, low-token mode)

- Deliver ONE importable, downloadable VBA standard-module `.bas` file by default, even for a request phrased only as "macro", "VBA", or "کد ماکرو". Do not generate SWB unless the user explicitly requests SWB. If the user asks for inline/direct code ("کد مستقیم", "کد را همینجا بده"), give one complete VBA code block only, without an extra file or module Attribute header. Honor any explicit requested format. Do not output both file and code, multiple formats, ZIP, pictures, STEP files, native CAD files, reports, or lengthy descriptions unless separately requested. A file is not inherently cheaper than identical inline source; actual savings come from generating less unique code and not duplicating it in chat.
- BAS is a standard VBA module, imported in a new/existing SolidWorks VBA macro project through VBA Editor > File > Import File. Include a valid `Attribute VB_Name = "SolidWorksMacro"` at the top, then `Option Explicit`, ASCII CRLF, no BOM or Markdown; avoid duplicate main entry points. Do not claim BAS is directly runnable from Tools > Macro > Run. If SWB explicitly requested, output ASCII CRLF without Attribute headers. SWP needs native SolidWorks/VBA project tooling; never fake it by renaming text.
- For multiple related parts, use one module with a public `Sub main()`, parameter tables, reusable helpers, shared primitives and a batch builder that creates separately editable native SLDPRT/SLDASM files when specified. Generate modular separate files only if specifically requested or technically essential. Do not duplicate helpers per part. Preserve separate CAD parts when required; one macro does NOT mean one multibody part. For repeat geometry, use native patterns or loops. Only include actually called helper functions; avoid giant boilerplate, redundant logging, cosmetic dialogs, previews, sample images and repeat generation of unchanged geometry.
- Default to SolidWorks 2022 (user sample baseline), honor user's version/SP. Ask only for consequential missing geometry, environment, license, or analysis inputs. Avoid silently guessing critical dimensions. Mark reversible concept assumptions. Keep mm input, API lengths in metres, angles in radians, and explicit study units; use `MM = 0.001`, separate any geometric scaling.
- Prefer late binding (`As Object`) and named locally declared enum constants, unless trusted typed APIs or add-ins require stated library references. Include required prerequisites only, not a long tutorial.

## Workflow

1. Identify requested format, document type, design level (concept preview vs production/editable model), target revision, functional geometry/interfaces, and acceptance checks. If adding a mechanism, clarify which interfaces/parts may change; preserve unapproved existing parts and constraints. For uncertain critical measurements, request one concise set of inputs before coding; don't silently change the approved design. Load only relevant reference.
2. Read matching official SOLIDWORKS API Help for actual version: verify interface, exact overload, argument order/types, enums, selections/marks, return values, availability, and examples. Do not invent API names or use another version's undocumented signature. Use installed Object Browser/type library if available. If verification is unavailable, label the affected code unverified; ask for documentation if essential.
3. Plan parameter dependencies before creating geometry. Define functional datum/reference planes and axes, master dimensions, relations, patterns, features, and mates. Build sketches with intentional driving dimensions and constraints rather than relying on coordinates or post-hoc autodimensioning. Name sketches, features, components, and controls meaningfully.
4. Create only the task-specific source. Reuse `scripts/compose.py` and relevant snippets in `assets/` (see references/core.md), one shared implementation per batch. Only include called helpers, data-driven repeated parts, avoid needless source expansion. Prefer native history/features and respect original data; do not overwrite files by default.
5. Before delivery, check code against a concise acceptance list: correct type and number of output parts, intended shapes/positions, units, nominal dimensions, critical fits/clearances/holes, correct reference axis, interference or obvious impossible geometry, and actual editable driving dimensions. Do not mistake visually plausible geometry or fixed components for approved design. Validate static code, references, selections, parameter values, returns and stage-specific errors. If SolidWorks is available, compile and run in a fresh copy, verify model/analysis and change a representative driving parameter then rebuild and check downstream features, return to original value as appropriate. If unavailable, explicitly label static-only validation; never claim a successful compile/run.
6. Return only the requested file or code and at most a short note of prerequisites, material assumptions and validation state. If follow-up reports a problem, inspect the existing source and precise error or geometry discrepancy: patch the smallest relevant function/parameter, preserve verified code, deliver only the revised artifact, and re-check affected geometry. Do not redo the whole project or duplicate unchanged code.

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

Use `python3 scripts/compose.py body.vba --output name.bas` to produce the default importable BAS with only referenced helpers and their dependencies. For explicit inline code use the raw source mode (no output path or Attribute header); explicit SWB uses `--output name.swb`. Use `python3 scripts/compose.py --check name.bas` before delivery. These are static format/entry-point checks, not a VBA compiler or CAD solver.
