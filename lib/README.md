# Reusable research code

Place maintained reusable code here, organized according to the selected
language or mathematical system. Give it stable interfaces and tests.

Do not copy one-off experiment logic into this layer. Promote it deliberately
when it becomes reusable, then make experiments call the maintained version.

Current campaign utilities:

- `two_term_complexes_qpa.py`: QPA endomorphism rings modulo homotopy for two-term complexes, and the direct incoming-arrow projective approximation.
- `module_linear_algebra_qpa.py`: exact vector-space spans of module elements using QPA membership tests; unlike the unchecked element-basis call, it removes dependent generators.
- `ar_knitting_qpa.py`: generic QPA Auslander--Reiten knitting from
  projective, injective, and simple seeds, with finite-component completion
  and a capped noncompletion result;
- `cartan_rank_two`: typed two-vertex seed loading, QPA presentation reduction,
  Cartan conventions, support-level grading guards, exact `GF(2)` tensor
  linear algebra, reusable bipartite quotient-dual flag operations, filtered
  relation-tail gauges, multi-jump same-parity tail covers, truncated ideals,
  quadratic top-socle tests, and a stable binary relation-component boundary
  for constructing QPA quotients. Its configured dimension-24 cover engine
  supplies the shared staged-census and filtered-action workflow used by new
  `(2,2)` profiles, while its dimension-25 filtered-cover engine supplies the
  shared exact P2/P5/P18 presentation and action workflow.
  Its cubic-line context also supplies reusable tensor contractions,
  arrow-change orbits and stabilizers, and tail-coordinate conversions for
  the direct rank-two searches;
- `cartan_search`: rank-generic Cartan/arrow and radical-profile frontiers,
  exact symmetry handling, and bounded-global-dimension screens, including
  the profile-independent pair-level terminal relay and the
  all-radical-power profile relay. Its finite-projective-dimension API builds
  all-stage radical-filtration packing systems and exposes GLPK feasibility
  with persistent exact Z3 infeasibility audits (plus the retained CBC
  fallback), together with exact Z3 enumeration of finite affine projections
  of those integral systems;
- `cartan_runner`: strict configuration, certified Route-1 bounds, isolated
  case pipelines, atomic resume state, resource guards, replay adapters, and
  compact reports for finite Cartan-determinant search strata. See
  `docs/CARTAN-RUNNER.md`;
- `syzygy_cycles_qpa.py`: bounded QPA exploration with reverified
  syzygy-summand cycle certificates.
