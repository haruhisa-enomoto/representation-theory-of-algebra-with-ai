# Stratum P-27: the trace annihilator vanishes exactly at positive dominant dimension

Date: 2026-07-29T10:15:15+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

Setting: any finite-dimensional algebra `A`; `I⁰ = E(A_A)`,
`ι : A → I⁰` the envelope, `𝔷 = tr_{E(A_A)}(A) = {h(1) : h ∈
Hom(I⁰, A)}` (claim 31), `r(𝔷) = {a : 𝔷a = 0}`. Claim 33(a) proved
`domdim(A_A) ≥ 1 ⟹ r(𝔷) = 0` (Theorem II5). This stratum proves the
converse, upgrading the chain to an equivalence and making the
horn-(A*) battlefield exact.

## Theorem II11 (equivalence)

For any f.d. algebra `A`, the following are equivalent:

1. `r(𝔷) = 0`;
2. `E(A_A)` is torsionless;
3. `E(A_A)` is projective;
4. `domdim(A_A) ≥ 1`.

Proof. (3) ⟺ (4) is the definition of dominant dimension. (3) ⟹ (2)
is trivial (projectives embed in free modules). (2) ⟹ (3): an
injective submodule of `A^N` is a direct summand of it, hence
projective. (3) ⟹ (1) is Theorem II5 (claim 33(a)). (1) ⟹ (2): fix
a basis `h_1, …, h_N` of `Hom(I⁰, A)` and set
`φ = (h_1, …, h_N) : I⁰ → A^N`. Right-linearity of `ι` and each `h`
gives `h(ι(a)) = h(1)·a`, so
`ker(φ ∘ ι) = {a : 𝔷a = 0} = r(𝔷) = 0`. Hence
`ker φ ∩ ι(A) = ι(ker(φ ∘ ι)) = 0`; since `ι(A)` is essential in the
envelope `I⁰`, `ker φ = 0`, i.e. `I⁰ ↪ A^N` is torsionless. ∎

Remark (not load-bearing, literature-flagged): dominant dimension is
left-right symmetric (Müller, 1968), so (1)–(4) are further
equivalent to their left mirrors — in particular the left trace
`𝔷' = tr_{E(_A A)}(A)` has `l(𝔷') = 0` exactly when `r(𝔷) = 0`. Not
used below; audit before any load-bearing use.

Literature flag: condition (4) is the QF-3 property and the
equivalence (2) ⟺ (3) ⟺ (4) is classical QF-3 theory
(Colby–Rutter school; not audited against a local source). The
campaign-specific content is the `r(𝔷)` coordinate (1) and the
corollary below.

## Corollary II11.1 (exact horn-(A*) battlefield)

At `id(_A A) = 2`:

- horn (A*) — a torsionless chain terminal — is possible only on
  algebras with `domdim(A_A) = 0`, and on every such algebra
  `r(𝔷) ≠ 0` (the HH3 kill is never available there). The
  trace-annihilator route and the dominant-dimension route are the
  SAME route: there is no algebra where HH3 kills (A*) but claim 33
  does not.
- The remaining open converse of claim 33(a) collapses to a clean
  question: does a projective-injective right module force
  `domdim(A_A) ≥ 1`? (Equivalently by II11: does it force
  `r(𝔷) = 0`?) On all 142 calibration anchors (claim 33(c)) the
  answer was yes; in general this is exactly the question whether
  `E(A_A)` must be projective as soon as SOME `P(v)` is injective —
  refutable by wider calibration.

## Consistency

- Calibration (claim 33(c)): `r(𝔷) = 0 ⟺ domdim ≥ 1` held on all
  142 anchors — now a theorem, no longer an empirical coincidence.
- Claim 32(a): no proj-injective `⟹ 𝔷 ⊆ rad` and `r(𝔷) ⊇ soc(_A A)`
  — consistent: no proj-injective certainly gives `domdim = 0`.
- Selfinjective `A`: `I⁰ = A`, `𝔷 = A`, `r(𝔷) = 0`, `domdim = ∞` ✓.

## Canonical implications

- Claim 33(a) upgrades: the first arrow is an equivalence
  (`r(𝔷) = 0 ⟺ domdim(A_A) ≥ 1`); claim 33's statement should be
  read with claim 35. P-26 frontier item on the first converse is
  closed; only the proj-injective converse stays open.

## Frontier

1. Proj-injective converse: find a f.d. algebra with a
   projective-injective right module but `domdim(A_A) = 0`
   (equivalently `r(𝔷) ≠ 0`), or prove none exists. Wider
   calibration (three- and four-simple censused strata) is the
   cheap probe.
2. Carried: (C*-per) pressure points (claim 34), (B*) via II3,
   `𝔷 = 0` structure at `id ≥ 3`.
