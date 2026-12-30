# Interactive HTML presentation of the rank-four classification

Date: 2026-09-06T14:03:11+09:00
Agent: Codex
Artifact: [rank-four-explorer.html](rank-four-explorer.html)

Open the HTML file directly in a browser. Its data, styling, and application code are embedded;
no server is required. LaTeX mathematics is rendered by MathJax 3.2.2 loaded
from the jsDelivr CDN, so math rendering requires an internet connection. It presents the existing computation-assisted result at
`proved/agent` level, without changing the evidence status. The solver's
UNSAT conclusions remain an explicitly stated dependency.

## Contents and conventions

The presentation includes the theorem's scope and equivalence convention,
the simplified classification route and completeness lemma, a searchable
catalog of all 395 classes, and three starting examples. Each class has:

- its explicit algebra expression and the relevant bound-quiver presentations;
- four rotatable rank-three coordinate-corner views, matched to the source
  classification in Paper III;
- a selectable mutation graph and the exact primitive ray table;
- selection of a maximal cone, its four adjacent mutations and exchange
  relations, and the supplied string witnesses for connected realizations;
- a downloadable record with the exact coordinates, algebra expression,
  ambient presentations, and available witnesses.

Views use the realizing algebra's projective coordinates. The builder and
browser invert the catalog map `w_i=s v_(p_i)` before displaying rays.
Vertices and arrows in the interface are numbered from one. Downloaded JSON
retains the original zero-based vertices and ray indices, and signed string
letters index arrows from one.

The corner pictures show the sections of the three-dimensional cones by
`‖x‖₁=1`, projected to the screen after rotation. Their triangles are not a
four-dimensional rendering of the whole fan. The mutation graph uses a
schematic radial layout by distance from the positive projective cone.
For a factor eBe, the displayed quiver is explicitly labelled as the ambient
quiver of B; ordered idempotents and factor-coordinate assignments specify
the corner. No corner quiver is inferred by deleting vertices.

The complete catalog, connected string witnesses, and five mathematical
proof/evidence records can be downloaded from the HTML itself. The records'
internal links refer to the research repository. Regenerating the underlying
mathematical computation additionally requires its programs and input files,
as described in the [classification manifest](rank-four-classification.md).

## Regeneration

Run from the repository root:

```sh
uv run python experiments/g-fan-classification/build_html_explorer.py
```

The inputs are the existing catalog, finite silting certificates, lower-rank
product catalog, and linked proof records. The builder checks the catalog
digest against the finite certificate input and identifies all 1,580 corners
against the rank-three source list. HTML, CSS, and browser code are maintained
under `experiments/g-fan-classification/html/`.

Output: `results/g-fan-classification/rank-four-explorer.html`.
This task creates no new mathematical data file under `data/`.

## Presentation checks

```sh
node --check experiments/g-fan-classification/html/app.js
uv run --with playwright python experiments/g-fan-classification/check_html_explorer.py
```

The browser check uses an installed Chromium; `--browser` can supply its
executable. Playwright is an ephemeral check dependency, not a runtime
requirement of the HTML. The check exercises filters, five representative
classes, all three views, adjacent mutations, canvas rotation, the download
contents, and the product-coordinate explanations. It checks all 7,014
connected displayed rays against their algebra-coordinate string witnesses
or shifted projectives, desktop and mobile layout, absence of horizontal
overflow on mobile, and successful CDN MathJax rendering of static and
dynamically updated formulas, with no TeX errors.

The checks passed with no browser errors. Selected desktop and mobile
screenshots were inspected. Temporary screenshots and download checks are
under `.research-scratch/g-fan-classification/html/`. These checks validate
the presentation and coordinate transport, not the classification proof.
