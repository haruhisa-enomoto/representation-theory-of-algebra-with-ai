# Interactive viewer for the rational ARC algebra and witness

Date: 2026-10-10T23:57:09+09:00
Agent: OpenAI coding agent
Scope: presentation of the existing certified lists; no new mathematical claim, Ext calculation, or proof audit

## Open the viewer

Open **[arc-counterexample-viewer.html](arc-counterexample-viewer.html)** in a
modern browser. The HTML is self-contained: it works directly from disk,
offline, without a server, external fonts, JavaScript packages, or CDN.
It embeds all eight vertices, all 43 arrows, all 106 defining relations,
and all 439 nonzero rational entries of the witness matrices.

The viewer assumes familiarity with quivers and vector spaces. It supplies
the field, path convention, module handedness, bases, and evidence status
in its interface. Nothing needs to be reconstructed from the research ledger.

## Things to try

- **Choose a theme.** The header offers Light, Dark, and System. System is the
  default and follows live operating-system preference changes. Explicit
  choices are remembered locally when the browser permits local storage.
  Quiver colors, arrowheads, matrices, and downloaded SVGs follow the theme;
  mathematical data and the current selection/layout do not change.
- **Drag the vertices.** Drag the background to pan; scroll or use the buttons
  to zoom. “Fit view” frames the current positions; “Reset layout” restores
  the starting arrangement. Focused vertices also move with the arrow keys.
- **Switch between the algebra and its witness.** The algebra view shows the
  original quiver arrows. The witness view shows the opposite directions,
  namely the actual left-module maps, and labels each vertex by its dimension.
  Zero-dimensional spaces remain visible. “Nonzero actions only” suppresses
  the 25 zero arrow maps without deleting vertices from the algebra.
- **Select an arrow.** Its inspector shows the original endpoints, the
  left-action direction, matrix shape, a sign-colored matrix, and a complete
  sparse table of exact entries. Hover over cells for coefficients. Click a
  column, or choose its index, to see the image of that basis vector.
- **Inspect a relation.** Search by an arrow name, endpoint, or displayed
  relation number. The inspector shows the full polynomial, highlights its
  arrows, and applies every weighted term to a chosen basis vector using
  exact rational arithmetic. Long expressions and term lists scroll rather
  than being truncated.
- **Take the three-stop tour.** Start with the unit-column connecting map b15,
  watch `2*l0*l1 + l1*l0` cancel on a basis vector, then inspect the fractional
  entries of the loop l0. “Overview” clears the highlighting and summarizes
  the two layers and the five nonzero connecting actions.
- **Save what you see.** Download the current diagram as SVG, or export all
  exact embedded data as JSON. Layout changes are temporary and do not alter
  mathematical data. The page also adapts to narrow screens.

The relative links in “Evidence & conventions” open the adjacent repository
records. Those links need the corresponding files beside the HTML; the
interactive viewer itself does not.

## Direction and evidence safeguards

An algebra arrow a:s->t acts on the left module as Z_t->Z_s. The viewer
explicitly distinguishes these directions rather than silently displaying a
right module. Matrices act on columns, sparse indices start at one, and paths
multiply in traversal order. Thus a*b acts by first applying b to a vector,
then a. The displayed basis is exactly the basis of the published matrix list.

The algebra and module finite certificates are unchanged. The identification
with the construction, indecomposability, and all-degree ARC argument retain
proved/agent status: not independently audited or owner-checked. The viewer
is not an Ext calculator. Its rational vector illustrations are presentation
arithmetic on supplied matrices, not a substitute for the QPA certificate.

## Sources and regeneration

The builder reads only these two tracked sources:

- [The expanded bound quiver](arc-expanded-bound-quiver.md).
- [The expanded witness matrices](arc-expanded-witness.md).

Their SHA-256 fingerprints are embedded in the viewer and in its JSON export.
The construction and scope are explained in the
[algebra certificate](arc-explicit-presentation.md),
[witness certificate](arc-explicit-witness.md), and
[relation-minimality record](arc-relation-minimality.md).

Source files:

- [`build_arc_counterexample_viewer.py`](../../experiments/auslander-reiten-counterexample/build_arc_counterexample_viewer.py).
- [`arc-viewer/page.html`](../../experiments/auslander-reiten-counterexample/arc-viewer/page.html).
- [`arc-viewer/style.css`](../../experiments/auslander-reiten-counterexample/arc-viewer/style.css).
- [`arc-viewer/app.js`](../../experiments/auslander-reiten-counterexample/arc-viewer/app.js).

Regenerate or check the deterministic HTML from the repository root:

```bash
uv run python experiments/auslander-reiten-counterexample/build_arc_counterexample_viewer.py
uv run python experiments/auslander-reiten-counterexample/build_arc_counterexample_viewer.py --check
```

The builder checks unique arrow names, all path incidences, uniform relation
endpoints, the 31/31/44 relation partition, all matrix shapes, unique sparse
indices, exact rational coefficients, and the expected dimensions and counts.
It does not import QPA or require any ignored `data/` artifacts.

## UI checks

The [browser check](../../experiments/auslander-reiten-counterexample/check_arc_counterexample_viewer.py)
passed in Chromium from a `file://` URL, with **no page errors and no network
requests**. It exercised real pointer dragging, keyboard movement, zoom/reset,
the two arrow orientations, filters, zero spaces, matrix-column selection,
relation inspection, SVG/JSON exports, and the evidence dialog. Theme checks
covered both palettes, persistence on reload, live system changes, explicit
preference precedence, and themed SVG exports. Both themes passed at a
390-pixel viewport without horizontal page overflow. Desktop, relation, and
phone-width screenshots were inspected.

As an arithmetic-display regression test, the browser also replayed all 930
available target-basis vectors across the 106 relations and obtained zero.
This tests the viewer against the already-certified matrix data; it does not
upgrade any mathematical evidence status.

With an installed Chromium browser, rerun:

```bash
uv run --with playwright python experiments/auslander-reiten-counterexample/check_arc_counterexample_viewer.py
```

Use `--browser /path/to/chromium` if the browser is not in the usual Playwright
cache. Playwright is only a testing dependency, not a viewer dependency.
Screenshots and test downloads are disposable files under
`.research-scratch/auslander-reiten-counterexample/viewer/`.
No `data/` files were produced by this presentation task.
