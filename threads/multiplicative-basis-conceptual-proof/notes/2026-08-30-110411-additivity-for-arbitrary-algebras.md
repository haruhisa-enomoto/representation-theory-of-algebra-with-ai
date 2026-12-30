Date: 2026-08-30T11:04:11+09:00
Agent: Claude
Type: theory

# Additivity of the AR degree for an arbitrary representation-finite algebra

## Scope

Rewrites the parent's Proposition "Additivity of ray degrees"
(`mesh-standardness.tex` lines 373--413) for a basic representation-finite
`A` that is not assumed standard.  Notation: `P=ray(A)`, `b_r` a
representative of the ray `r`, `J` the radical of `mod A`,
`deg_J(r)=max{n : b_r∈J^n(P_y,P_x)}` for `r:x→y` (independent of the
representative, since units of the corners act by automorphisms of the
projectives), `G_A` the associated graded category of `ind(mod A)`.

## Result

**Proposition (additivity, arbitrary `A`).**  Let `r:x→y`, `s:y→z` be
nonzero rays with `rs≠0`.  Then `deg_J(rs)=deg_J(r)+deg_J(s)`.
Consequently the full subcategory of `G_A` on the projectives `P_x` has
basis `in(b_r)` and multiplication `in(b_s)in(b_r)=c_{r,s}in(b_{rs})`
with `c_{r,s}∈k^×` if `rs≠0` and `in(b_s)in(b_r)=0` if `rs=0`.  Hence
`gr_J(A)` is the twist of `kP` by the scalar 2-cocycle `c`, and the
grading lemma applies to it.

**Proof.**  The parent's proof carries over word for word up to the last
paragraph: the inequality `deg_J(rs)≥p+q` is the composition of radical
powers; the concatenated projective path `w` of length `p+q` represents
`b_rb_s`; if `deg_J(rs)>p+q`, Iyama's comparison (parent Proposition
"graded mesh comparison", stated for every representation-finite `B`)
makes `w` zero in the mesh category; the finite mesh construction
(Lemma "finite mesh construction") gives arrow representatives whose full
composite is zero; Lemma "stable irreducible path" keeps the two segments
inside the rays `s` and `r`; and Proposition 2.2(2) with `rs≠0` says
that no product of representatives of `r` and `s` vanishes.  None of
these steps uses a multiplicative basis: the three lemmas use only that
`J^n(P_y,P_x)` is an endpoint subbimodule, representative independence
of the ray product, and almost split sequences of `mod A`.

Last paragraph: by Lemma "projective ray layers" the initial forms
`in(b_r)` form a basis of each morphism space between projectives.  If
`rs≠0`, additivity gives `in(b_s)in(b_r)=in(b_rb_s)`, and
`b_rb_s` is a representative of `rs` (Proposition 2.2), hence
`b_rb_s=u\,b_{rs}\,v` for corner units `u,v`, whose initial forms are
scalars `c_{r,s}∈k^×` times `in(b_{rs})` because the corner radicals
raise the degree.  If `rs=0`, then `b_rb_s∈D(b_r,b_s)` lies in
`J^{p+q+1}` by the same degree count, so the product of initial forms is
zero.  `c` is a 2-cocycle by associativity of `gr_J(A)`.

**Corollary (used in the reformulation).**  Deeper rays have strictly
larger degree, `b_r∈J^{deg r}`, and `b_rb_s−c_{r,s}b_{rs}∈J^{deg r+deg s+1}`
for `rs≠0`, `b_rb_s∈J^{deg r+deg s+1}` for `rs=0`.  The scalar
cocycle is removed by Roiter exactness on the mild `P` (grading lemma
plus parent Theorem 8.5), giving `gr_J(A)≅kP`.

## Evidence

Reading of `mesh-standardness.tex` lines 121--171 (graded mesh
comparison, arbitrary `B`), 205--282 (projective ray layers, stable
irreducible path), 283--372 (finite mesh construction), 373--413
(additivity).  The only place where `B=kP` was used is the displayed
equality `in(b_s)in(b_r)=in(b_{rs})`, replaced above by the scalar
`c_{r,s}`.

## Canonical implications

Ledger opportunity 5 is closed; the reformulation note's item 3 is now a
proved statement.
